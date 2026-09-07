"""Acceptance-pressure tests for the frozen AUTO-0001 semantic benchmark."""

from pathlib import Path
import tempfile
import unittest

from awa_engine.benchmark import (
    load_dr0002_benchmark,
    load_publication_benchmark,
    regenerate_publication_span,
)
from awa_engine.ledger import Ledger, LedgerError


class Auto0002BenchmarkSemanticTests(unittest.TestCase):
    def setUp(self):
        self.tempdir = tempfile.TemporaryDirectory()
        self.database = Path(self.tempdir.name) / "benchmark.sqlite"
        self.ledger = Ledger(self.database)

    def tearDown(self):
        self.ledger.close()
        self.tempdir.cleanup()

    def test_synthesis_preserves_counterpressure_and_limitations(self):
        load_dr0002_benchmark(self.ledger)
        synthesis = self.ledger.get_record("SYN-REV-0011")
        counterpressure = synthesis.payload["counterpressure"]
        self.assertGreaterEqual(len(counterpressure), 6)
        self.assertTrue(any("not exhaustive" in item for item in counterpressure))
        self.assertTrue(any("person-hours" in item for item in counterpressure))
        self.assertTrue(any("not an independent blind audit" in item for item in counterpressure))
        self.assertEqual(
            synthesis.payload["limitations_preserved_from"]["git_blob_sha1"],
            "45f32070df21157a0825360bfba35af850088067",
        )

    def test_challenge_packet_is_frozen_and_raw_outputs_remain_separate(self):
        load_dr0002_benchmark(self.ledger)
        packet = self.ledger.get_record("REV-0012-PACKET")
        blind = self.ledger.get_record("REV-0012-RAW-BLIND")
        informed = self.ledger.get_record("REV-0012-RAW-INFORMED")
        adjudication = self.ledger.get_record("ADJ-REV-0012")

        self.assertEqual(packet.status, "frozen")
        self.assertTrue(packet.payload["frozen_before_execution"])
        self.assertEqual(len(packet.payload["artifacts"]), 4)
        self.assertEqual(blind.payload["condition"], "blind")
        self.assertEqual(informed.payload["condition"], "informed")
        self.assertFalse(blind.payload["raw_content_reconstructed"])
        self.assertFalse(informed.payload["raw_content_reconstructed"])
        self.assertNotEqual(blind.id, adjudication.id)
        self.assertNotEqual(informed.id, adjudication.id)

        # The frozen packet is upstream of each preserved raw result, and raw
        # results are upstream of the aggregate review/adjudication path.
        self.assertTrue(self.ledger.explain_path(packet.id, blind.id))
        self.assertTrue(self.ledger.explain_path(packet.id, informed.id))
        self.assertTrue(self.ledger.explain_path(blind.id, adjudication.id))
        self.assertTrue(self.ledger.explain_path(informed.id, adjudication.id))

    def test_raw_review_records_point_to_exact_frozen_artifacts(self):
        load_dr0002_benchmark(self.ledger)
        blind = self.ledger.get_record("REV-0012-RAW-BLIND")
        informed = self.ledger.get_record("REV-0012-RAW-INFORMED")
        self.assertEqual(
            blind.payload["artifact"]["git_blob_sha1"],
            "e0069176a6a0b8f9ad1ae4256089db486bf138e3",
        )
        self.assertEqual(
            informed.payload["artifact"]["git_blob_sha1"],
            "335405c0342e75b1d85fb0a7e5742b05e7b67386",
        )
        self.assertFalse(blind.payload["provenance_distinct_not_independent"] is False)
        self.assertTrue(blind.payload["provenance_distinct_not_independent"])
        self.assertTrue(informed.payload["provenance_distinct_not_independent"])

    def test_stale_claim_cannot_be_published_until_adjudicated(self):
        load_publication_benchmark(self.ledger)
        self.ledger.supersede("EVD-0019", cause="fixture source correction")
        with self.assertRaises(LedgerError):
            regenerate_publication_span(self.ledger)

    def test_regeneration_uses_current_accepted_claim_and_preserves_stale_history(self):
        load_publication_benchmark(self.ledger)

        # Simulate a material upstream correction. Existing publication state
        # becomes stale through explicit dependencies.
        self.ledger.supersede("EVD-0019", cause="fixture source correction")
        self.assertEqual(self.ledger.get_record("CLM-0004").freshness, "stale")
        self.assertEqual(self.ledger.get_record("SPAN-CLM0004-01").freshness, "stale")
        self.assertEqual(
            self.ledger.get_record("PUB-CLM0004-SECTION5").freshness, "stale"
        )

        # A separate adjudication step is represented here by restoring the
        # accepted claim to current state without changing its wording. The
        # publisher is not allowed to make that epistemic decision itself.
        self.ledger.set_freshness("CLM-0004", "current")
        span_id, artifact_id = regenerate_publication_span(self.ledger, generation=2)

        old_span = self.ledger.get_record("SPAN-CLM0004-01")
        old_artifact = self.ledger.get_record("PUB-CLM0004-SECTION5")
        new_span = self.ledger.get_record(span_id)
        new_artifact = self.ledger.get_record(artifact_id)
        claim = self.ledger.get_record("CLM-0004")

        self.assertEqual(old_span.freshness, "stale")
        self.assertEqual(old_artifact.freshness, "stale")
        self.assertEqual(new_span.freshness, "current")
        self.assertEqual(new_artifact.freshness, "current")
        self.assertEqual(new_span.payload["claim_wording_snapshot"], claim.payload["wording"])
        self.assertEqual(
            new_span.payload["publisher_must_preserve"],
            claim.payload["publisher_must_preserve"],
        )
        self.assertEqual(
            new_span.payload["prohibited_widenings"],
            claim.payload["prohibited_widenings"],
        )
        self.assertEqual(
            new_span.payload["semantic_source"], "accepted_current_claim_state"
        )
        self.assertTrue(self.ledger.explain_path("CLM-0004", artifact_id))

        ancestors = self.ledger.ancestors(artifact_id)
        self.assertIn("CLM-0004", ancestors)
        self.assertIn("EVD-0030", ancestors)
        self.assertIn(
            self.ledger.get_record("EVD-0030").payload["source_representation_id"],
            ancestors,
        )

    def test_regeneration_does_not_touch_unrelated_publication_state(self):
        load_publication_benchmark(self.ledger)
        self.ledger.create_record(
            record_id="CLM-UNRELATED",
            kind="ClaimRecord",
            run_id="RUN-AUTO-PUB-CLM0004",
            status="supported",
        )
        self.ledger.create_record(
            record_id="SPAN-UNRELATED",
            kind="PublicationSpan",
            run_id="RUN-AUTO-PUB-CLM0004",
            status="complete",
        )
        self.ledger.create_record(
            record_id="PUB-UNRELATED",
            kind="PublicationArtifact",
            run_id="RUN-AUTO-PUB-CLM0004",
            status="complete",
        )
        self.ledger.link_dependency("CLM-UNRELATED", "SPAN-UNRELATED", "rendered_as")
        self.ledger.link_dependency("SPAN-UNRELATED", "PUB-UNRELATED", "contained_in")

        self.ledger.supersede("EVD-0019", cause="fixture source correction")
        self.ledger.set_freshness("CLM-0004", "current")
        regenerate_publication_span(self.ledger, generation=2)

        self.assertEqual(self.ledger.get_record("CLM-UNRELATED").freshness, "current")
        self.assertEqual(self.ledger.get_record("SPAN-UNRELATED").freshness, "current")
        self.assertEqual(self.ledger.get_record("PUB-UNRELATED").freshness, "current")


if __name__ == "__main__":
    unittest.main()
