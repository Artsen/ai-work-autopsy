#!/usr/bin/env python3
"""Build the frozen framework-scrubbed EVD corpus for EXP-0009.

The blind clustering condition receives only the generated corpus JSON, never this
script's manifest or the original EVD files. Canonical EVD IDs, source slugs, titles,
and project-authored use/caveat fields are withheld from the model. The manifest
keeps the reversible mapping for post-run unblinding.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import random
import re
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE_DIR = ROOT / "research" / "evidence"
OUTPUT_DIR = ROOT / "experiments" / "EXP-0009" / "stimuli"
CORPUS_PATH = OUTPUT_DIR / "blind-corpus-v1.json"
MANIFEST_PATH = OUTPUT_DIR / "blind-corpus-v1.manifest.json"
BUILDER_PATH = ROOT / "tools" / "build_exp0009_blind_corpus.py"
SEED = 9009
SCHEMA = "exp-0009-framework-blind-corpus-v1"

YAML_FENCE = re.compile(r"```ya?ml\s*\n(.*?)\n```", re.IGNORECASE | re.DOTALL)
EVD_ID = re.compile(r"^EVD-\d{4,}$")

# Only fields close to the source report/measurement are supplied. Project-created
# titles, `our_use`, tags, related claims, caveats, does-not-show judgments, and
# extraction/review prose are deliberately withheld to reduce producer framing.
SOURCE_BOUNDED_FIELDS = (
    "type",
    "source_statement",
    "what_was_measured_or_examined",
    "authors_interpretation",
    "scope",
)

BLIND_OUTPUT_FIELDS = (
    "blind_id",
    "source_family_id",
    "evidence_type",
    "source_statement",
    "what_was_measured_or_examined",
    "authors_interpretation",
    "scope",
)

# These are application-specific leak sentinels, not a ban on ordinary English
# words such as "verify" or "state" when they legitimately occur in evidence.
LEAK_PATTERNS = {
    "canonical_evd_id": re.compile(r"\bEVD-\d{4,}\b"),
    "claim_id": re.compile(r"\bCLM-\d{4,}\b"),
    "decision_id": re.compile(r"\bDEC-\d{4,}\b"),
    "retired_framework_uppercase_label": re.compile(r"\b(?:CHOOSE|GROUND|COLLABORATE|VERIFY|COMPOUND)\b"),
    "replacement_candidate_sequence": re.compile(r"ALLOCATE\s*(?:/|->)\s*STATE\s*(?:/|->)\s*EVALUATE\s*(?:/|->)\s*ADAPT"),
    "forbidden_field_name": re.compile(
        r'"(?:id|source_id|title|our_use|related_claims|tags|caveats|does_not_show|reviews|extraction)"\s*:'
    ),
}


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def extract_yaml(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    match = YAML_FENCE.search(text)
    if not match:
        raise ValueError(f"{path.relative_to(ROOT)}: no fenced YAML block")
    data = yaml.safe_load(match.group(1))
    if not isinstance(data, dict):
        raise ValueError(f"{path.relative_to(ROOT)}: YAML block is not a mapping")
    return data


def clean_value(value: Any) -> Any:
    """Keep JSON-compatible source fields without inventing missing values."""
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    if isinstance(value, list):
        return [clean_value(item) for item in value]
    if isinstance(value, dict):
        return {str(key): clean_value(item) for key, item in value.items()}
    return str(value)


def build() -> tuple[dict[str, Any], dict[str, Any]]:
    internal_records: list[dict[str, Any]] = []
    excluded: list[dict[str, str]] = []
    input_receipts: dict[str, str] = {}

    paths = sorted(EVIDENCE_DIR.glob("EVD-*.md"))
    if not paths:
        raise RuntimeError("no EVD files found")

    seen_ids: set[str] = set()
    for path in paths:
        rel = path.relative_to(ROOT).as_posix()
        text = path.read_text(encoding="utf-8")
        input_receipts[rel] = sha256_text(text)
        data = extract_yaml(path)
        evd_id = str(data.get("id", "")).strip()
        if not EVD_ID.fullmatch(evd_id):
            raise ValueError(f"{rel}: invalid or missing EVD id {evd_id!r}")
        if evd_id in seen_ids:
            raise ValueError(f"duplicate EVD id {evd_id}")
        seen_ids.add(evd_id)

        status = str(data.get("status", "")).strip()
        if status != "reviewed":
            excluded.append({"id": evd_id, "file": rel, "status": status or "missing"})
            continue

        source_id = str(data.get("source_id", "")).strip()
        if not source_id:
            raise ValueError(f"{rel}: reviewed EVD has no source_id")
        internal = {"evd_id": evd_id, "source_id": source_id}
        for field in SOURCE_BOUNDED_FIELDS:
            if field in data:
                internal[field] = clean_value(data[field])
        internal_records.append(internal)

    random.Random(SEED).shuffle(internal_records)

    source_aliases: dict[str, str] = {}
    blind_records: list[dict[str, Any]] = []
    record_mapping: list[dict[str, str]] = []
    for position, internal in enumerate(internal_records, start=1):
        blind_id = f"B{position:03d}"
        source_id = str(internal["source_id"])
        if source_id not in source_aliases:
            source_aliases[source_id] = f"S{len(source_aliases) + 1:03d}"
        source_family_id = source_aliases[source_id]

        record: dict[str, Any] = {
            "blind_id": blind_id,
            "source_family_id": source_family_id,
        }
        if "type" in internal:
            record["evidence_type"] = internal["type"]
        for field in (
            "source_statement",
            "what_was_measured_or_examined",
            "authors_interpretation",
            "scope",
        ):
            if field in internal:
                record[field] = internal[field]
        blind_records.append(record)
        record_mapping.append(
            {
                "blind_id": blind_id,
                "evd_id": str(internal["evd_id"]),
                "source_family_id": source_family_id,
                "source_id": source_id,
            }
        )

    corpus = {
        "schema": SCHEMA,
        "purpose": "framework-blind inductive clustering stimulus",
        "selection_rule": "all canonical EVD records with literal status reviewed at the freeze commit",
        "ordering": {"method": "deterministic_shuffle_then_alias", "seed": SEED},
        "fields": list(BLIND_OUTPUT_FIELDS),
        "record_count": len(blind_records),
        "source_family_count": len(source_aliases),
        "records": blind_records,
    }

    corpus_text = json.dumps(corpus, ensure_ascii=False, indent=2, sort_keys=False) + "\n"
    leaks = {name: pattern.findall(corpus_text) for name, pattern in LEAK_PATTERNS.items() if pattern.search(corpus_text)}
    if leaks:
        raise RuntimeError(f"framework/project-state leak detected in blind corpus: {sorted(leaks)}")

    builder_text = BUILDER_PATH.read_text(encoding="utf-8")
    input_set_text = json.dumps(input_receipts, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    source_mapping = [
        {"source_family_id": alias, "source_id": source_id}
        for source_id, alias in source_aliases.items()
    ]
    manifest = {
        "schema": SCHEMA + "-manifest",
        "builder": "tools/build_exp0009_blind_corpus.py",
        "builder_sha256_lf_utf8": sha256_text(builder_text),
        "selection_rule": corpus["selection_rule"],
        "source_bounded_input_fields": list(SOURCE_BOUNDED_FIELDS),
        "blind_output_fields": list(BLIND_OUTPUT_FIELDS),
        "explicitly_withheld_fields": [
            "canonical EVD id",
            "canonical source id/slug",
            "project-created title",
            "our_use",
            "related_claims",
            "tags",
            "caveats",
            "does_not_show",
            "extraction",
            "reviews",
        ],
        "shuffle_seed": SEED,
        "source_file_count": len(paths),
        "included_reviewed_count": len(blind_records),
        "blind_source_family_count": len(source_aliases),
        "record_mapping": record_mapping,
        "source_mapping": source_mapping,
        "excluded_nonreviewed": excluded,
        "input_sha256_lf_utf8": input_receipts,
        "input_set_sha256": sha256_text(input_set_text),
        "corpus_sha256_lf_utf8": sha256_text(corpus_text),
        "leak_checks": {name: "pass" for name in LEAK_PATTERNS},
        "notes": [
            "The manifest is not supplied to the blind clustering model.",
            "Canonical EVD IDs and source slugs are pseudonymized so chronology/batch numbering and source-name semantics are not clustering cues.",
            "Blind source-family IDs preserve same-source dependence so evidence-record count is not confused with source independence.",
            "Project-created titles, caveats, does-not-show judgments, use fields, tags, and review/extraction prose are withheld because they can encode producer framing.",
            "The manifest fingerprints the builder and every EVD input rather than embedding the live Git HEAD, so --check remains reproducible after the generated files themselves are committed.",
            "The exact experiment freeze commit is recorded separately after the generated corpus is committed; it must not be inferred from a mutable runtime HEAD field in this receipt.",
            "This builder does not claim the selected corpus is unbiased; it only reduces project-ontology leakage from the corpus already selected by the project.",
        ],
    }
    return corpus, manifest


def render_json(value: dict[str, Any]) -> str:
    return json.dumps(value, ensure_ascii=False, indent=2, sort_keys=False) + "\n"


def write_outputs(check: bool) -> int:
    corpus, manifest = build()
    expected = {
        CORPUS_PATH: render_json(corpus),
        MANIFEST_PATH: render_json(manifest),
    }

    if check:
        missing_or_changed = []
        for path, text in expected.items():
            if not path.is_file() or path.read_text(encoding="utf-8") != text:
                missing_or_changed.append(path.relative_to(ROOT).as_posix())
        if missing_or_changed:
            print("EXP-0009 blind corpus outputs are missing or stale:")
            for path in missing_or_changed:
                print(f"- {path}")
            return 1
        print(
            f"EXP-0009 blind corpus reproducible: {len(corpus['records'])} reviewed EVDs, "
            f"{corpus['source_family_count']} blind source families"
        )
        return 0

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    for path, text in expected.items():
        path.write_text(text, encoding="utf-8")
    print(
        f"Wrote {CORPUS_PATH.relative_to(ROOT)} and {MANIFEST_PATH.relative_to(ROOT)} "
        f"with {len(corpus['records'])} reviewed EVDs across {corpus['source_family_count']} blind source families"
    )
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify committed outputs reproduce exactly")
    args = parser.parse_args()
    return write_outputs(check=args.check)


if __name__ == "__main__":
    raise SystemExit(main())
