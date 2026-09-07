"""Migration tests against the frozen AUTO-0001 reference fixtures."""

from pathlib import Path
import tempfile
import unittest

from awa_engine.fixtures import (
    DR0002_RUN_ID,
    PUBLICATION_RUN_ID,
    import_dr0002_reference,
    import_publication_reference,
)
from awa_engine.ledger import Ledger


class Auto0002FixtureImportTests(unittest.TestCase):
    def setUp(self):
        self.tempdir = tempfile.TemporaryDirectory()
        self.database = Path(self.tempdir.name) / "fixture.sqlite"
        self.ledger = Ledger(self.database)

    def tearDown(self):
        self.ledger.close()
        self.tempdir.cleanup()

    def test_dr0002_import_preserves_historical_state_boundaries(self):
        run_id = import_dr0002_reference(self.ledger)
        self.assertEqual(run_id, DR0002_RUN_ID)

        counts = self.ledger.counts_by_kind(run_id)
        self.assertEqual(counts["SourceCandidate"], 47)
        self.assertEqual(counts["SourceObject"], 47)
        self.assertEqual(counts["EvidenceCandidate"], 65)
        self.assertEqual(counts["EvidenceRecord"], 66)
        self.assertEqual(counts.get("ClaimRecord", 0), 0)

        run = self.ledger.get_record(run_id)
        self.assertEqual(run.status, "complete_with_recorded_gaps")
        self.assertTrue(self.ledger.is_complete(run_id))
        self.assertEqual(run.payload["historical_search_receipt_granularity"], "aggregate_only")

        search = self.ledger.get_record("SEARCH-DR0002-HISTORICAL-AGGREGATE")
        self.assertEqual(search.status, "complete_with_recorded_gaps")
        self.assertEqual(search.payload["conceptual_source_families"], 47)

    def test_dr0002_split_is_history_not_duplicate_candidate_evidence(self):
        import_dr0002_reference(self.ledger)
        children = self.ledger.direct_dependents("ECAND-EVD-0056")
        self.assertIn("EVD-0056", children)
        self.assertIn("EVD-0099", children)
        self.assertEqual(
            len(self.ledger.list_records(run_id=DR0002_RUN_ID, kind="EvidenceCandidate")),
            65,
        )
        self.assertEqual(
            len(self.ledger.list_records(run_id=DR0002_RUN_ID, kind="EvidenceRecord")),
            66,
        )

    def test_dr0002_same_model_challenge_calls_are_provenance_distinct_not_independent(self):
        import_dr0002_reference(self.ledger)
        blind = self.ledger.get_attempt("ATTEMPT-REV0012-BLIND")
        informed = self.ledger.get_attempt("ATTEMPT-REV0012-INFORMED")
        self.assertEqual(blind.attempt_type, "epistemic_repeat")
        self.assertEqual(informed.attempt_type, "epistemic_repeat")
        self.assertNotEqual(blind.operation_id, informed.operation_id)
        self.assertFalse(blind.metadata["independent_evidence"])
        self.assertFalse(informed.metadata["independent_evidence"])
        review = self.ledger.get_record("REV-0012")
        self.assertFalse(review.payload["independent_evidence_sources"])

    def test_dr0002_output_traces_back_to_reviewed_evidence_and_representation(self):
        import_dr0002_reference(self.ledger)
        evd = self.ledger.get_record("EVD-0034")
        rep_id = evd.payload["source_representation_id"]
        self.assertTrue(self.ledger.explain_path(rep_id, "EVD-0034"))
        path = self.ledger.explain_path("EVD-0034", "PUB-DEC-0011")
        self.assertTrue(path)
        self.assertEqual(path[0]["parent"], "EVD-0034")
        self.assertEqual(path[-1]["child"], "PUB-DEC-0011")

    def test_dr0002_supersession_stales_only_explicit_downstream_state(self):
        import_dr0002_reference(self.ledger)
        stale = self.ledger.supersede(
            "EVD-0034", cause="fixture injection: reviewed evidence withdrawn"
        )
        for record_id in [
            "SYN-REV-0011",
            "DEC-0011-PROPOSED",
            "REV-0012",
            "ADJ-REV-0012",
            "DEC-0011",
            "PUB-DEC-0011",
        ]:
            self.assertIn(record_id, stale)
            self.assertEqual(self.ledger.get_record(record_id).freshness, "stale")

        self.assertEqual(self.ledger.get_record("EVD-0035").freshness, "current")
        self.assertEqual(
            self.ledger.get_record("dr-0002-trace-survey").freshness, "current"
        )

    def test_publication_fixture_has_claim_evidence_span_and_artifact_chain(self):
        run_id = import_publication_reference(self.ledger)
        self.assertEqual(run_id, PUBLICATION_RUN_ID)
        claim = self.ledger.get_record("CLM-0004")
        self.assertEqual(claim.kind, "ClaimRecord")
        self.assertEqual(claim.status, "supported")
        self.assertEqual(
            set(self.ledger.direct_dependencies("CLM-0004")),
            {"EVD-0019", "EVD-0030", "EVD-0031", "EVD-0032", "EVD-0033"},
        )
        self.assertTrue(self.ledger.explain_path("CLM-0004", "PUB-CLM0004-SECTION5"))

    def test_publication_supersession_is_selective_and_explainable(self):
        import_publication_reference(self.ledger)
        self.ledger.supersede("EVD-0019", cause="fixture source correction")
        self.assertEqual(self.ledger.get_record("CLM-0004").freshness, "stale")
        self.assertEqual(self.ledger.get_record("SPAN-CLM0004-01").freshness, "stale")
        self.assertEqual(
            self.ledger.get_record("PUB-CLM0004-SECTION5").freshness, "stale"
        )
        self.assertEqual(self.ledger.get_record("EVD-0030").freshness, "current")
        path = self.ledger.explain_path("EVD-0019", "PUB-CLM0004-SECTION5")
        self.assertEqual(
            [step["relation"] for step in path],
            ["supports_claim", "rendered_as", "contained_in"],
        )


if __name__ == "__main__":
    unittest.main()
