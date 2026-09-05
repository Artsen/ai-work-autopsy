#!/usr/bin/env python3
"""Deterministically validate the human-facing claim ledger index.

Claim records are canonical. `research/claims/README.md` is a convenience index,
so its IDs, statuses, and confidence values must agree with the structured claim
records. The prose claim summary in the table is intentionally not compared:
it is a human-facing compression, not duplicated canonical claim text.
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml

YAML_FENCE = re.compile(r"```ya?ml\s*\n(.*?)\n```", re.IGNORECASE | re.DOTALL)
CLAIM_ID = re.compile(r"^CLM-\d{4,}$")
CLAIM_ROW = re.compile(
    r"^\|\s*(CLM-\d{4,})\s*\|\s*(.*?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*$"
)


@dataclass(frozen=True)
class ClaimState:
    status: str
    confidence: str


@dataclass(frozen=True)
class IndexIssue:
    code: str
    message: str


def repo_root_from_script() -> Path:
    return Path(__file__).resolve().parents[1]


def _extract_yaml(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    match = YAML_FENCE.search(text)
    if not match:
        raise ValueError(f"{path}: no fenced YAML block found")
    data = yaml.safe_load(match.group(1))
    if not isinstance(data, dict):
        raise ValueError(f"{path}: YAML block must decode to a mapping")
    return data


def load_claim_states(root: Path) -> dict[str, ClaimState]:
    states: dict[str, ClaimState] = {}
    paths: list[Path] = []
    for directory in (root / "research" / "claims", root / "claims"):
        if directory.exists():
            paths.extend(sorted(directory.glob("CLM-*.md")))

    for path in paths:
        data = _extract_yaml(path)
        claim_id = str(data.get("id", "")).strip()
        if not CLAIM_ID.match(claim_id):
            raise ValueError(f"{path}: invalid or missing claim id {claim_id!r}")
        if claim_id in states:
            raise ValueError(f"duplicate claim id {claim_id}")
        states[claim_id] = ClaimState(
            status=str(data.get("status", "")).strip(),
            confidence=str(data.get("confidence", "")).strip(),
        )
    return states


def load_index_states(root: Path) -> tuple[dict[str, ClaimState], list[IndexIssue]]:
    path = root / "research" / "claims" / "README.md"
    if not path.exists():
        return {}, [IndexIssue("MISSING_CLAIM_INDEX", "research/claims/README.md is missing")]

    states: dict[str, ClaimState] = {}
    issues: list[IndexIssue] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        match = CLAIM_ROW.match(line)
        if not match:
            continue
        claim_id, _summary, status, confidence = match.groups()
        if claim_id in states:
            issues.append(IndexIssue("DUPLICATE_CLAIM_INDEX_ROW", f"duplicate row for {claim_id}"))
            continue
        states[claim_id] = ClaimState(status=status.strip(), confidence=confidence.strip())
    return states, issues


def check_claim_index(root: Path) -> list[IndexIssue]:
    actual = load_claim_states(root)
    indexed, issues = load_index_states(root)

    for claim_id in sorted(actual.keys() - indexed.keys()):
        issues.append(IndexIssue("CLAIM_INDEX_OUT_OF_SYNC", f"missing claim row: {claim_id}"))
    for claim_id in sorted(indexed.keys() - actual.keys()):
        issues.append(IndexIssue("CLAIM_INDEX_OUT_OF_SYNC", f"index references absent claim: {claim_id}"))

    for claim_id in sorted(actual.keys() & indexed.keys()):
        expected = actual[claim_id]
        found = indexed[claim_id]
        if expected.status != found.status:
            issues.append(
                IndexIssue(
                    "CLAIM_INDEX_STATUS_MISMATCH",
                    f"{claim_id}: index status {found.status!r} != record status {expected.status!r}",
                )
            )
        if expected.confidence != found.confidence:
            issues.append(
                IndexIssue(
                    "CLAIM_INDEX_CONFIDENCE_MISMATCH",
                    f"{claim_id}: index confidence {found.confidence!r} != record confidence {expected.confidence!r}",
                )
            )
    return issues


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate research/claims/README.md against canonical CLM records")
    parser.add_argument("--root", type=Path, default=repo_root_from_script(), help="repository root")
    args = parser.parse_args(argv)

    root = args.root.resolve()
    try:
        claims = load_claim_states(root)
        issues = check_claim_index(root)
    except Exception as exc:
        print(f"[ERROR] CLAIM_INDEX_CHECK_FAILED :: {exc}")
        return 1

    if issues:
        for issue in issues:
            print(f"[ERROR] {issue.code} :: research/claims/README.md :: {issue.message}")
        return 1

    print(f"Claim index synchronized: {len(claims)} claims")
    return 0


if __name__ == "__main__":
    sys.exit(main())
