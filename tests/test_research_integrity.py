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

    def test_accepted_decision_cannot_depend_on_candidate_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_record(
                root,
                "research/sources/example-source.md",
                """
id: example-source
title: Example
status: candidate
provenance:
  canonical_url: https://example.com
  retrieved_at: 2026-09-05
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
            codes = {(i.severity, i.code) for i in issues}
            self.assertIn(("ERROR", "ACCEPTED_DECISION_WEAK_SOURCE_STATE"), codes)

    def test_evidence_index_must_match_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_record(
                root,
                "research/sources/example-source.md",
                """
id: example-source
title: Example
status: reviewed
provenance:
  canonical_url: https://example.com
  retrieved_at: 2026-09-05
""",
            )
            write_record(
                root,
                "research/evidence/EVD-0001-test.md",
                """
id: EVD-0001
source_id: example-source
status: extracted
title: Test evidence
source_statement: Something happened.
related_claims: []
""",
            )
            write_evidence_index(root, [])

            _, issues = run_check(root)
            codes = {(i.severity, i.code) for i in issues}
            self.assertIn(("ERROR", "INDEX_OUT_OF_SYNC"), codes)

    def test_valid_minimal_ledger_has_no_errors(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_record(
                root,
                "research/sources/example-source.md",
                """
id: example-source
title: Example
status: reviewed
provenance:
  canonical_url: https://example.com
  retrieved_at: 2026-09-05
""",
            )
            write_record(
                root,
                "research/evidence/EVD-0001-test.md",
                """
id: EVD-0001
source_id: example-source
status: reviewed
title: Test evidence
source_statement: Something happened.
related_claims: []
""",
            )
            write_evidence_index(root, ["EVD-0001"])

            _, issues = run_check(root)
            errors = [i for i in issues if i.severity == "ERROR"]
            self.assertEqual([], errors)


if __name__ == "__main__":
    unittest.main()
