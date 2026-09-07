"""Regression tests from the fresh-agent AUTO-0002 benchmark audit."""

from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from awa_engine.ledger import Ledger, LedgerError


class Auto0002SemanticRegressionTests(unittest.TestCase):
    def setUp(self):
        self.tempdir = tempfile.TemporaryDirectory()
        self.database = Path(self.tempdir.name) / "ledger.sqlite"
        self.ledger = Ledger(self.database)
        self.ledger.create_record(
            record_id="RUN-1",
            kind="ResearchRun",
            run_id="RUN-1",
            status="running",
            payload={"question": "test"},
        )

    def tearDown(self):
        self.ledger.close()
        self.tempdir.cleanup()

    def test_exhaustion_cannot_be_laundered_into_completion(self):
        self.ledger.set_status(
            "RUN-1", "budget_exhausted", terminal_cause="budget_exhausted"
        )

        # The old implementation only rejected completion when the caller
        # repeated budget_exhausted as the *new* terminal cause. Omitting the
        # cause erased it and incorrectly allowed completion.
        with self.assertRaises(LedgerError):
            self.ledger.set_status("RUN-1", "complete")

        exhausted = self.ledger.get_record("RUN-1")
        self.assertEqual(exhausted.status, "budget_exhausted")
        self.assertEqual(exhausted.terminal_cause, "budget_exhausted")

    def test_explicit_resume_can_later_complete_without_erasing_history(self):
        self.ledger.set_status(
            "RUN-1", "iteration_exhausted", terminal_cause="iteration_exhausted"
        )
        self.ledger.set_status(
            "RUN-1",
            "running",
            cause="authorized resume after iteration budget changed",
            metadata={"resume_authorized": True},
        )
        completed = self.ledger.set_status(
            "RUN-1", "complete", cause="research completion criteria satisfied"
        )
        self.assertTrue(self.ledger.is_complete("RUN-1"))
        self.assertEqual(completed.status, "complete")

        transitions = self.ledger.transitions_for("RUN-1")
        self.assertEqual(
            [transition["to_status"] for transition in transitions],
            ["running", "iteration_exhausted", "running", "complete"],
        )
        self.assertEqual(
            transitions[-2]["cause"],
            "authorized resume after iteration budget changed",
        )

    def test_transaction_context_rolls_back_mutators(self):
        with self.assertRaises(RuntimeError):
            with self.ledger.transaction():
                self.ledger.set_status("RUN-1", "complete", cause="premature")
                raise RuntimeError("inject failure after mutation")

        record = self.ledger.get_record("RUN-1")
        self.assertEqual(record.status, "running")
        self.assertFalse(self.ledger.is_complete("RUN-1"))
        transitions = self.ledger.transitions_for("RUN-1")
        self.assertEqual([t["to_status"] for t in transitions], ["running"])

    def test_supersede_is_atomic_if_staleness_propagation_fails(self):
        self.ledger.create_record(
            record_id="EVD-1",
            kind="EvidenceRecord",
            run_id="RUN-1",
            status="reviewed",
            payload={"note": "original"},
        )
        self.ledger.create_record(
            record_id="EVD-2",
            kind="EvidenceRecord",
            run_id="RUN-1",
            status="reviewed",
        )

        with patch.object(
            self.ledger,
            "mark_dependents_stale",
            side_effect=RuntimeError("injected propagation failure"),
        ):
            with self.assertRaises(RuntimeError):
                self.ledger.supersede("EVD-1", replacement_id="EVD-2")

        original = self.ledger.get_record("EVD-1")
        self.assertEqual(original.status, "reviewed")
        self.assertEqual(original.payload, {"note": "original"})
        self.assertEqual(
            [t["to_status"] for t in self.ledger.transitions_for("EVD-1")],
            ["reviewed"],
        )

    def test_resolve_hold_is_atomic_if_status_transition_fails(self):
        self.ledger.create_record(
            record_id="HOLD-1",
            kind="Decision",
            run_id="RUN-1",
            status="held_for_adjudication",
            payload={
                "reason": "material ambiguity",
                "question_or_objective": "Does X support Y?",
                "decision_target": "CLM-X",
                "support": ["EVD-A"],
                "counterevidence": ["EVD-B"],
                "source_locators": ["SRC-A p. 4"],
                "uncertainty": "population transfer",
                "prechecks": ["primary representation inspected"],
                "downstream_impact": {
                    "accept": "publish current wording",
                    "revise": "stale and regenerate one span",
                    "reject": "remove the claim from publication",
                    "defer": "hold publication span",
                },
            },
        )

        original_set_status = self.ledger.set_status

        def injected_failure(*args, **kwargs):  # type: ignore[no-untyped-def]
            if args and args[0] == "HOLD-1":
                raise RuntimeError("injected transition failure")
            return original_set_status(*args, **kwargs)

        with patch.object(self.ledger, "set_status", side_effect=injected_failure):
            with self.assertRaises(RuntimeError):
                self.ledger.resolve_hold(
                    "HOLD-1", decision="revise", rationale="narrow population"
                )

        hold = self.ledger.get_record("HOLD-1")
        self.assertEqual(hold.status, "held_for_adjudication")
        self.assertNotIn("adjudication", hold.payload)

    def test_human_hold_renders_choice_specific_downstream_impact(self):
        self.ledger.create_record(
            record_id="HOLD-2",
            kind="Decision",
            run_id="RUN-1",
            status="held_for_adjudication",
            payload={
                "reason": "material ambiguity",
                "question_or_objective": "Does X support Y?",
                "decision_target": "CLM-X",
                "support": ["EVD-A"],
                "counterevidence": ["EVD-B"],
                "source_locators": ["SRC-A p. 4"],
                "uncertainty": "population transfer",
                "prechecks": ["primary representation inspected"],
                "downstream_impact": {
                    "accept": "publish current wording",
                    "revise": "stale and regenerate one span",
                    "reject": "remove the claim from publication",
                    "defer": "hold publication span",
                },
            },
        )
        rendered = self.ledger.render_hold_markdown("HOLD-2")
        self.assertIn("**accept:** publish current wording", rendered)
        self.assertIn("**revise:** stale and regenerate one span", rendered)
        self.assertIn("**reject:** remove the claim from publication", rendered)
        self.assertIn("**defer:** hold publication span", rendered)

    def test_output_can_enumerate_all_upstream_ancestors(self):
        for record_id, kind in [
            ("REP-A", "SourceRepresentation"),
            ("EVD-A", "EvidenceRecord"),
            ("CLM-A", "ClaimRecord"),
            ("SPAN-A", "PublicationSpan"),
            ("PUB-A", "PublicationArtifact"),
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

        self.assertEqual(
            self.ledger.ancestors("PUB-A"),
            ["CLM-A", "EVD-A", "REP-A", "SPAN-A"],
        )


if __name__ == "__main__":
    unittest.main()
