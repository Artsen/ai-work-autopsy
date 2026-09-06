#!/usr/bin/env python3
"""Run controlled blind/informed reviewer trials through the OpenAI Responses API.

This harness controls *application-supplied* context. It does not claim to remove
provider/model-level instructions or make the reviewer independent.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.metadata
import json
import os
import random
import re
import subprocess
import sys
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import yaml

PREFLIGHT_STIMULUS = "experiments/EXP-0008/stimuli/preflight-v1.txt"
PREFLIGHT_RESULTS = "experiments/EXP-0008/preflight"
PREFLIGHT_SENTINEL = "API_PREFLIGHT_OK"
PREFLIGHT_MAX_OUTPUT_TOKENS = 2048
CLIENT_MAX_RETRIES = 0
CLIENT_TIMEOUT_SECONDS = 600.0
VALIDITY_RULE = "response-envelope-v1"


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def read_text(root: Path, relative_path: str) -> str:
    return (root / relative_path).read_text(encoding="utf-8")


def git_sha(root: Path) -> str | None:
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=root, text=True, stderr=subprocess.DEVNULL
        ).strip()
    except Exception:
        return None


def build_schedule(trials_per_condition: int, seed: int) -> list[dict[str, Any]]:
    plan: list[dict[str, Any]] = []
    for condition in ("blind", "informed"):
        for trial in range(1, trials_per_condition + 1):
            plan.append({"condition": condition, "trial": trial})
    random.Random(seed).shuffle(plan)
    for order, item in enumerate(plan, start=1):
        item["execution_order"] = order
    return plan


def compose_user_text(blind_text: str, appendix_text: str, informed: bool) -> str:
    if not informed:
        return blind_text
    return blind_text.rstrip() + "\n\n---\n\n" + appendix_text.lstrip()


def load_config(root: Path, path: Path, preflight: bool = False) -> dict[str, Any]:
    config = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(config, dict):
        raise ValueError("config must decode to a mapping")

    required = {
        "experiment",
        "harness_version",
        "model",
        "reasoning_effort",
        "service_tier",
        "max_output_tokens",
        "store",
        "truncation",
        "trials_per_condition",
        "random_seed",
        "developer_message_path",
        "blind_stimulus_path",
        "informed_appendix_path",
        "results_root",
    }
    missing = sorted(required - set(config))
    if missing:
        raise ValueError(f"config missing required fields: {', '.join(missing)}")

    input_fields = ("developer_message_path",) if preflight else (
        "developer_message_path", "blind_stimulus_path", "informed_appendix_path"
    )
    for field in input_fields:
        candidate = root / str(config[field])
        if not candidate.is_file():
            raise FileNotFoundError(f"{field} does not exist: {candidate}")

    return config


def usage_to_dict(usage: Any) -> dict[str, Any] | None:
    if usage is None:
        return None
    if isinstance(usage, dict):
        return usage
    if hasattr(usage, "model_dump"):
        return usage.model_dump(exclude_none=True)
    return {
        "input_tokens": getattr(usage, "input_tokens", None),
        "output_tokens": getattr(usage, "output_tokens", None),
        "total_tokens": getattr(usage, "total_tokens", None),
    }


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def build_request(
    config: dict[str, Any], developer_text: str, user_text: str, max_output_tokens: int
) -> dict[str, Any]:
    """The same stateless request structure for calibration and compatibility checks."""
    return {
        "model": str(config["model"]),
        "reasoning": {"effort": str(config["reasoning_effort"])},
        "service_tier": config["service_tier"],
        "input": [
            {"role": "developer", "content": developer_text},
            {"role": "user", "content": user_text},
        ],
        "tools": [],
        "store": bool(config["store"]),
        "truncation": str(config["truncation"]),
        "max_output_tokens": max_output_tokens,
    }


def redact_secret(value: Any, secret: str) -> Any:
    """Defend against a credential being echoed by a remote response."""
    if isinstance(value, str):
        return value.replace(secret, "[REDACTED]") if secret else value
    if isinstance(value, dict):
        return {redact_secret(k, secret): redact_secret(v, secret) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [redact_secret(v, secret) for v in value]
    return value


def client_policy() -> dict[str, Any]:
    return {
        "max_retries": CLIENT_MAX_RETRIES,
        "timeout_seconds": CLIENT_TIMEOUT_SECONDS,
        "client_lifetime": "one_request",
    }


def create_client(api_key: str) -> Any:
    """One explicit SDK/network policy for preflight and every scheduled trial."""
    from openai import OpenAI

    return OpenAI(api_key=api_key, max_retries=CLIENT_MAX_RETRIES, timeout=CLIENT_TIMEOUT_SECONDS)


def write_record(path: Path, record: dict[str, Any], api_key: str) -> None:
    path.write_text(json.dumps(redact_secret(record, api_key), indent=2, allow_nan=False), encoding="utf-8")


def safe_identifier(value: Any, api_key: str) -> str | None:
    if not isinstance(value, str) or (api_key and api_key in value):
        return None
    return value if re.fullmatch(r"[A-Za-z0-9_-]{1,128}", value) else None


def safe_error_scalar(value: Any, api_key: str) -> str | None:
    """Bounded SDK-parsed strings only; permit dotted/indexed parameter paths."""
    if type(value) is not str or not 1 <= len(value) <= 128 or (api_key and api_key in value):
        return None
    return value if re.fullmatch(r"[A-Za-z0-9_.\[\]-]+", value) else None


def safe_error(exc: Exception, api_key: str) -> dict[str, Any]:
    """Allowlisted metadata only: never inspect exception text, body, or headers."""
    status_code = getattr(exc, "status_code", None)
    return {
        "error_type": safe_identifier(type(exc).__name__, api_key) or "Exception",
        "http_status": status_code if type(status_code) is int and 100 <= status_code <= 599 else None,
        "server_request_id": safe_identifier(getattr(exc, "request_id", None), api_key),
        "api_error_code": safe_error_scalar(getattr(exc, "code", None), api_key),
        "api_error_param": safe_error_scalar(getattr(exc, "param", None), api_key),
        "api_error_type": safe_error_scalar(getattr(exc, "type", None), api_key),
        "error_detail": "Request failed; raw exception omitted to protect credentials. Remote completion may be unknown.",
    }


def response_metadata(response: Any, api_key: str) -> dict[str, Any]:
    """Mechanical validity only; scientific quality still requires adjudication."""
    status = getattr(response, "status", None)
    model = getattr(response, "model", None)
    text = getattr(response, "output_text", None)
    incomplete = getattr(response, "incomplete_details", None)
    reason = incomplete.get("reason") if isinstance(incomplete, dict) else getattr(incomplete, "reason", None)
    # The API's incomplete-details object currently contains only this reason.
    # Retain presence even for unknown values, without copying arbitrary bodies.
    incomplete_details = None if incomplete is None else {
        "reason": reason if reason in ("max_output_tokens", "content_filter") else "unrecognized"
    }
    try:
        usage = usage_to_dict(getattr(response, "usage", None))
        json.dumps(usage, allow_nan=False)
        usage_serializable = True
    except Exception:
        usage = None
        usage_serializable = False
    refusal = any(
        (part.get("type") if isinstance(part, dict) else getattr(part, "type", None)) == "refusal"
        for item in (getattr(response, "output", None) or [])
        for part in ((item.get("content") if isinstance(item, dict) else getattr(item, "content", None)) or [])
    )
    checks = {
        "response_completed": status == "completed",
        "no_incomplete_details": incomplete is None,
        "model_recorded": isinstance(model, str) and bool(model.strip()),
        "usage_serializable": usage_serializable,
        "usage_recorded": isinstance(usage, dict) and all(
            type(usage.get(key)) is int and usage[key] >= 0
            for key in ("input_tokens", "output_tokens", "total_tokens")
        ),
        "visible_output_usable": isinstance(text, str) and bool(text.strip()) and not refusal,
    }
    valid = all(checks.values())
    return {
        "validity_rule": VALIDITY_RULE,
        "valid": valid,
        "checks": checks,
        "response_status": status if isinstance(status, str) else None,
        "incomplete_details": incomplete_details,
        "model_returned": model if isinstance(model, str) else None,
        "response_id": safe_identifier(getattr(response, "id", None), api_key),
        "server_request_id": safe_identifier(getattr(response, "_request_id", None), api_key),
        "usage": usage,
        "raw_output_text": text if isinstance(text, str) else None,
        "refusal_present": refusal,
        "failure_class": None if valid else (
            "output_budget_exhausted" if status == "incomplete" and reason == "max_output_tokens"
            else "invalid_response"
        ),
    }


def run_preflight(root: Path, config: dict[str, Any], config_path: Path, dry_run: bool) -> int:
    """One non-trial Responses request; never load the blind/informed stimuli."""
    if config["store"] is not False:
        raise ValueError("preflight requires the configured store setting to be false")
    developer_text = read_text(root, str(config["developer_message_path"]))
    user_text = read_text(root, PREFLIGHT_STIMULUS)
    payload = build_request(config, developer_text, user_text, PREFLIGHT_MAX_OUTPUT_TOKENS)
    record = {
        "run_kind": "api_compatibility_preflight",
        "related_experiment": config["experiment"],
        "counts_as_experiment_trial": False,
        "application_state": "stateless",
        "conversation_object_used": False,
        "previous_response_id_used": False,
        "tools_enabled": False,
        "store": False,
        "model_requested": config["model"],
        "reasoning_effort_requested": config["reasoning_effort"],
        "service_tier": config["service_tier"],
        "max_output_tokens": PREFLIGHT_MAX_OUTPUT_TOKENS,
        **client_policy(),
        "validity_rule": VALIDITY_RULE,
        "harness_git_sha": git_sha(root),
        "config_sha256": sha256_text(config_path.read_text(encoding="utf-8")),
        "developer_sha256": sha256_text(developer_text),
        "user_text_sha256": sha256_text(user_text),
        "source_inputs": {"developer": config["developer_message_path"], "preflight": PREFLIGHT_STIMULUS},
        "request_payload": payload,
        "results_root": PREFLIGHT_RESULTS,
        "expected_output": PREFLIGHT_SENTINEL,
    }
    if dry_run:
        print(json.dumps(record, indent=2))
        return 0

    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        print("OPENAI_API_KEY is not set; refusing to make API calls.", file=sys.stderr)
        return 2
    record["sdk_version"] = importlib.metadata.version("openai")
    run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "-" + uuid.uuid4().hex[:8]
    output_dir = root / PREFLIGHT_RESULTS / run_id
    output_dir.mkdir(parents=True, exist_ok=False)
    output_path = output_dir / "preflight.json"
    record.update({
        "run_id": run_id,
        "client_request_id": str(uuid.uuid4()),
        "request_started_at": utc_now(),
        "status": "started",
    })

    def save_record() -> None:
        write_record(output_path, record, api_key)

    # Prove the output is writable before sending the single request.
    save_record()
    start = time.perf_counter()
    try:
        # The successful Responses request itself checks authentication and model
        # access; no separate models.retrieve request or automatic retry is needed.
        with create_client(api_key) as client:
            response = client.responses.create(
                **payload, extra_headers={"X-Client-Request-Id": record["client_request_id"]}
            )
        record.update(response_metadata(response, api_key))
        output_text = record["raw_output_text"]
        record["checks"]["sentinel_matches"] = isinstance(output_text, str) and output_text.strip() == PREFLIGHT_SENTINEL
        record["valid"] = all(record["checks"].values())
        record["status"] = "passed" if record["valid"] else "failed"
        if not record["valid"] and record["failure_class"] is None:
            record["failure_class"] = "sentinel_mismatch"
    except Exception as exc:
        record.update({
            "status": "error", "valid": False, "failure_class": "request_or_processing_error",
            **safe_error(exc, api_key),
        })
    record["completed_at"] = utc_now()
    record["wall_clock_seconds"] = time.perf_counter() - start
    save_record()
    print(f"Preflight {record['status']}; wrote {output_path.relative_to(root).as_posix()}")
    return 0 if record["status"] == "passed" else 4


def run(config_path: Path, dry_run: bool, model_override: str | None, preflight: bool = False) -> int:
    root = Path(__file__).resolve().parents[1]
    config = load_config(root, config_path, preflight=preflight)

    if model_override:
        config["model"] = model_override

    if config["store"] is not False:
        raise ValueError("review harness requires the configured store setting to be false")

    if preflight:
        return run_preflight(root, config, config_path, dry_run)

    developer_text = read_text(root, str(config["developer_message_path"]))
    blind_text = read_text(root, str(config["blind_stimulus_path"]))
    appendix_text = read_text(root, str(config["informed_appendix_path"]))

    schedule = build_schedule(int(config["trials_per_condition"]), int(config["random_seed"]))

    preview = {
        "experiment": config["experiment"],
        "harness_version": config["harness_version"],
        "model_requested": config["model"],
        "reasoning_effort": config["reasoning_effort"],
        "service_tier": config["service_tier"],
        "application_state": "stateless",
        "store": bool(config["store"]),
        **client_policy(),
        "validity_rule": VALIDITY_RULE,
        "developer_sha256": sha256_text(developer_text),
        "blind_sha256": sha256_text(blind_text),
        "informed_appendix_sha256": sha256_text(appendix_text),
        "schedule": schedule,
    }

    if dry_run:
        print(json.dumps(preview, indent=2))
        return 0

    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        print("OPENAI_API_KEY is not set; refusing to make API calls.", file=sys.stderr)
        return 2

    sdk_version = importlib.metadata.version("openai")

    run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "-" + uuid.uuid4().hex[:8]
    output_dir = root / str(config["results_root"]) / run_id
    output_dir.mkdir(parents=True, exist_ok=False)

    manifest = {
        **preview,
        "run_id": run_id,
        "started_at": utc_now(),
        "sdk_version": sdk_version,
        "harness_git_sha": git_sha(root),
        "config_path": str(config_path.relative_to(root) if config_path.is_absolute() else config_path),
        "config_sha256": sha256_text(config_path.read_text(encoding="utf-8")),
        "status": "started",
        "scheduled_trials": len(schedule),
        "attempted_trials": 0,
        "valid_trials": 0,
        "failure_policy": "stop_on_first_invalid_or_error; no automatic retry or replacement",
        "security": {
            "api_key_serialized": False,
            "api_key_source": "OPENAI_API_KEY environment variable",
        },
    }
    write_record(output_dir / "manifest.json", manifest, api_key)

    for item in schedule:
        condition = item["condition"]
        informed = condition == "informed"
        user_text = compose_user_text(blind_text, appendix_text, informed)
        client_request_id = str(uuid.uuid4())
        request_started = utc_now()
        request_payload = build_request(config, developer_text, user_text, int(config["max_output_tokens"]))
        result = {
            "experiment": config["experiment"],
            "run_id": run_id,
            "condition": condition,
            "trial": item["trial"],
            "execution_order": item["execution_order"],
            "application_state": "stateless",
            "conversation_object_used": False,
            "previous_response_id_used": False,
            "tools_enabled": False,
            "store": bool(config["store"]),
            "model_requested": config["model"],
            "model_returned": None,
            "reasoning_effort_requested": config["reasoning_effort"],
            "service_tier": config["service_tier"],
            "sdk_version": sdk_version,
            "harness_git_sha": manifest["harness_git_sha"],
            **client_policy(),
            "validity_rule": VALIDITY_RULE,
            "trial_status": "started",
            "valid": False,
            "response_status": None,
            "incomplete_details": None,
            "usage": None,
            "raw_output_text": None,
            "checks": {},
            "client_request_id": client_request_id,
            "response_id": None,
            "request_started_at": request_started,
            "developer_sha256": sha256_text(developer_text),
            "user_text_sha256": sha256_text(user_text),
            "source_inputs": {
                "developer": config["developer_message_path"],
                "blind": config["blind_stimulus_path"],
                "informed_appendix": config["informed_appendix_path"] if informed else None,
            },
            "request_payload": request_payload,
            "pricing": config.get("pricing"),
        }
        output_path = output_dir / f"{item['execution_order']:02d}-{condition}-trial-{item['trial']:02d}.json"
        # A persisted started/invalid record remains visible if execution is interrupted.
        write_record(output_path, result, api_key)
        manifest["attempted_trials"] += 1
        write_record(output_dir / "manifest.json", manifest, api_key)
        start = time.perf_counter()
        try:
            with create_client(api_key) as client:
                response = client.responses.create(
                    **request_payload,
                    extra_headers={"X-Client-Request-Id": client_request_id},
                )
            result.update(response_metadata(response, api_key))
            result["response_received_at"] = utc_now()
            result["trial_status"] = "valid" if result["valid"] else "invalid"
        except Exception as exc:
            result.update({
                "trial_status": "error", "valid": False,
                "failure_class": "request_or_processing_error",
                **safe_error(exc, api_key),
            })
        result["finished_at"] = utc_now()
        result["wall_clock_seconds"] = time.perf_counter() - start
        write_record(output_path, result, api_key)
        if not result["valid"]:
            manifest.update({
                "status": "stopped_on_failed_trial",
                "failed_execution_order": item["execution_order"],
                "failure_class": result["failure_class"],
                "finished_at": utc_now(),
            })
            write_record(output_dir / "manifest.json", manifest, api_key)
            print(f"Trial {item['execution_order']} {result['trial_status']}; run stopped with no replacement.", file=sys.stderr)
            return 4

        manifest["valid_trials"] += 1
        write_record(output_dir / "manifest.json", manifest, api_key)
        print(f"[{item['execution_order']:02d}/{len(schedule)}] {condition} trial {item['trial']} -> {output_path}")

    manifest["status"] = "completed"
    manifest["completed_at"] = utc_now()
    write_record(output_dir / "manifest.json", manifest, api_key)
    print(f"Completed {len(schedule)} trials in {output_dir}")
    return 0


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--config",
        default="experiments/EXP-0008/config.yaml",
        help="Config path relative to repository root",
    )
    parser.add_argument("--dry-run", action="store_true", help="Validate and print the plan without API access")
    parser.add_argument("--preflight", action="store_true", help="One live non-trial compatibility request; combine with --dry-run for an offline preview")
    parser.add_argument("--model", help="Override configured model; no silent fallback is performed")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    root = Path(__file__).resolve().parents[1]
    config_path = Path(args.config)
    if not config_path.is_absolute():
        config_path = root / config_path
    return run(config_path, args.dry_run, args.model, preflight=args.preflight)


if __name__ == "__main__":
    raise SystemExit(main())
