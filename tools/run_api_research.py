#!/usr/bin/env python3
"""Run frozen stateless research conditions through the OpenAI Responses API.

This is intentionally separate from `run_api_review.py`: the validated review
harness promises no tools, while EXP-0009 has one no-tools clustering condition
and one web-search discovery condition. This harness reuses the review harness's
client/security/response-envelope utilities without changing review semantics.
"""

from __future__ import annotations

import argparse
import importlib.metadata
import json
import os
import sys
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.run_api_review import (  # noqa: E402
    VALIDITY_RULE as BASE_VALIDITY_RULE,
    client_policy,
    create_client,
    git_sha,
    redact_secret,
    response_metadata,
    safe_error,
    sha256_text,
    utc_now,
    write_record,
)

RESEARCH_VALIDITY_RULE = "response-envelope-plus-condition-v1"


def read_text(relative_path: str) -> str:
    return (ROOT / relative_path).read_text(encoding="utf-8")


def load_config(path: Path) -> dict[str, Any]:
    config = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(config, dict):
        raise ValueError("config must decode to a mapping")
    required = {
        "experiment",
        "harness_version",
        "model",
        "reasoning_effort",
        "service_tier",
        "store",
        "truncation",
        "results_root",
        "conditions",
    }
    missing = sorted(required - set(config))
    if missing:
        raise ValueError(f"config missing required fields: {', '.join(missing)}")
    if config["store"] is not False:
        raise ValueError("research harness requires store: false")
    conditions = config["conditions"]
    if not isinstance(conditions, list) or not conditions:
        raise ValueError("conditions must be a non-empty list")
    names: set[str] = set()
    for index, condition in enumerate(conditions, start=1):
        if not isinstance(condition, dict):
            raise ValueError(f"condition {index} must be a mapping")
        for field in (
            "name",
            "developer_message_path",
            "user_prompt_path",
            "tool_mode",
            "max_output_tokens",
            "require_json",
        ):
            if field not in condition:
                raise ValueError(f"condition {index} missing {field}")
        name = str(condition["name"])
        if name in names:
            raise ValueError(f"duplicate condition name {name!r}")
        names.add(name)
        for field in ("developer_message_path", "user_prompt_path"):
            candidate = ROOT / str(condition[field])
            if not candidate.is_file():
                raise FileNotFoundError(f"{field} does not exist: {candidate}")
        append_path = condition.get("append_input_path")
        if append_path and not (ROOT / str(append_path)).is_file():
            raise FileNotFoundError(f"append_input_path does not exist: {append_path}")
        if condition["tool_mode"] not in {"none", "web_search"}:
            raise ValueError(f"unsupported tool_mode {condition['tool_mode']!r}")
        if type(condition["max_output_tokens"]) is not int or condition["max_output_tokens"] <= 0:
            raise ValueError("max_output_tokens must be a positive integer")
        if type(condition["require_json"]) is not bool:
            raise ValueError("require_json must be boolean")
    return config


def compose_user_text(condition: dict[str, Any]) -> tuple[str, dict[str, str | None]]:
    prompt_path = str(condition["user_prompt_path"])
    prompt = read_text(prompt_path)
    append_path = condition.get("append_input_path")
    append_text = read_text(str(append_path)) if append_path else None
    text = prompt if append_text is None else prompt.rstrip() + "\n\n" + append_text
    return text, {
        "user_prompt": prompt_path,
        "append_input": str(append_path) if append_path else None,
    }


def build_request(config: dict[str, Any], condition: dict[str, Any], developer_text: str, user_text: str) -> dict[str, Any]:
    payload: dict[str, Any] = {
        "model": str(config["model"]),
        "reasoning": {"effort": str(config["reasoning_effort"])},
        "service_tier": config["service_tier"],
        "input": [
            {"role": "developer", "content": developer_text},
            {"role": "user", "content": user_text},
        ],
        "tools": [],
        "store": False,
        "truncation": str(config["truncation"]),
        "max_output_tokens": int(condition["max_output_tokens"]),
    }
    if condition["tool_mode"] == "web_search":
        tool: dict[str, Any] = {"type": "web_search"}
        search_context_size = condition.get("search_context_size")
        if search_context_size:
            if search_context_size not in {"low", "medium", "high"}:
                raise ValueError(f"invalid search_context_size {search_context_size!r}")
            tool["search_context_size"] = search_context_size
        payload["tools"] = [tool]
        payload["tool_choice"] = "auto"
        payload["include"] = ["web_search_call.action.sources"]
    return payload


