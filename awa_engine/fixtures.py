"""Historical fixture importers for the AUTO-0002 baseline.

These importers are intentionally migration-oriented.  They do not replay the
original model/search work and they do not invent receipts that were never
preserved.  Their job is to map frozen historical AWA artifacts into the new
semantic ledger so dependency/failure/revision behavior can be tested.
"""

from __future__ import annotations

import json
from pathlib import Path
import re
from typing import Any

from .ledger import Ledger


ROOT = Path(__file__).resolve().parents[1]

DR0002_BENCHMARK = ROOT / "research/benchmarks/AUTO-0001-dr0002-semantic-v0.json"
DR0002_CROSSWALK = ROOT / "research/DR-0002-source-crosswalk.json"
PUBLICATION_FIXTURE = ROOT / "research/benchmarks/AUTO-0001-publication-clm0004-v0.json"


DR0002_RUN_ID = "RUN-AUTO-BENCH-DR0002"
PUBLICATION_RUN_ID = "RUN-AUTO-PUB-CLM0004"


def _load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _safe_token(value: str) -> str:
    return re.sub(r"[^A-Za-z0-9_.-]+", "-", value).strip("-")


def _read_text(relative_path: str) -> str:
    return (ROOT / relative_path).read_text(encoding="utf-8")


def _top_level_scalar(text: str, key: str) -> str | None:
    """Extract a simple unindented YAML scalar from a fenced record.

    This avoids making the baseline importer depend on PyYAML.  It is only used
    for the small frozen publication fixture, not as a general YAML parser.
    """

    pattern = re.compile(rf"(?m)^{re.escape(key)}:\s*[\"']?([^\n\"']+?)[\"']?\s*$")
    match = pattern.search(text)
    return None if match is None else match.group(1).strip()


def _first_sha256(text: str) -> str | None:
    match = re.search(r"(?m)^\s*sha256:\s*[\"']?([a-f0-9]{64})", text)
    return None if match is None else match.group(1)


