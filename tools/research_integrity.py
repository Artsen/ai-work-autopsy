#!/usr/bin/env python3
"""Research Integrity Engine V1.1.

The repository is intentionally human-readable Markdown. This tool treats the
first fenced YAML block in selected records as executable metadata and checks
only invariants we can define deterministically.

It does NOT attempt to decide whether a study is good, whether a gap is closed,
or whether a claim is true. Those remain evidence/judgment problems.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Any, Iterable

import yaml

YAML_FENCE = re.compile(r"```ya?ml\s*\n(.*?)\n```", re.IGNORECASE | re.DOTALL)

ID_PATTERNS = {
    "source": re.compile(r"^[a-z0-9][a-z0-9._-]*$"),
    "evidence": re.compile(r"^EVD-\d{4,}$"),
    "claim": re.compile(r"^CLM-\d{4,}$"),
    "decision": re.compile(r"^DEC-\d{4,}$"),
}

ALLOWED_STATUS = {
    "source": {"candidate", "reviewed", "canonical", "rejected"},
    "evidence": {"extracted", "reviewed", "disputed", "superseded"},
    "claim": {"proposed", "supported", "contested", "rejected", "superseded"},
    "decision": {"proposed", "accepted", "rejected", "superseded"},
}

REQUIRED_FIELDS = {
    "source": {"id", "title", "status", "provenance"},
    "evidence": {"id", "source_id", "status", "title", "source_statement"},
    "claim": {"id", "claim", "status"},
    "decision": {"id", "status", "title", "decision"},
}

CLAIM_EVIDENCE_FIELDS = ("supporting_evidence", "counterevidence", "field_evidence")


@dataclass(frozen=True)
class Record:
    kind: str
    path: Path
    data: dict[str, Any]

    @property
    def id(self) -> str:
        return str(self.data.get("id", "")).strip()

    @property
    def status(self) -> str:
        return str(self.data.get("status", "")).strip()


@dataclass(frozen=True)
class Issue:
    severity: str  # ERROR | WARNING | INFO
    code: str
    path: str
    message: str


def repo_root_from_script() -> Path:
    return Path(__file__).resolve().parents[1]


def extract_yaml(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    match = YAML_FENCE.search(text)
    if not match:
        raise ValueError("no fenced YAML block found")
    loaded = yaml.safe_load(match.group(1))
    if not isinstance(loaded, dict):
        raise ValueError("YAML block must decode to a mapping")
    return loaded


def discover_record_paths(root: Path) -> list[tuple[str, Path]]:
    found: list[tuple[str, Path]] = []

    for path in sorted((root / "research" / "sources").glob("*.md")):
        if "TEMPLATE" not in path.name.upper() and path.name.upper() != "README.MD":
            found.append(("source", path))

    for path in sorted((root / "research" / "evidence").glob("EVD-*.md")):
        found.append(("evidence", path))

    claim_dirs = [root / "research" / "claims", root / "claims"]
    seen_claims: set[Path] = set()
    for directory in claim_dirs:
        if directory.exists():
            for path in sorted(directory.glob("CLM-*.md")):
                if path not in seen_claims:
                    found.append(("claim", path))
                    seen_claims.add(path)

    for path in sorted((root / "decisions").glob("DEC-*.md")):
        if "TEMPLATE" not in path.name.upper():
            found.append(("decision", path))

    return found


def load_records(root: Path) -> tuple[list[Record], list[Issue]]:
    records: list[Record] = []
    issues: list[Issue] = []
    for kind, path in discover_record_paths(root):
        rel = str(path.relative_to(root))
        try:
            data = extract_yaml(path)
            records.append(Record(kind=kind, path=path, data=data))
        except Exception as exc:  # parse failures are integrity failures
            issues.append(Issue("ERROR", "YAML_PARSE_ERROR", rel, str(exc)))
    return records, issues


def _iter_refs(value: Any) -> Iterable[str]:
    if value is None:
        return []
    if isinstance(value, str):
        return [value] if value.strip() else []
    if isinstance(value, list):
        return [str(item) for item in value if str(item).strip()]
    return []


def _rel(root: Path, path: Path) -> str:
    return str(path.relative_to(root))


def derive_evidence_claim_backrefs(records: list[Record]) -> dict[str, set[str]]:
    """Derive evidence -> claim relationships from canonical claim references.

    Claim records are the authored direction of the graph. Evidence-level
    ``related_claims`` fields are legacy/optional metadata and are deliberately
    not required for determining whether an EVD is linked to a claim.
    """
    backrefs: dict[str, set[str]] = {}
    for record in records:
        if record.kind != "claim" or not record.id:
            continue
        for field in CLAIM_EVIDENCE_FIELDS:
            for evidence_id in _iter_refs(record.data.get(field)):
                backrefs.setdefault(evidence_id, set()).add(record.id)
    return backrefs


def validate_records(root: Path, records: list[Record]) -> list[Issue]:
    issues: list[Issue] = []
    by_id: dict[str, Record] = {}

    # Per-record syntax and uniqueness.
    for record in records:
        rel = _rel(root, record.path)
        rid = record.id

        missing = sorted(field for field in REQUIRED_FIELDS[record.kind] if field not in record.data)
        if missing:
            issues.append(Issue("ERROR", "MISSING_REQUIRED_FIELD", rel, f"missing: {', '.join(missing)}"))

        if not rid:
            issues.append(Issue("ERROR", "MISSING_ID", rel, "record has no id"))
            continue

        if not ID_PATTERNS[record.kind].match(rid):
            issues.append(Issue("ERROR", "INVALID_ID_FORMAT", rel, f"{rid!r} is not a valid {record.kind} id"))

        if rid in by_id:
            issues.append(
                Issue(
                    "ERROR",
                    "DUPLICATE_ID",
                    rel,
                    f"{rid} also appears in {_rel(root, by_id[rid].path)}",
                )
            )
        else:
            by_id[rid] = record

        if record.status not in ALLOWED_STATUS[record.kind]:
            issues.append(
                Issue(
                    "ERROR",
                    "INVALID_STATUS",
                    rel,
                    f"{record.status!r} is not valid for {record.kind}",
                )
            )

        if record.kind in {"evidence", "claim", "decision"} and rid and not record.path.name.startswith(rid):
            issues.append(
                Issue(
                    "WARNING",
                    "FILENAME_ID_MISMATCH",
                    rel,
                    f"filename does not start with {rid}",
                )
            )

    evidence_claim_backrefs = derive_evidence_claim_backrefs(records)

    # Source-level provenance.
    for record in records:
        if record.kind != "source":
            continue
        rel = _rel(root, record.path)
        provenance = record.data.get("provenance") or {}
        if not isinstance(provenance, dict):
            issues.append(Issue("ERROR", "INVALID_PROVENANCE", rel, "provenance must be a mapping"))
            continue

        if not provenance.get("canonical_url"):
            issues.append(Issue("WARNING", "MISSING_CANONICAL_URL", rel, "source has no canonical_url"))
        if not provenance.get("retrieved_at"):
            issues.append(Issue("WARNING", "MISSING_RETRIEVED_AT", rel, "source has no retrieved_at"))

        # Existing historical records predate hashing. Keep this a warning in V1.1.
        if record.status == "canonical" and not provenance.get("sha256"):
            issues.append(
                Issue(
                    "WARNING",
                    "MISSING_SOURCE_HASH",
                    rel,
                    "canonical source is not byte-pinned with sha256",
                )
            )
        if record.status == "canonical" and not provenance.get("source_version"):
            issues.append(
                Issue(
                    "INFO",
                    "MISSING_SOURCE_VERSION",
                    rel,
                    "canonical source has no explicit source_version",
                )
            )

    # Evidence relationships.
    for record in records:
        if record.kind != "evidence":
            continue
        rel = _rel(root, record.path)
        source_id = str(record.data.get("source_id", "")).strip()
        target = by_id.get(source_id)
        if not target:
            issues.append(Issue("ERROR", "BROKEN_SOURCE_REFERENCE", rel, f"source_id {source_id!r} does not exist"))
        elif target.kind != "source":
            issues.append(Issue("ERROR", "WRONG_REFERENCE_TYPE", rel, f"source_id {source_id!r} points to {target.kind}"))
        elif target.status == "rejected" and record.status != "superseded":
            issues.append(Issue("WARNING", "EVIDENCE_USES_REJECTED_SOURCE", rel, f"source {source_id} is rejected"))

        source_fp = str(record.data.get("source_fingerprint", "") or "").strip()
        extraction = record.data.get("extraction") or {}
        extraction_fp = extraction.get("source_fingerprint") if isinstance(extraction, dict) else ""
        if record.status == "reviewed" and not source_fp and not extraction_fp:
            issues.append(
                Issue(
                    "INFO",
                    "MISSING_EVIDENCE_FINGERPRINT",
                    rel,
                    "reviewed evidence is not tied to a recorded source fingerprint",
                )
            )

        # Claim -> evidence is canonical. Do not require a copied related_claims backlink.
        if record.id not in evidence_claim_backrefs:
            issues.append(Issue("INFO", "ORPHAN_EVIDENCE", rel, "evidence is not referenced by any claim"))

    # Claim relationships. Claims should prefer EVD-level support.
    for record in records:
        if record.kind != "claim":
            continue
        rel = _rel(root, record.path)
        support = list(_iter_refs(record.data.get("supporting_evidence")))
        legacy_sources = list(_iter_refs(record.data.get("supporting_sources")))
        counter = list(_iter_refs(record.data.get("counterevidence")))
        field_evidence = list(_iter_refs(record.data.get("field_evidence")))

        if legacy_sources:
            issues.append(
                Issue(
                    "WARNING",
                    "LEGACY_SOURCE_LEVEL_CLAIM_SUPPORT",
                    rel,
                    "claim references supporting_sources; prefer supporting_evidence for source -> EVD -> claim traceability",
                )
            )

        for ref in support + counter + field_evidence:
            target = by_id.get(ref)
            if not target:
                issues.append(Issue("ERROR", "BROKEN_EVIDENCE_REFERENCE", rel, f"evidence reference {ref!r} does not exist"))
            elif target.kind != "evidence":
                issues.append(Issue("ERROR", "WRONG_REFERENCE_TYPE", rel, f"{ref!r} should point to evidence, not {target.kind}"))

        if record.status == "supported" and not support:
            issues.append(Issue("ERROR", "SUPPORTED_CLAIM_WITHOUT_EVIDENCE", rel, "supported claim has no supporting_evidence"))

    # Decision relationships and acceptance gates.
    for record in records:
        if record.kind != "decision":
            continue
        rel = _rel(root, record.path)
        accepted = record.status == "accepted"

        ref_fields = {
            "related_sources": "source",
            "related_evidence": "evidence",
            "related_claims": "claim",
            "supersedes": "decision",
            "superseded_by": "decision",
        }

        for field, expected_kind in ref_fields.items():
            for ref in _iter_refs(record.data.get(field)):
                target = by_id.get(ref)
                if not target:
                    severity = "ERROR" if accepted and field in {"related_sources", "related_evidence"} else "WARNING"
                    issues.append(Issue(severity, "BROKEN_DECISION_REFERENCE", rel, f"{field} references missing {ref!r}"))
                    continue
                if target.kind != expected_kind:
                    issues.append(
                        Issue(
                            "ERROR",
                            "WRONG_REFERENCE_TYPE",
                            rel,
                            f"{field} reference {ref!r} points to {target.kind}, expected {expected_kind}",
                        )
                    )
                    continue

                if accepted and expected_kind == "source" and target.status in {"candidate", "rejected"}:
                    issues.append(
                        Issue(
                            "ERROR",
                            "ACCEPTED_DECISION_WEAK_SOURCE_STATE",
                            rel,
                            f"accepted decision depends on {ref} with source status {target.status}",
                        )
                    )
                if accepted and expected_kind == "evidence" and target.status in {"extracted", "superseded"}:
                    issues.append(
                        Issue(
                            "ERROR",
                            "ACCEPTED_DECISION_WEAK_EVIDENCE_STATE",
                            rel,
                            f"accepted decision depends on {ref} with evidence status {target.status}",
                        )
                    )
                if accepted and expected_kind == "evidence" and target.status == "disputed":
                    issues.append(
                        Issue(
                            "WARNING",
                            "ACCEPTED_DECISION_DISPUTED_EVIDENCE",
                            rel,
                            f"accepted decision depends on disputed evidence {ref}",
                        )
                    )

    issues.extend(validate_evidence_index(root, records))
    return issues


def validate_evidence_index(root: Path, records: list[Record]) -> list[Issue]:
    """Compare the human-facing EVD ledger table with actual EVD files.

    This is intentionally narrow. It does not infer whether prose summaries are
    stale; it only checks the deterministic set of IDs represented in the table.
    """
    index_path = root / "research" / "evidence" / "README.md"
    if not index_path.exists():
        return [Issue("WARNING", "MISSING_EVIDENCE_INDEX", "research/evidence/README.md", "evidence index is missing")]

    text = index_path.read_text(encoding="utf-8")
    indexed = set(re.findall(r"\|\s*(EVD-\d{4,})\s*\|", text))
    actual = {r.id for r in records if r.kind == "evidence" and r.id}

    issues: list[Issue] = []
    missing = sorted(actual - indexed)
    stale = sorted(indexed - actual)
    if missing:
        issues.append(
            Issue(
                "ERROR",
                "INDEX_OUT_OF_SYNC",
                "research/evidence/README.md",
                f"missing evidence IDs: {', '.join(missing)}",
            )
        )
    if stale:
        issues.append(
            Issue(
                "ERROR",
                "INDEX_OUT_OF_SYNC",
                "research/evidence/README.md",
                f"index references absent evidence IDs: {', '.join(stale)}",
            )
        )
    return issues


def run_check(root: Path) -> tuple[list[Record], list[Issue]]:
    records, parse_issues = load_records(root)
    issues = parse_issues + validate_records(root, records)
    severity_order = {"ERROR": 0, "WARNING": 1, "INFO": 2}
    issues.sort(key=lambda i: (severity_order[i.severity], i.code, i.path, i.message))
    return records, issues


def render_text(records: list[Record], issues: list[Issue]) -> str:
    counts = {
        "source": sum(r.kind == "source" for r in records),
        "evidence": sum(r.kind == "evidence" for r in records),
        "claim": sum(r.kind == "claim" for r in records),
        "decision": sum(r.kind == "decision" for r in records),
    }
    severity_counts = {s: sum(i.severity == s for i in issues) for s in ("ERROR", "WARNING", "INFO")}

    lines = [
        "Research Integrity Engine V1.1",
        "=" * 30,
        f"records: {counts['source']} sources, {counts['evidence']} evidence, {counts['claim']} claims, {counts['decision']} decisions",
        f"issues:  {severity_counts['ERROR']} errors, {severity_counts['WARNING']} warnings, {severity_counts['INFO']} info",
        "",
    ]
    for issue in issues:
        lines.append(f"[{issue.severity}] {issue.code} :: {issue.path} :: {issue.message}")
    if not issues:
        lines.append("No integrity issues found.")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate the AI Work Autopsy research ledger")
    parser.add_argument("--root", type=Path, default=repo_root_from_script(), help="repository root")
    parser.add_argument("--json", action="store_true", dest="as_json", help="emit machine-readable JSON")
    parser.add_argument("--fail-on-warn", action="store_true", help="return non-zero when warnings exist")
    args = parser.parse_args(argv)

    root = args.root.resolve()
    records, issues = run_check(root)

    if args.as_json:
        payload = {
            "records": {
                "source": sum(r.kind == "source" for r in records),
                "evidence": sum(r.kind == "evidence" for r in records),
                "claim": sum(r.kind == "claim" for r in records),
                "decision": sum(r.kind == "decision" for r in records),
            },
            "issues": [asdict(issue) for issue in issues],
        }
        print(json.dumps(payload, indent=2, sort_keys=True))
    else:
        print(render_text(records, issues))

    errors = any(i.severity == "ERROR" for i in issues)
    warnings = any(i.severity == "WARNING" for i in issues)
    if errors or (args.fail_on_warn and warnings):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