def dump_output_items(response: Any, api_key: str) -> list[Any]:
    output: list[Any] = []
    for item in getattr(response, "output", None) or []:
        if isinstance(item, dict):
            value = item
        elif hasattr(item, "model_dump"):
            value = item.model_dump(exclude_none=True)
        else:
            value = {"type": getattr(item, "type", None), "id": getattr(item, "id", None)}
        output.append(redact_secret(value, api_key))
    return output


def collect_web_metadata(output_items: list[Any]) -> tuple[int, list[str]]:
    calls = 0
    urls: list[str] = []

    def visit(value: Any) -> None:
        nonlocal calls
        if isinstance(value, dict):
            if value.get("type") == "web_search_call":
                calls += 1
            if value.get("type") == "url" and isinstance(value.get("url"), str):
                urls.append(value["url"])
            for child in value.values():
                visit(child)
        elif isinstance(value, list):
            for child in value:
                visit(child)

    visit(output_items)
    return calls, list(dict.fromkeys(urls))


def validate_condition_result(result: dict[str, Any], condition: dict[str, Any]) -> None:
    """Apply only condition-preregistered mechanical validity checks.

    JSON is a hard validity requirement only when the frozen condition says so.
    In particular, a scientifically usable web-search response is not discarded
    solely because citations/tool rendering made the requested JSON text imperfect.
    """
    base_valid = bool(result.get("valid"))
    text = result.get("raw_output_text")
    parsed: Any = None
    json_valid = False
    if isinstance(text, str):
        try:
            parsed = json.loads(text)
            json_valid = isinstance(parsed, dict)
        except json.JSONDecodeError:
            json_valid = False

    require_json = bool(condition["require_json"])
    result["parsed_output_json"] = parsed if json_valid else None
    result["output_format"] = {
        "json_requested": True,
        "json_parseable": json_valid,
        "json_required_for_validity": require_json,
    }
    if require_json:
        result["checks"]["valid_json_object"] = json_valid

    tool_mode = str(condition["tool_mode"])
    if tool_mode == "web_search":
        result["checks"]["web_search_call_present"] = result.get("web_search_call_count", 0) > 0
        result["checks"]["web_source_url_recorded"] = bool(result.get("web_source_urls"))
    else:
        result["checks"]["web_search_not_enabled"] = result.get("web_search_call_count", 0) == 0

    result["base_validity_rule"] = BASE_VALIDITY_RULE
    result["validity_rule"] = RESEARCH_VALIDITY_RULE
    result["valid"] = base_valid and all(result["checks"].values())
    if not result["valid"] and result.get("failure_class") is None:
        result["failure_class"] = "research_condition_validity_failed"


def preview(config: dict[str, Any], config_path: Path) -> dict[str, Any]:
    schedule: list[dict[str, Any]] = []
    for order, condition in enumerate(config["conditions"], start=1):
        developer_text = read_text(str(condition["developer_message_path"]))
        user_text, source_inputs = compose_user_text(condition)
        schedule.append(
            {
                "execution_order": order,
                "condition": condition["name"],
                "tool_mode": condition["tool_mode"],
                "require_json": condition["require_json"],
                "max_output_tokens": condition["max_output_tokens"],
                "developer_sha256": sha256_text(developer_text),
                "user_text_sha256": sha256_text(user_text),
                "source_inputs": source_inputs,
            }
        )
    return {
        "experiment": config["experiment"],
        "harness_version": config["harness_version"],
        "model_requested": config["model"],
        "reasoning_effort": config["reasoning_effort"],
        "service_tier": config["service_tier"],
        "application_state": "stateless",
        "store": False,
        **client_policy(),
        "validity_rule": RESEARCH_VALIDITY_RULE,
        "config_sha256": sha256_text(config_path.read_text(encoding="utf-8")),
        "schedule": schedule,
    }


