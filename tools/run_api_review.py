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
import subprocess
import sys
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import yaml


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


def load_config(root: Path, path: Path) -> dict[str, Any]:
    config = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(config, dict):
        raise ValueError("config must decode to a mapping")

    required = {
        "experiment",
        "harness_version",
        "model",
        "reasoning_effort",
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

    for field in ("developer_message_path", "blind_stimulus_path", "informed_appendix_path"):
        candidate = root / str(config[field])
        if not candidate.is_file():
            raise FileNotFoundError(f"{field} does not exist: {candidate}")

    return config


def usage_to_dict(usage: Any) -> dict[str, Any] | None:
    if usage is None:
        return None
    if hasattr(usage, "model_dump"):
        return usage.model_dump(exclude_none=True)
    return {
        "input_tokens": getattr(usage, "input_tokens", None),
        "output_tokens": getattr(usage, "output_tokens", None),
        "total_tokens": getattr(usage, "total_tokens", None),
    }


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def run(config_path: Path, dry_run: bool, model_override: str | None) -> int:
    root = Path(__file__).resolve().parents[1]
    config = load_config(root, config_path)

    if model_override:
        config["model"] = model_override

    developer_text = read_text(root, str(config["developer_message_path"]))
    blind_text = read_text(root, str(config["blind_stimulus_path"]))
    appendix_text = read_text(root, str(config["informed_appendix_path"]))

    schedule = build_schedule(int(config["trials_per_condition"]), int(config["random_seed"]))

    preview = {
        "experiment": config["experiment"],
        "harness_version": config["harness_version"],
        "model_requested": config["model"],
        "reasoning_effort": config["reasoning_effort"],
        "application_state": "stateless",
        "store": bool(config["store"]),
        "developer_sha256": sha256_text(developer_text),
        "blind_sha256": sha256_text(blind_text),
        "informed_appendix_sha256": sha256_text(appendix_text),
        "schedule": schedule,
    }

    if dry_run:
        print(json.dumps(preview, indent=2))
        return 0

    if not os.environ.get("OPENAI_API_KEY"):
        print("OPENAI_API_KEY is not set; refusing to make API calls.", file=sys.stderr)
        return 2

    try:
        from openai import OpenAI
    except ImportError:
        print(
            "The openai package is not installed. Run: pip install -r requirements-api.txt",
            file=sys.stderr,
        )
        return 2

    sdk_version = importlib.metadata.version("openai")
    client = OpenAI()

    # Validate model access before spending tokens. This does not validate every
    # response parameter, but it catches a missing/unavailable model identifier.
    try:
        model_info = client.models.retrieve(str(config["model"]))
        model_retrieved = getattr(model_info, "id", None)
    except Exception as exc:
        print(f"Could not retrieve requested model {config['model']!r}: {exc}", file=sys.stderr)
        return 3

    run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "-" + uuid.uuid4().hex[:8]
    output_dir = root / str(config["results_root"]) / run_id
    output_dir.mkdir(parents=True, exist_ok=False)

    manifest = {
        **preview,
        "run_id": run_id,
        "started_at": utc_now(),
        "sdk_version": sdk_version,
        "model_retrieved": model_retrieved,
        "harness_git_sha": git_sha(root),
        "config_path": str(config_path.relative_to(root) if config_path.is_absolute() else config_path),
        "config_sha256": sha256_text(config_path.read_text(encoding="utf-8")),
        "security": {
            "api_key_serialized": False,
            "api_key_source": "OPENAI_API_KEY environment variable",
        },
    }
    (output_dir / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")

    for item in schedule:
        condition = item["condition"]
        informed = condition == "informed"
        user_text = compose_user_text(blind_text, appendix_text, informed)
        client_request_id = str(uuid.uuid4())
        request_started = utc_now()
        start = time.perf_counter()

        request_payload = {
            "model": str(config["model"]),
            "reasoning": {"effort": str(config["reasoning_effort"])},
            "input": [
                {"role": "developer", "content": developer_text},
                {"role": "user", "content": user_text},
            ],
            "tools": [],
            "store": bool(config["store"]),
            "truncation": str(config["truncation"]),
            "max_output_tokens": int(config["max_output_tokens"]),
        }

        try:
            response = client.responses.create(
                **request_payload,
                extra_headers={"X-Client-Request-Id": client_request_id},
            )
            elapsed = time.perf_counter() - start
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
                "model_returned": getattr(response, "model", None),
                "reasoning_effort_requested": config["reasoning_effort"],
                "sdk_version": sdk_version,
                "harness_git_sha": git_sha(root),
                "client_request_id": client_request_id,
                "response_id": getattr(response, "id", None),
                "request_started_at": request_started,
                "response_completed_at": utc_now(),
                "wall_clock_seconds": elapsed,
                "developer_sha256": sha256_text(developer_text),
                "user_text_sha256": sha256_text(user_text),
                "source_inputs": {
                    "developer": config["developer_message_path"],
                    "blind": config["blind_stimulus_path"],
                    "informed_appendix": config["informed_appendix_path"] if informed else None,
                },
                "request_payload": request_payload,
                "usage": usage_to_dict(getattr(response, "usage", None)),
                "raw_output_text": getattr(response, "output_text", ""),
                "pricing": config.get("pricing"),
            }
        except Exception as exc:
            elapsed = time.perf_counter() - start
            error_record = {
                "experiment": config["experiment"],
                "run_id": run_id,
                "condition": condition,
                "trial": item["trial"],
                "execution_order": item["execution_order"],
                "client_request_id": client_request_id,
                "request_started_at": request_started,
                "failed_at": utc_now(),
                "wall_clock_seconds": elapsed,
                "error_type": type(exc).__name__,
                "error": str(exc),
            }
            error_path = output_dir / f"{item['execution_order']:02d}-{condition}-trial-{item['trial']:02d}-ERROR.json"
            error_path.write_text(json.dumps(error_record, indent=2), encoding="utf-8")
            print(f"Trial failed; wrote {error_path}", file=sys.stderr)
            return 4

        output_path = output_dir / f"{item['execution_order']:02d}-{condition}-trial-{item['trial']:02d}.json"
        output_path.write_text(json.dumps(result, indent=2), encoding="utf-8")
        print(f"[{item['execution_order']:02d}/{len(schedule)}] {condition} trial {item['trial']} -> {output_path}")

    manifest["completed_at"] = utc_now()
    (output_dir / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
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
    parser.add_argument("--model", help="Override configured model; no silent fallback is performed")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    root = Path(__file__).resolve().parents[1]
    config_path = Path(args.config)
    if not config_path.is_absolute():
        config_path = root / config_path
    return run(config_path, args.dry_run, args.model)


if __name__ == "__main__":
    raise SystemExit(main())
