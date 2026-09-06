import tempfile
import unittest
from pathlib import Path

from tools.claim_index_check import check_claim_index


def write_claim(root: Path, claim_id: str, status: str = "supported", legacy_confidence: str | None = None) -> None:
    path = root / "research" / "claims" / f"{claim_id}-test.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    confidence_line = f"confidence: {legacy_confidence}\n" if legacy_confidence is not None else ""
    path.write_text(
        f"""# Claim\n\n```yaml\nid: {claim_id}\nclaim: Test claim\nstatus: {status}\n{confidence_line}```\n""",
        encoding="utf-8",
    )


def write_index(root: Path, rows: list[tuple[str, str]]) -> None:
    path = root / "research" / "claims" / "README.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    body = "\n".join(f"| {claim_id} | Summary | {status} |" for claim_id, status in rows)
    path.write_text(
        "# Claim Ledger\n\n| ID | Claim | Status |\n|---|---|---|\n" + body + "\n",
        encoding="utf-8",
    )


class ClaimIndexCheckTests(unittest.TestCase):
    def test_synchronized_index_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_claim(root, "CLM-0001")
            write_index(root, [("CLM-0001", "supported")])
            self.assertEqual([], check_claim_index(root))

    def test_missing_claim_row_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_claim(root, "CLM-0001")
            write_index(root, [])
            codes = {issue.code for issue in check_claim_index(root)}
            self.assertIn("CLAIM_INDEX_OUT_OF_SYNC", codes)

    def test_stale_status_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_claim(root, "CLM-0001", status="supported")
            write_index(root, [("CLM-0001", "proposed")])
            codes = {issue.code for issue in check_claim_index(root)}
            self.assertIn("CLAIM_INDEX_STATUS_MISMATCH", codes)

    def test_legacy_confidence_does_not_create_index_state(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_claim(root, "CLM-0001", legacy_confidence="medium")
            write_index(root, [("CLM-0001", "supported")])
            self.assertEqual([], check_claim_index(root))

    def test_stale_index_row_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_index(root, [("CLM-9999", "supported")])
            codes = {issue.code for issue in check_claim_index(root)}
            self.assertIn("CLAIM_INDEX_OUT_OF_SYNC", codes)


if __name__ == "__main__":
    unittest.main()
