"""Evidence-review and source-representation semantics for AUTO-0002."""

from pathlib import Path
import tempfile
import unittest

from awa_engine.benchmark import adjudicate_evidence_candidate
from awa_engine.ledger import Ledger, LedgerError


class Auto0002EvidenceAdjudicationTests(unittest.TestCase):
    def setUp(self):
        self.tempdir = tempfile.TemporaryDirectory()
        self.database = Path(self.tempdir.name) / "review.sqlite"
        self.ledger = Ledger(self.database)
        self.ledger.create_record(
            record_id="RUN-1",
            kind="ResearchRun",
            run_id="RUN-1",
            status="running",
        )
        self.ledger.create_record(
            record_id="SRC-1",
            kind="SourceObject",
            run_id="RUN-1",
            status="resolved",
        )
        for rep_id, sha in [("REP-1A", "aaa"), ("REP-1B", "bbb")]:
            self.ledger.create_record(
                record_id=rep_id,
                kind="SourceRepresentation",
                run_id="RUN-1",
                status="inspected",
                payload={"sha256": sha},
            )
            self.ledger.link_dependency("SRC-1", rep_id, "has_representation")

    def tearDown(self):
        self.ledger.close()
        self.tempdir.cleanup()

    def make_candidate(self, candidate_id: str) -> None:
        self.ledger.create_record(
            record_id=candidate_id,
            kind="EvidenceCandidate",
            run_id="RUN-1",
            status="candidate",
            payload={"source_id": "SRC-1"},
        )

    def test_multiple_representations_do_not_double_count_source_identity(self):
        self.assertEqual(
            len(self.ledger.list_records(run_id="RUN-1", kind="SourceObject")), 1
        )
        self.assertEqual(
            len(self.ledger.list_records(run_id="RUN-1", kind="SourceRepresentation")),
            2,
        )
        self.assertEqual(
            set(self.ledger.direct_dependents("SRC-1")), {"REP-1A", "REP-1B"}
        )

    def test_accept_preserves_candidate_and_creates_one_reviewed_record(self):
        self.make_candidate("ECAND-A")
        outputs = adjudicate_evidence_candidate(
            self.ledger,
            candidate_id="ECAND-A",
            adjudication_id="ADJ-A",
            disposition="accept",
            rationale="source-bounded statement survives review",
            reviewed_records=[
                {
                    "id": "EVD-A",
                    "source_representation_id": "REP-1A",
                    "locator": {"page": 4},
                }
            ],
        )
        self.assertEqual(outputs, ["EVD-A"])
        self.assertEqual(self.ledger.get_record("ECAND-A").status, "reviewed")
        self.assertEqual(self.ledger.get_record("EVD-A").status, "reviewed")
        self.assertTrue(self.ledger.explain_path("REP-1A", "EVD-A"))
        self.assertEqual(
            [t["to_status"] for t in self.ledger.transitions_for("ECAND-A")],
            ["candidate", "reviewed"],
        )

    def test_revise_preserves_original_candidate_and_review_disposition(self):
        self.make_candidate("ECAND-R")
        adjudicate_evidence_candidate(
            self.ledger,
            candidate_id="ECAND-R",
            adjudication_id="ADJ-R",
            disposition="revise",
            rationale="narrow the population and outcome",
            reviewed_records=[
                {
                    "id": "EVD-R",
                    "source_representation_id": "REP-1A",
                    "locator": {"page": 7},
                    "payload": {"revision_note": "population narrowed"},
                }
            ],
        )
        self.assertEqual(
            self.ledger.get_record("EVD-R").payload["review_disposition"], "revise"
        )
        self.assertEqual(
            self.ledger.get_record("EVD-R").payload["revision_note"],
            "population narrowed",
        )
        self.assertIsNotNone(self.ledger.get_record("ECAND-R"))

    def test_reject_preserves_candidate_without_creating_evidence(self):
        self.make_candidate("ECAND-X")
        outputs = adjudicate_evidence_candidate(
            self.ledger,
            candidate_id="ECAND-X",
            adjudication_id="ADJ-X",
            disposition="reject",
            rationale="candidate overstates what the source establishes",
        )
        self.assertEqual(outputs, [])
        self.assertEqual(self.ledger.get_record("ECAND-X").status, "rejected")
        self.assertEqual(
            len(self.ledger.list_records(run_id="RUN-1", kind="EvidenceRecord")), 0
        )

    def test_split_creates_two_records_from_one_candidate_without_rewriting_it(self):
        self.make_candidate("ECAND-S")
        outputs = adjudicate_evidence_candidate(
            self.ledger,
            candidate_id="ECAND-S",
            adjudication_id="ADJ-S",
            disposition="split",
            rationale="candidate conflated two atomic findings",
            reviewed_records=[
                {
                    "id": "EVD-S1",
                    "source_representation_id": "REP-1A",
                    "locator": {"page": 8, "finding": 1},
                },
                {
                    "id": "EVD-S2",
                    "source_representation_id": "REP-1A",
                    "locator": {"page": 8, "finding": 2},
                },
            ],
        )
        self.assertEqual(outputs, ["EVD-S1", "EVD-S2"])
        self.assertEqual(
            set(self.ledger.direct_dependents("ECAND-S")),
            {"ADJ-S", "EVD-S1", "EVD-S2"},
        )
        self.assertEqual(self.ledger.get_record("ECAND-S").status, "reviewed")

    def test_invalid_disposition_shape_rolls_back_entire_adjudication(self):
        self.make_candidate("ECAND-BAD")
        with self.assertRaises(LedgerError):
            adjudicate_evidence_candidate(
                self.ledger,
                candidate_id="ECAND-BAD",
                adjudication_id="ADJ-BAD",
                disposition="split",
                rationale="invalid one-output split",
                reviewed_records=[
                    {
                        "id": "EVD-BAD",
                        "source_representation_id": "REP-1A",
                        "locator": {"page": 1},
                    }
                ],
            )
        self.assertEqual(self.ledger.get_record("ECAND-BAD").status, "candidate")
        self.assertIsNone(self.ledger.maybe_get_record("ADJ-BAD"))
        self.assertIsNone(self.ledger.maybe_get_record("EVD-BAD"))


if __name__ == "__main__":
    unittest.main()