def import_dr0002_reference(ledger: Ledger) -> str:
    """Import the frozen DR-0002 -> DEC-0011 reference trajectory."""

    benchmark = _load_json(DR0002_BENCHMARK)
    crosswalk = _load_json(DR0002_CROSSWALK)
    run_id = DR0002_RUN_ID

    ledger.create_record(
        record_id=run_id,
        kind="ResearchRun",
        run_id=run_id,
        status="running",
        payload={
            "benchmark_id": benchmark["benchmark_id"],
            "baseline_commit": benchmark["baseline_commit"],
            "migration_mode": "historical_import",
            "historical_search_receipt_granularity": "aggregate_only",
            "recorded_gaps": [
                "fine-grained original search-query/response receipts are not fully preserved"
            ],
        },
    )
    ledger.create_record(
        record_id="BRIEF-DR0002",
        kind="ResearchBrief",
        run_id=run_id,
        status="frozen",
        payload=benchmark["research_brief"],
    )
    ledger.link_dependency(run_id, "BRIEF-DR0002", "has_brief", propagates_staleness=False)

    ledger.create_record(
        record_id="BRANCH-DR0002-PRIOR-ART",
        kind="ResearchBranch",
        run_id=run_id,
        status="complete",
        payload={
            "information_objective": "build-vs-borrow prior-art discovery",
            "historical_source": "DR-0002",
        },
    )
    ledger.link_dependency(
        "BRIEF-DR0002",
        "BRANCH-DR0002-PRIOR-ART",
        "scopes_branch",
        propagates_staleness=True,
    )

    ledger.create_record(
        record_id="SEARCH-DR0002-HISTORICAL-AGGREGATE",
        kind="SearchReceipt",
        run_id=run_id,
        status="complete_with_recorded_gaps",
        payload={
            "granularity": "aggregate_only",
            "conceptual_source_families": benchmark["historical_counts"][
                "conceptual_source_families"
            ],
            "gap": "the historical run preserves source intake/crosswalk state but not every original search interaction as a first-class receipt",
        },
    )
    ledger.link_dependency(
        "BRANCH-DR0002-PRIOR-ART",
        "SEARCH-DR0002-HISTORICAL-AGGREGATE",
        "produced_search_receipt",
        propagates_staleness=True,
    )
    ledger.record_attempt(
        attempt_id="ATTEMPT-DR0002-HISTORICAL-SEARCH-IMPORT",
        run_id=run_id,
        operation_id="historical-search-import",
        attempt_type="historical_import",
        status="success",
        outcome="aggregate_receipt_imported",
        output_value={"source_families": 47},
        metadata={"receipt_granularity": "aggregate_only"},
    )

    representation_by_source_and_hash: dict[tuple[str, str], str] = {}

    for source in crosswalk["records"]:
        source_id = source["source_id"]
        candidate_id = f"SCAND-{_safe_token(source_id)}"
        ledger.create_record(
            record_id=candidate_id,
            kind="SourceCandidate",
            run_id=run_id,
            status="resolved",
            payload={
                "acquisition_id": source["acquisition_id"],
                "dr_citation": source["dr_citation"],
                "citation_correction": source.get("citation_correction"),
            },
        )
        ledger.link_dependency(
            "SEARCH-DR0002-HISTORICAL-AGGREGATE",
            candidate_id,
            "returned_candidate",
            propagates_staleness=False,
        )

        ledger.create_record(
            record_id=source_id,
            kind="SourceObject",
            run_id=run_id,
            status=source.get("acquisition_status", "acquired"),
            payload={
                "conceptual_identity": source["conceptual_identity"],
                "reviewed_version": source["reviewed_version"],
                "source_record": source["source_record"],
                "redistribution": source["redistribution"],
            },
        )
        ledger.link_dependency(
            candidate_id,
            source_id,
            "resolved_as",
            propagates_staleness=False,
        )

        reviewed_hashes = source.get("reviewed_representation_sha256", [])
        if isinstance(reviewed_hashes, str):
            reviewed_hashes = [reviewed_hashes]
        for fingerprint in reviewed_hashes:
            rep_id = f"REP-{_safe_token(source_id)}-{fingerprint[:12]}"
            ledger.create_record(
                record_id=rep_id,
                kind="SourceRepresentation",
                run_id=run_id,
                status="inspected",
                payload={
                    "source_object_id": source_id,
                    "sha256": fingerprint,
                    "reviewed_version": source["reviewed_version"],
                    "primary_artifact": source["primary_artifact"],
                    "representation_inventory": source["artifacts"],
                },
            )
            ledger.link_dependency(
                source_id,
                rep_id,
                "has_representation",
                propagates_staleness=True,
            )
            representation_by_source_and_hash[(source_id, fingerprint)] = rep_id

    # Preserve original candidate-evidence identity separately from the final
    # reviewed set.  EVD-0056 was the one historical candidate split into two
    # reviewed records, producing EVD-0099.
    for n in range(34, 99):
        evd_id = f"EVD-{n:04d}"
        candidate_id = f"ECAND-{evd_id}"
        ledger.create_record(
            record_id=candidate_id,
            kind="EvidenceCandidate",
            run_id=run_id,
            status="reviewed_historically",
            payload={"historical_candidate_id": evd_id},
        )

    final_evidence: dict[str, dict[str, Any]] = {
        entry["id"]: entry for entry in crosswalk["candidate_evidence_index"]
    }
    for evd_id, entry in sorted(final_evidence.items()):
        source_id = entry["source_id"]
        fingerprint = entry["locator"]["artifact_sha256"]
        rep_id = representation_by_source_and_hash[(source_id, fingerprint)]
        ledger.create_record(
            record_id=evd_id,
            kind="EvidenceRecord",
            run_id=run_id,
            status="reviewed",
            payload={
                "title": entry["title"],
                "path": entry["path"],
                "source_id": source_id,
                "source_representation_id": rep_id,
                "locator": entry["locator"],
                "review_id": "REV-0010",
                "canonical_claim_edges_added": 0,
            },
        )
        ledger.link_dependency(
            rep_id,
            evd_id,
            "supports_extraction",
            propagates_staleness=True,
        )
        original_candidate = "ECAND-EVD-0056" if evd_id == "EVD-0099" else f"ECAND-{evd_id}"
        ledger.link_dependency(
            original_candidate,
            evd_id,
            "reviewed_as",
            propagates_staleness=True,
        )

    ledger.create_record(
        record_id="REV-0010",
        kind="ReviewRun",
        run_id=run_id,
        status="complete",
        payload={
            "role": "source-bounded evidence adjudication",
            "historical_result": "64 original candidates accepted; one split; zero rejected; zero deferred",
        },
    )
    ledger.create_record(
        record_id="ADJ-REV-0010",
        kind="Decision",
        run_id=run_id,
        status="complete",
        payload={
            "review_id": "REV-0010",
            "resulting_reviewed_evidence": 66,
            "split_mapping": {"EVD-0056": ["EVD-0056", "EVD-0099"]},
        },
    )
    ledger.link_dependency("REV-0010", "ADJ-REV-0010", "adjudicated_by")
    for n in range(34, 100):
        ledger.link_dependency(
            "ADJ-REV-0010",
            f"EVD-{n:04d}",
            "accepted_reviewed_record",
            propagates_staleness=True,
        )

    ledger.create_record(
        record_id="SYN-REV-0011",
        kind="SynthesisView",
        run_id=run_id,
        status="complete",
        payload={
            "historical_artifact": "reviews/REV-0011-dr-0002-build-vs-borrow-and-claim-pressure.md",
            "canonical_claim_edges_added": 0,
            "role": "architecture and claim-pressure synthesis",
        },
    )
    for n in range(34, 100):
        ledger.link_dependency(
            f"EVD-{n:04d}",
            "SYN-REV-0011",
            "synthesis_input",
            propagates_staleness=True,
        )

    ledger.create_record(
        record_id="DEC-0011-PROPOSED",
        kind="Decision",
        run_id=run_id,
        status="proposed",
        payload={"role": "pre-challenge build-vs-borrow decision"},
    )
    ledger.link_dependency("SYN-REV-0011", "DEC-0011-PROPOSED", "proposed_decision")

    ledger.create_record(
        record_id="REV-0012",
        kind="ReviewRun",
        run_id=run_id,
        status="complete",
        payload={
            "conditions": benchmark["challenge_receipt"]["conditions"],
            "valid_trials": benchmark["challenge_receipt"]["valid_trials"],
            "historical_result": benchmark["challenge_receipt"]["historical_result"],
            "independent_evidence_sources": False,
            "same_model_conditions": True,
        },
    )
    ledger.link_dependency(
        "DEC-0011-PROPOSED", "REV-0012", "challenge_of", propagates_staleness=True
    )
    ledger.record_attempt(
        attempt_id="ATTEMPT-REV0012-BLIND",
        run_id=run_id,
        operation_id="REV-0012/blind",
        attempt_type="epistemic_repeat",
        status="success",
        outcome="revise",
        metadata={
            "condition": "blind",
            "provenance_distinct": True,
            "independent_evidence": False,
        },
    )
    ledger.record_attempt(
        attempt_id="ATTEMPT-REV0012-INFORMED",
        run_id=run_id,
        operation_id="REV-0012/informed",
        attempt_type="epistemic_repeat",
        status="success",
        outcome="revise",
        metadata={
            "condition": "informed",
            "provenance_distinct": True,
            "independent_evidence": False,
        },
    )

    ledger.create_record(
        record_id="ADJ-REV-0012",
        kind="Decision",
        run_id=run_id,
        status="complete",
        payload={
            "review_id": "REV-0012",
            "accepted_disposition": benchmark["challenge_receipt"]["accepted_disposition"],
            "same_model_convergence_not_independence": True,
        },
    )
    ledger.link_dependency("REV-0012", "ADJ-REV-0012", "adjudicated_by")

    ledger.create_record(
        record_id="DEC-0011",
        kind="Decision",
        run_id=run_id,
        status="accepted",
        payload={
            "historical_artifact": "decisions/DEC-0011-standards-at-boundaries.md",
            "result": "revised_then_accepted",
        },
    )
    ledger.link_dependency("ADJ-REV-0012", "DEC-0011", "accepted_decision")

    ledger.create_record(
        record_id="PUB-DEC-0011",
        kind="PublicationArtifact",
        run_id=run_id,
        status="complete",
        payload={
            "source_decision": "DEC-0011",
            "artifact": "decisions/DEC-0011-standards-at-boundaries.md",
        },
    )
    ledger.link_dependency("DEC-0011", "PUB-DEC-0011", "published_as")

    ledger.set_status(
        run_id,
        "complete_with_recorded_gaps",
        cause="historical migration fixture complete",
        metadata={"search_receipts": "aggregate_only"},
    )
    return run_id


