"""Executable benchmark adapter for the AUTO-0001 frozen reference fixtures.

The low-level historical importers in :mod:`awa_engine.fixtures` deliberately map
what was preserved without inventing missing history. This module adds the small
semantic behaviors that the frozen AUTO-0001 acceptance benchmark asks the
prototype to demonstrate.

It is still not an orchestration engine. There are no queues, workers, leases,
timers, search providers, model calls, or workflow replay here.
"""

from __future__ import annotations

from typing import Any, Mapping, Sequence

from .fixtures import (
    DR0002_BENCHMARK,
    PUBLICATION_FIXTURE,
    _load_json,
    import_dr0002_reference,
    import_publication_reference,
)
from .ledger import Ledger, LedgerError


def _artifact_by_role(benchmark: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return {artifact["role"]: artifact for artifact in benchmark["reference_artifacts"]}


def load_dr0002_benchmark(ledger: Ledger) -> str:
    """Import DR-0002 and add the frozen challenge/synthesis semantics.

    No historical prose or model output is reconstructed. Where the frozen
    benchmark gives us an artifact path and blob hash, the ledger preserves that
    reference. Missing receipts remain missing rather than being fabricated.
    """

    run_id = import_dr0002_reference(ledger)
    benchmark = _load_json(DR0002_BENCHMARK)
    artifacts = _artifact_by_role(benchmark)

    synthesis = ledger.get_record("SYN-REV-0011")
    synthesis_payload = dict(synthesis.payload)
    synthesis_payload.update(
        {
            "counterpressure": [
                "The corpus is broad but not exhaustive prior-art research for every future capability.",
                "Several standards/docs are version-sensitive or immature; borrowing does not mean the reviewed version is forever preferred.",
                "Migration-cost estimates are qualitative rather than measured person-hours.",
                "No interoperability spike or round-trip export test was performed.",
                "No external human reviewer challenged the adjudication.",
                "The reviewer had full project context; REV-0011 was an informed architecture judgment, not an independent blind audit.",
            ],
            "limitations_preserved_from": artifacts[
                "architecture_and_claim_pressure_synthesis"
            ],
        }
    )
    ledger.update_payload("SYN-REV-0011", synthesis_payload, merge=False)

    # The historical review packet was frozen as committed files before the two
    # API conditions executed. Represent the packet as a ReviewRun state so the
    # prototype does not need a new ontology type solely for a benchmark fixture.
    packet_id = "REV-0012-PACKET"
    if ledger.maybe_get_record(packet_id) is None:
        packet_roles = [
            "challenge_config",
            "challenge_developer_prompt",
            "challenge_blind_stimulus",
            "challenge_informed_appendix",
        ]
        ledger.create_record(
            record_id=packet_id,
            kind="ReviewRun",
            run_id=run_id,
            status="frozen",
            payload={
                "role": "frozen_challenge_packet",
                "review_id": "REV-0012",
                "frozen_before_execution": True,
                "artifacts": [artifacts[role] for role in packet_roles],
            },
        )
        ledger.link_dependency(
            "DEC-0011-PROPOSED",
            packet_id,
            "frozen_challenge_of",
            propagates_staleness=True,
        )

    # Raw condition outputs remain first-class review artifacts rather than
    # disappearing into the later adjudication/decision record.
    raw_conditions = [
        ("blind", "challenge_raw_blind_result", "REV-0012-RAW-BLIND"),
        ("informed", "challenge_raw_informed_result", "REV-0012-RAW-INFORMED"),
    ]
    for condition, artifact_role, raw_id in raw_conditions:
        if ledger.maybe_get_record(raw_id) is None:
            ledger.create_record(
                record_id=raw_id,
                kind="ReviewRun",
                run_id=run_id,
                status="complete",
                payload={
                    "role": "raw_review_output",
                    "parent_review_id": "REV-0012",
                    "condition": condition,
                    "artifact": artifacts[artifact_role],
                    "verdict": "revise",
                    "raw_content_reconstructed": False,
                },
            )
            ledger.link_dependency(
                packet_id,
                raw_id,
                "executed_from_frozen_packet",
                propagates_staleness=True,
            )
            ledger.link_dependency(
                raw_id,
                "REV-0012",
                "contributed_observation",
                propagates_staleness=True,
            )

    for attempt_id, raw_id in [
        ("ATTEMPT-REV0012-BLIND", "REV-0012-RAW-BLIND"),
        ("ATTEMPT-REV0012-INFORMED", "REV-0012-RAW-INFORMED"),
    ]:
        attempt = ledger.get_attempt(attempt_id)
        raw = ledger.get_record(raw_id)
        payload = dict(raw.payload)
        payload["execution_attempt_id"] = attempt.id
        payload["provenance_distinct_not_independent"] = True
        ledger.update_payload(raw_id, payload, merge=False)

    return run_id


def adjudicate_evidence_candidate(
    ledger: Ledger,
    *,
    candidate_id: str,
    adjudication_id: str,
    disposition: str,
    reviewed_records: Sequence[Mapping[str, Any]] = (),
    rationale: str,
) -> list[str]:
    """Accept, revise, reject, or split one evidence candidate without rewriting it.

    Each reviewed-record spec requires ``id``, ``source_representation_id`` and
    ``locator``. Optional ``payload`` fields are copied into the EvidenceRecord.
    The original EvidenceCandidate remains durable and its transition history
    records the adjudication outcome.
    """

    if disposition not in {"accept", "revise", "reject", "split"}:
        raise LedgerError(f"invalid evidence disposition: {disposition}")
    candidate = ledger.get_record(candidate_id)
    if candidate.kind != "EvidenceCandidate":
        raise LedgerError("candidate_id must identify an EvidenceCandidate")

    if disposition == "reject" and reviewed_records:
        raise LedgerError("rejected evidence cannot create reviewed EvidenceRecords")
    if disposition in {"accept", "revise"} and len(reviewed_records) != 1:
        raise LedgerError(f"{disposition} requires exactly one reviewed EvidenceRecord")
    if disposition == "split" and len(reviewed_records) < 2:
        raise LedgerError("split requires at least two reviewed EvidenceRecords")

    output_ids: list[str] = []
    with ledger.transaction():
        ledger.create_record(
            record_id=adjudication_id,
            kind="Decision",
            run_id=candidate.run_id,
            status="complete",
            payload={
                "role": "evidence_adjudication",
                "candidate_id": candidate_id,
                "disposition": disposition,
                "rationale": rationale,
            },
        )
        ledger.link_dependency(
            candidate_id,
            adjudication_id,
            "adjudicated_by",
            propagates_staleness=True,
        )

        if disposition == "reject":
            ledger.set_status(
                candidate_id,
                "rejected",
                cause="evidence adjudication",
                metadata={"adjudication_id": adjudication_id},
            )
        else:
            ledger.set_status(
                candidate_id,
                "reviewed",
                cause=f"evidence adjudication: {disposition}",
                metadata={"adjudication_id": adjudication_id},
            )
            for spec in reviewed_records:
                evidence_id = str(spec["id"])
                representation_id = str(spec["source_representation_id"])
                representation = ledger.get_record(representation_id)
                if representation.kind != "SourceRepresentation":
                    raise LedgerError(
                        "source_representation_id must identify a SourceRepresentation"
                    )
                payload = dict(spec.get("payload", {}))
                payload.update(
                    {
                        "source_representation_id": representation_id,
                        "locator": spec["locator"],
                        "review_disposition": disposition,
                        "adjudication_id": adjudication_id,
                    }
                )
                ledger.create_record(
                    record_id=evidence_id,
                    kind="EvidenceRecord",
                    run_id=candidate.run_id,
                    status="reviewed",
                    payload=payload,
                )
                ledger.link_dependency(
                    representation_id,
                    evidence_id,
                    "supports_extraction",
                    propagates_staleness=True,
                )
                ledger.link_dependency(
                    candidate_id,
                    evidence_id,
                    "reviewed_as",
                    propagates_staleness=True,
                )
                ledger.link_dependency(
                    adjudication_id,
                    evidence_id,
                    "authorized_reviewed_record",
                    propagates_staleness=True,
                )
                output_ids.append(evidence_id)

    return output_ids


def load_publication_benchmark(ledger: Ledger) -> str:
    """Import the CLM-0004 publication companion fixture."""

    return import_publication_reference(ledger)


def regenerate_publication_span(
    ledger: Ledger,
    *,
    claim_id: str = "CLM-0004",
    prior_span_id: str = "SPAN-CLM0004-01",
    generation: int = 2,
) -> tuple[str, str]:
    """Create a replacement span/artifact from accepted current claim state.

    This deliberately does *not* generate prose. AUTO-PUB-0001's first spike is
    about persistence/dependency behavior: accepted semantic state, traceability,
    stale history, and regeneration without silent scope widening.
    """

    fixture = _load_json(PUBLICATION_FIXTURE)
    claim = ledger.get_record(claim_id)
    prior_span = ledger.get_record(prior_span_id)

    if claim.kind != "ClaimRecord" or claim.status != "supported":
        raise LedgerError("publication regeneration requires a supported ClaimRecord")
    if claim.freshness != "current":
        raise LedgerError(
            "publication regeneration requires current accepted claim state; adjudicate upstream staleness first"
        )
    if prior_span.kind != "PublicationSpan":
        raise LedgerError("prior_span_id must identify a PublicationSpan")

    span_id = f"SPAN-{claim_id}-R{generation:02d}"
    artifact_id = f"PUB-{claim_id}-R{generation:02d}"
    if ledger.maybe_get_record(span_id) is not None or ledger.maybe_get_record(
        artifact_id
    ) is not None:
        raise LedgerError(f"publication generation already exists: {generation}")

    semantic_envelope = {
        "claim_id": claim_id,
        "claim_wording_snapshot": claim.payload["wording"],
        "publisher_must_preserve": claim.payload["publisher_must_preserve"],
        "prohibited_widenings": claim.payload["prohibited_widenings"],
        "traceability_requirements": fixture["traceability_requirements"],
        "semantic_source": "accepted_current_claim_state",
        "regenerates": prior_span_id,
        "generation": generation,
    }

    with ledger.transaction():
        ledger.create_record(
            record_id=span_id,
            kind="PublicationSpan",
            run_id=claim.run_id,
            status="complete",
            payload=semantic_envelope,
        )
        ledger.link_dependency(claim_id, span_id, "rendered_as")
        ledger.create_record(
            record_id=artifact_id,
            kind="PublicationArtifact",
            run_id=claim.run_id,
            status="complete",
            payload={
                "generation": generation,
                "semantic_source_span": span_id,
                "comparison_rule": fixture["comparison_rule"],
            },
        )
        ledger.link_dependency(span_id, artifact_id, "contained_in")

    return span_id, artifact_id
