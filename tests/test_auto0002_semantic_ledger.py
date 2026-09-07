"""Executable invariants for the AUTO-0002 semantic-ledger baseline."""

from pathlib import Path
import tempfile
import unittest

from awa_engine.ledger import Ledger, LedgerError


class SemanticLedgerTests(unittest.TestCase):
    def setUp(self):
        self.tempdir = tempfile.TemporaryDirectory()
        self.database = Path(self.tempdir.name) / "ledger.sqlite"
        self.ledger = Ledger(self.database)

    def tearDown(self):
        self.ledger.close()
        self.tempdir.cleanup()

    def create_run(self, status="running"):
        return self.ledger.create_record(
            record_id="RUN-1",
            kind="ResearchRun",
            run_id="RUN-1",
            status=status,
            payload={"question": "test"},
        )

    def test_exhaustion_is_not_completion(self):
        self.create_run()
        self.ledger.set_status(
            "RUN-1", "budget_exhausted", terminal_cause="budget_exhausted"
        )
        self.assertFalse(self.ledger.is_complete("RUN-1"))
        with self.assertRaises(LedgerError):
            self.ledger.set_status(
                "RUN-1", "complete", terminal_cause="budget_exhausted"
            )

    def test_failure_then_operational_retry_preserves_both_attempts(self):
        self.create_run()
        first = self.ledger.record_attempt(
            attempt_id="ATT-1",
            run_id="RUN-1",
            operation_id="fetch-source",
            attempt_type="initial",
            status="failed",
            outcome="network_error",
            error="timeout",
            input_value={"url": "https://example.test/paper"},
        )
        second = self.ledger.record_attempt(
            attempt_id="ATT-2",
            run_id="RUN-1",
            operation_id="fetch-source",
            attempt_type="operational_retry",
            status="success",
            outcome="fetched",
            input_value={"url": "https://example.test/paper"},
            output_value={"sha256": "abc"},
        )
        attempts = self.ledger.attempts_for("RUN-1", "fetch-source")
        self.assertEqual([a.id for a in attempts], ["ATT-1", "ATT-2"])
        self.assertEqual([a.attempt_no for a in attempts], [1, 2])
        self.assertEqual(first.error, "timeout")
        self.assertEqual(second.attempt_type, "operational_retry")

    def test_failed_attempt_cannot_smuggle_success_output(self):
        self.create_run()
        with self.assertRaises(LedgerError):
            self.ledger.record_attempt(
                attempt_id="ATT-BAD",
                run_id="RUN-1",
                operation_id="review",
                attempt_type="initial",
                status="failed",
                error="invalid response",
                output_value={"verdict": "support"},
            )

    def test_epistemic_repeat_is_not_operational_retry(self):
        self.create_run()
        self.ledger.record_attempt(
            attempt_id="REV-A",
            run_id="RUN-1",
            operation_id="blind-review-a",
            attempt_type="epistemic_repeat",
            status="success",
            outcome="revise",
            metadata={"independent_evidence": False},
        )
        self.ledger.record_attempt(
            attempt_id="REV-B",
            run_id="RUN-1",
            operation_id="blind-review-b",
            attempt_type="epistemic_repeat",
            status="success",
            outcome="revise",
            metadata={"independent_evidence": False},
        )
        self.assertEqual(self.ledger.get_attempt("REV-A").attempt_type, "epistemic_repeat")
        self.assertEqual(self.ledger.get_attempt("REV-B").metadata["independent_evidence"], False)

    def test_policy_denial_can_recover_without_becoming_human_adjudication(self):
        self.create_run()
        self.ledger.record_attempt(
            attempt_id="POLICY-1",
            run_id="RUN-1",
            operation_id="external-write",
            attempt_type="initial",
            status="denied",
            outcome="policy_denied",
            error="external destination not authorized",
        )
        self.ledger.record_attempt(
            attempt_id="POLICY-2",
            run_id="RUN-1",
            operation_id="external-write",
            attempt_type="operational_retry",
            status="success",
            outcome="safe_local_write",
            output_value={"path": "workspace/report.md"},
        )
        attempts = self.ledger.attempts_for("RUN-1", "external-write")
        self.assertEqual(attempts[0].status, "denied")
        self.assertEqual(attempts[1].status, "success")
        self.assertNotEqual(attempts[0].attempt_type, "epistemic_repeat")

    def test_selective_staleness_follows_only_explicit_edges(self):
        self.create_run()
        for record_id, kind in [
            ("REP-A", "SourceRepresentation"),
            ("EVD-A", "EvidenceRecord"),
            ("CLM-A", "ClaimRecord"),
            ("SPAN-A", "PublicationSpan"),
            ("PUB-A", "PublicationArtifact"),
            ("EVD-UNRELATED", "EvidenceRecord"),
        ]:
            self.ledger.create_record(
                record_id=record_id,
                kind=kind,
                run_id="RUN-1",
                status="complete",
            )
        self.ledger.link_dependency("REP-A", "EVD-A", "supports_extraction")
        self.ledger.link_dependency("EVD-A", "CLM-A", "supports_claim")
        self.ledger.link_dependency("CLM-A", "SPAN-A", "rendered_as")
        self.ledger.link_dependency("SPAN-A", "PUB-A", "contained_in")

        stale = self.ledger.supersede("EVD-A")
        self.assertEqual(stale, ["CLM-A", "PUB-A", "SPAN-A"])
        self.assertEqual(self.ledger.get_record("CLM-A").freshness, "stale")
        self.assertEqual(self.ledger.get_record("PUB-A").freshness, "stale")
        self.assertEqual(self.ledger.get_record("REP-A").freshness, "current")
        self.assertEqual(self.ledger.get_record("EVD-UNRELATED").freshness, "current")

        path = self.ledger.explain_path("EVD-A", "PUB-A")
        self.assertEqual(
            [(step["parent"], step["child"]) for step in path],
            [("EVD-A", "CLM-A"), ("CLM-A", "SPAN-A"), ("SPAN-A", "PUB-A")],
        )

    def test_human_hold_requires_decision_oriented_context(self):
        self.create_run()
        self.ledger.create_record(
            record_id="HOLD-1",
            kind="Decision",
            run_id="RUN-1",
            status="held_for_adjudication",
            payload={"reason": "material claim remains disputed"},
        )
        with self.assertRaises(LedgerError):
            self.ledger.render_hold_markdown("HOLD-1")

        self.ledger.update_payload(
            "HOLD-1",
            {
                "question_or_objective": "Does X support Y?",
                "decision_target": "CLM-X wording",
                "support": ["EVD-1"],
                "counterevidence": ["EVD-2"],
                "source_locators": ["SRC-1 p.4"],
                "uncertainty": "population transfer",
                "prechecks": ["locator resolved", "primary source inspected"],
                "downstream_impact": ["report section 3"],
            },
        )
        rendered = self.ledger.render_hold_markdown("HOLD-1")
        self.assertIn("Why you are being interrupted", rendered)
        self.assertIn("Automated pre-checks already run", rendered)
        self.assertIn("report section 3", rendered)

        resolved = self.ledger.resolve_hold(
            "HOLD-1", decision="revise", rationale="narrow population"
        )
        self.assertEqual(resolved.status, "complete")
        self.assertEqual(resolved.payload["adjudication"]["decision"], "revise")
        transitions = self.ledger.transitions_for("HOLD-1")
        self.assertEqual(transitions[-1]["cause"], "human adjudication resolved")


if __name__ == "__main__":
    unittest.main()