def import_publication_reference(ledger: Ledger) -> str:
    """Import the frozen CLM-0004 publication companion fixture."""

    fixture = _load_json(PUBLICATION_FIXTURE)
    run_id = PUBLICATION_RUN_ID

    ledger.create_record(
        record_id=run_id,
        kind="ResearchRun",
        run_id=run_id,
        status="running",
        payload={
            "fixture_id": fixture["fixture_id"],
            "baseline_commit": fixture["baseline_commit"],
            "purpose": fixture["purpose"],
        },
    )
    ledger.create_record(
        record_id="BRIEF-PUB-CLM0004",
        kind="ResearchBrief",
        run_id=run_id,
        status="frozen",
        payload={"objective": fixture["purpose"]},
    )
    ledger.link_dependency(run_id, "BRIEF-PUB-CLM0004", "has_brief", propagates_staleness=False)

    for evidence in fixture["supporting_evidence"]:
        evd_id = evidence["id"]
        text = _read_text(evidence["path"])
        source_id = _top_level_scalar(text, "source_id") or f"unknown-source-{evd_id.lower()}"
        source_record_path = f"research/sources/{source_id}.md"
        source_record = ROOT / source_record_path
        source_text = source_record.read_text(encoding="utf-8") if source_record.is_file() else ""
        source_sha = _first_sha256(source_text)

        if ledger.maybe_get_record(source_id) is None:
            ledger.create_record(
                record_id=source_id,
                kind="SourceObject",
                run_id=run_id,
                status="resolved" if source_record.is_file() else "primary_source_unavailable",
                payload={
                    "source_record": source_record_path if source_record.is_file() else None,
                    "fixture_scope": "publication companion",
                },
            )

        rep_token = (source_sha or evidence["git_blob_sha1"])[:12]
        rep_id = f"REP-PUB-{_safe_token(source_id)}-{rep_token}"
        if ledger.maybe_get_record(rep_id) is None:
            ledger.create_record(
                record_id=rep_id,
                kind="SourceRepresentation",
                run_id=run_id,
                status="inspected" if source_sha else "complete_with_recorded_gaps",
                payload={
                    "source_object_id": source_id,
                    "source_record_sha256": source_sha,
                    "evidence_record_path": evidence["path"],
                    "fixture_note": (
                        "source representation fingerprint recovered from source record"
                        if source_sha
                        else "fixture preserves evidence identity but source-record SHA was not mechanically recovered"
                    ),
                },
            )
            ledger.link_dependency(source_id, rep_id, "has_representation")

        ledger.create_record(
            record_id=evd_id,
            kind="EvidenceRecord",
            run_id=run_id,
            status="reviewed",
            payload={
                "path": evidence["path"],
                "git_blob_sha1": evidence["git_blob_sha1"],
                "role": evidence["role"],
                "source_id": source_id,
                "source_representation_id": rep_id,
            },
        )
        ledger.link_dependency(rep_id, evd_id, "supports_extraction")

    claim = fixture["claim"]
    ledger.create_record(
        record_id=claim["id"],
        kind="ClaimRecord",
        run_id=run_id,
        status=claim["status"],
        payload={
            "path": claim["path"],
            "git_blob_sha1": claim["git_blob_sha1"],
            "wording": claim["accepted_core"],
            "publisher_must_preserve": fixture["publisher_must_preserve"],
            "prohibited_widenings": fixture["prohibited_widenings"],
        },
    )
    for evidence in fixture["supporting_evidence"]:
        ledger.link_dependency(
            evidence["id"], claim["id"], "supports_claim", propagates_staleness=True
        )

    span_id = "SPAN-CLM0004-01"
    artifact_id = "PUB-CLM0004-SECTION5"
    ledger.create_record(
        record_id=span_id,
        kind="PublicationSpan",
        run_id=run_id,
        status="complete",
        payload={
            "claim_id": claim["id"],
            "reference_publication": fixture["reference_publication"],
            "traceability_requirements": fixture["traceability_requirements"],
        },
    )
    ledger.link_dependency(claim["id"], span_id, "rendered_as")

    ledger.create_record(
        record_id=artifact_id,
        kind="PublicationArtifact",
        run_id=run_id,
        status="complete",
        payload={
            "reference_publication": fixture["reference_publication"],
            "comparison_rule": fixture["comparison_rule"],
        },
    )
    ledger.link_dependency(span_id, artifact_id, "contained_in")

    ledger.set_status(run_id, "complete", cause="publication fixture imported")
    return run_id