def run(config_path: Path, dry_run: bool, model_override: str | None) -> int:
    config = load_config(config_path)
    if model_override:
        config["model"] = model_override
    plan = preview(config, config_path)
    if dry_run:
        print(json.dumps(plan, indent=2))
        return 0

    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        print("OPENAI_API_KEY is not set; refusing to make API calls.", file=sys.stderr)
        return 2

    run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "-" + uuid.uuid4().hex[:8]
    output_dir = ROOT / str(config["results_root"]) / run_id
    output_dir.mkdir(parents=True, exist_ok=False)
    sdk_version = importlib.metadata.version("openai")

    manifest: dict[str, Any] = {
        **plan,
        "run_id": run_id,
        "started_at": utc_now(),
        "sdk_version": sdk_version,
        "harness_git_sha": git_sha(ROOT),
        "config_path": config_path.relative_to(ROOT).as_posix(),
        "status": "started",
        "scheduled_conditions": len(config["conditions"]),
        "attempted_conditions": 0,
        "valid_conditions": 0,
        "failure_policy": "stop_on_first_invalid_or_error; no automatic retry or replacement",
        "security": {
            "api_key_serialized": False,
            "api_key_source": "OPENAI_API_KEY environment variable",
        },
    }
    write_record(output_dir / "manifest.json", manifest, api_key)

    for order, condition in enumerate(config["conditions"], start=1):
        name = str(condition["name"])
        developer_text = read_text(str(condition["developer_message_path"]))
        user_text, source_inputs = compose_user_text(condition)
        request_payload = build_request(config, condition, developer_text, user_text)
        client_request_id = str(uuid.uuid4())
        output_path = output_dir / f"{order:02d}-{name}.json"
        result: dict[str, Any] = {
            "experiment": config["experiment"],
            "run_id": run_id,
            "condition": name,
            "execution_order": order,
            "application_state": "stateless",
            "conversation_object_used": False,
            "previous_response_id_used": False,
            "tool_mode": condition["tool_mode"],
            "tools_enabled": condition["tool_mode"] != "none",
            "require_json": condition["require_json"],
            "store": False,
            "model_requested": config["model"],
            "model_returned": None,
            "reasoning_effort_requested": config["reasoning_effort"],
            "service_tier": config["service_tier"],
            "sdk_version": sdk_version,
            "harness_git_sha": manifest["harness_git_sha"],
            **client_policy(),
            "validity_rule": RESEARCH_VALIDITY_RULE,
            "trial_status": "started",
            "valid": False,
            "response_status": None,
            "usage": None,
            "raw_output_text": None,
            "output_items": None,
            "web_search_call_count": 0,
            "web_source_urls": [],
            "checks": {},
            "client_request_id": client_request_id,
            "request_started_at": utc_now(),
            "developer_sha256": sha256_text(developer_text),
            "user_text_sha256": sha256_text(user_text),
            "source_inputs": {
                "developer": condition["developer_message_path"],
                **source_inputs,
            },
            "request_payload": request_payload,
            "pricing": config.get("pricing"),
        }
        write_record(output_path, result, api_key)
        manifest["attempted_conditions"] += 1
        write_record(output_dir / "manifest.json", manifest, api_key)

        start = time.perf_counter()
        try:
            with create_client(api_key) as client:
                response = client.responses.create(
                    **request_payload,
                    extra_headers={"X-Client-Request-Id": client_request_id},
                )
            result.update(response_metadata(response, api_key))
            output_items = dump_output_items(response, api_key)
            web_calls, web_urls = collect_web_metadata(output_items)
            result["output_items"] = output_items
            result["web_search_call_count"] = web_calls
            result["web_source_urls"] = web_urls
            validate_condition_result(result, condition)
            result["response_received_at"] = utc_now()
            result["trial_status"] = "valid" if result["valid"] else "invalid"
        except Exception as exc:
            result.update(
                {
                    "trial_status": "error",
                    "valid": False,
                    "failure_class": "request_or_processing_error",
                    **safe_error(exc, api_key),
                }
            )
        result["finished_at"] = utc_now()
        result["wall_clock_seconds"] = time.perf_counter() - start
        write_record(output_path, result, api_key)

        if not result["valid"]:
            manifest.update(
                {
                    "status": "stopped_on_failed_condition",
                    "failed_execution_order": order,
                    "failure_class": result.get("failure_class"),
                    "finished_at": utc_now(),
                }
            )
            write_record(output_dir / "manifest.json", manifest, api_key)
            print(f"Condition {order} {name} {result['trial_status']}; stopped with no replacement.", file=sys.stderr)
            return 4

        manifest["valid_conditions"] += 1
        write_record(output_dir / "manifest.json", manifest, api_key)
        print(f"[{order:02d}/{len(config['conditions'])}] {name} -> {output_path}")

    manifest["status"] = "completed"
    manifest["completed_at"] = utc_now()
    write_record(output_dir / "manifest.json", manifest, api_key)
    print(f"Completed {len(config['conditions'])} conditions in {output_dir}")
    return 0


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", required=True, help="config path relative to repository root")
    parser.add_argument("--dry-run", action="store_true", help="validate inputs and print the exact plan without API access")
    parser.add_argument("--model", help="explicit model override; no silent fallback")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    config_path = Path(args.config)
    if not config_path.is_absolute():
        config_path = ROOT / config_path
    return run(config_path, args.dry_run, args.model)


if __name__ == "__main__":
    raise SystemExit(main())
