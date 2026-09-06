import tempfile
import unittest
from pathlib import Path

from tools.research_integrity import run_check


def write_record(root: Path, rel_path: str, yaml_body: str) -> None:
    path = root / rel_path
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"# Record\n\n```yaml\n{yaml_body.strip()}\n```\n", encoding="utf-8")


def write_evidence_index(root: Path, ids: list[str]) -> None:
    path = root / "research" / "evidence" / "README.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    rows = "\n".join(f"| {rid} | topic | source | use |" for rid in ids)
    path.write_text(
        "# Evidence Ledger\n\n| ID | Topic | Source | Primary use |\n|---|---|---|---|\n" + rows + "\n",
        encoding="utf-8",
    )


def write_source(root: Path, status: str = "reviewed", extra: str = "") -> None:
    write_record(
        root,
        "research/sources/example-source.md",
        f"""
id: example-source
title: Example
status: {status}
provenance:
  canonical_url: https://example.com
  retrieved_at: 2026-09-05
{extra}
""",
    )


def write_evd(root: Path, evd_id: str, status: str, extra: str = "") -> None:
    write_record(
        root,
        f"research/evidence/{evd_id}-test.md",
        f"""
id: {evd_id}
source_id: example-source
status: {status}
title: Test evidence
source_statement: Something happened.
related_claims: []
{extra}
""",
    )


class ResearchIntegrityTests(unittest.TestCase):
    def test_broken_evidence_source_reference_is_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_record(
                root,
                "research/evidence/EVD-0001-test.md",
                """
id: EVD-0001
source_id: missing-source
status: reviewed
title: Test evidence
source_statement: Something happened.
related_claims: []
""",
            )
            write_evidence_index(root, ["EVD-0001"])

            _, issues = run_check(root)
            codes = {(i.severity, i.code) for i in issues}
            self.assertIn(("ERROR", "BROKEN_SOURCE_REFERENCE"), codes)

    def test_accepted_decision_does_not_infer_trust_from_candidate_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_source(root, "candidate")
            write_record(
                root,
                "decisions/DEC-0001-test.md",
                """
id: DEC-0001
status: accepted
title: Test decision
decision: Do the thing.
related_sources:
  - example-source
related_evidence: []
related_claims: []
supersedes: []
superseded_by: []
""",
            )
            write_evidence_index(root, [])

            _, issues = run_check(root)
            codes = {i.code for i in issues}
            self.assertNotIn("ACCEPTED_DECISION_WEAK_SOURCE_STATE", codes)
            self.assertEqual([], [i for i in issues if i.severity == "ERROR"])

    def test_accepted_decision_does_not_infer_trust_from_rejected_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_source(root, "rejected")
            write_record(
                root,
                "decisions/DEC-0001-test.md",
                """
id: DEC-0001
status: accepted
title: Test decision
decision: Historical/contextual source relation.
related_sources:
  - example-source
related_evidence: []
related_claims: []
supersedes: []
superseded_by: []
""",
            )
            write_evidence_index(root, [])
            _, issues = run_check(root)
            self.assertNotIn("ACCEPTED_DECISION_WEAK_SOURCE_STATE", {i.code for i in issues})

    def test_supported_claim_requires_reviewed_positive_support(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_source(root)
            write_evd(root, "EVD-0001", "extracted")
            write_record(
                root,
                "research/claims/CLM-0001-test.md",
                """
id: CLM-0001
claim: A claim.
status: supported
supporting_evidence:
  - EVD-0001
counterevidence: []
field_evidence: []
""",
            )
            write_evidence_index(root, ["EVD-0001"])
            _, issues = run_check(root)
            codes = {(i.severity, i.code) for i in issues}
            self.assertIn(("ERROR", "SUPPORTED_CLAIM_WITHOUT_REVIEWED_EVIDENCE"), codes)
            self.assertIn(("WARNING", "SUPPORTED_CLAIM_NONQUALIFYING_SUPPORT"), codes)

    def test_supported_claim_may_retain_nonqualifying_support_when_reviewed_support_exists(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_source(root)
            write_evd(root, "EVD-0001", "reviewed")
            write_evd(root, "EVD-0002", "superseded")
            write_record(
                root,
                "research/claims/CLM-0001-test.md",
                """
id: CLM-0001
claim: A claim.
status: supported
supporting_evidence:
  - EVD-0001
  - EVD-0002
counterevidence: []
field_evidence: []
""",
            )
            write_evidence_index(root, ["EVD-0001", "EVD-0002"])
            _, issues = run_check(root)
            self.assertNotIn("SUPPORTED_CLAIM_WITHOUT_REVIEWED_EVIDENCE", {i.code for i in issues})
            warnings = [i for i in issues if i.code == "SUPPORTED_CLAIM_NONQUALIFYING_SUPPORT"]
            self.assertEqual(1, len(warnings))
            self.assertIn("EVD-0002", warnings[0].message)

    def test_counterevidence_does_not_need_reviewed_state(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_source(root)
            write_evd(root, "EVD-0001", "reviewed")
            write_evd(root, "EVD-0002", "disputed")
            write_record(
                root,
                "research/claims/CLM-0001-test.md",
                """
id: CLM-0001
claim: A claim.
status: supported
supporting_evidence:
  - EVD-0001
counterevidence:
  - EVD-0002
field_evidence: []
""",
            )
            write_evidence_index(root, ["EVD-0001", "EVD-0002"])
            _, issues = run_check(root)
            self.assertNotIn("SUPPORTED_CLAIM_NONQUALIFYING_SUPPORT", {i.code for i in issues})
            self.assertNotIn("SUPPORTED_CLAIM_WITHOUT_REVIEWED_EVIDENCE", {i.code for i in issues})

    def test_generic_decision_related_claims_are_not_state_gated(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_record(
                root,
                "research/claims/CLM-0001-test.md",
                """
id: CLM-0001
claim: Context only.
status: contested
supporting_evidence: []
counterevidence: []
field_evidence: []
""",
            )
            write_record(
                root,
                "decisions/DEC-0001-test.md",
                """
id: DEC-0001
status: accepted
title: Test decision
decision: Do the thing.
related_sources: []
related_evidence: []
related_claims:
  - CLM-0001
supersedes: []
superseded_by: []
""",
            )
            write_evidence_index(root, [])
            _, issues = run_check(root)
            self.assertEqual([], [i for i in issues if i.severity == "ERROR"])

    def test_repository_file_fingerprint_same_object_mismatch_is_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_source(
                root,
                extra="""reviewed_object:
  repository_file_fingerprints:
    - file: README.md
      commit: 0123456789012345678901234567890123456789
      sha256: aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa""",
            )
            write_evd(
                root,
                "EVD-0001",
                "reviewed",
                extra="""locator:
  repository_file: README.md
  commit: 0123456789012345678901234567890123456789
  artifact_sha256: bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb""",
            )
            write_evidence_index(root, ["EVD-0001"])
            _, issues = run_check(root)
            self.assertIn(("ERROR", "EVIDENCE_SOURCE_FINGERPRINT_MISMATCH"), {(i.severity, i.code) for i in issues})

    def test_repository_file_fingerprint_match_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            sha = "a" * 64
            write_source(
                root,
                extra=f"""reviewed_object:
  repository_file_fingerprints:
    - file: README.md
      commit: 0123456789012345678901234567890123456789
      sha256: {sha}""",
            )
            write_evd(
                root,
                "EVD-0001",
                "reviewed",
                extra=f"""locator:
  repository_file: README.md
  commit: 0123456789012345678901234567890123456789
  artifact_sha256: {sha}""",
            )
            write_evidence_index(root, ["EVD-0001"])
            _, issues = run_check(root)
            self.assertNotIn("EVIDENCE_SOURCE_FINGERPRINT_MISMATCH", {i.code for i in issues})
            self.assertNotIn("FINGERPRINT_LINK_UNVERIFIABLE", {i.code for i in issues})

    def test_repository_file_fingerprint_without_same_object_receipt_is_info(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_source(root)
            write_evd(
                root,
                "EVD-0001",
                "reviewed",
                extra="""locator:
  repository_file: README.md
  commit: 0123456789012345678901234567890123456789
  artifact_sha256: aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa""",
            )
            write_evidence_index(root, ["EVD-0001"])
            _, issues = run_check(root)
            self.assertIn(("INFO", "FINGERPRINT_LINK_UNVERIFIABLE"), {(i.severity, i.code) for i in issues})

    def test_evidence_index_must_match_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_source(root)
            write_evd(root, "EVD-0001", "extracted")
            write_evidence_index(root, [])
            _, issues = run_check(root)
            self.assertIn(("ERROR", "INDEX_OUT_OF_SYNC"), {(i.severity, i.code) for i in issues})

    def test_claim_reference_prevents_orphan_without_manual_backlink(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_source(root)
            write_evd(root, "EVD-0001", "reviewed")
            write_record(
                root,
                "research/claims/CLM-0001-test.md",
                """
id: CLM-0001
claim: The evidence supports a claim.
status: proposed
supporting_evidence:
  - EVD-0001
counterevidence: []
field_evidence: []
""",
            )
            write_evidence_index(root, ["EVD-0001"])
            _, issues = run_check(root)
            orphan_paths = {Path(i.path) for i in issues if i.code == "ORPHAN_EVIDENCE"}
            self.assertNotIn(Path("research/evidence/EVD-0001-test.md"), orphan_paths)

    def test_unreferenced_evidence_remains_orphan_even_with_empty_legacy_backlink(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_source(root)
            write_evd(root, "EVD-0001", "reviewed")
            write_evidence_index(root, ["EVD-0001"])
            _, issues = run_check(root)
            orphan_paths = {Path(i.path) for i in issues if i.code == "ORPHAN_EVIDENCE"}
            self.assertIn(Path("research/evidence/EVD-0001-test.md"), orphan_paths)

    def test_field_evidence_is_validated_and_counts_as_backreference(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_source(root)
            write_evd(root, "EVD-0001", "reviewed")
            write_record(
                root,
                "research/claims/CLM-0001-test.md",
                """
id: CLM-0001
claim: Field observations inform the claim.
status: proposed
supporting_evidence: []
counterevidence: []
field_evidence:
  - EVD-0001
""",
            )
            write_evidence_index(root, ["EVD-0001"])
            _, issues = run_check(root)
            orphan_paths = {Path(i.path) for i in issues if i.code == "ORPHAN_EVIDENCE"}
            self.assertNotIn(Path("research/evidence/EVD-0001-test.md"), orphan_paths)
            self.assertEqual([], [i for i in issues if i.code == "BROKEN_EVIDENCE_REFERENCE"])

    def test_valid_minimal_ledger_has_no_errors(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_source(root)
            write_evd(root, "EVD-0001", "reviewed")
            write_evidence_index(root, ["EVD-0001"])
            _, issues = run_check(root)
            self.assertEqual([], [i for i in issues if i.severity == "ERROR"])


if __name__ == "__main__":
    unittest.main()
