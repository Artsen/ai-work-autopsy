import tempfile
import unittest
from pathlib import Path

from tools.claim_index_check import check_claim_index


def write_claim(root: Path, claim_id: str, status: str = "supported", confidence: str = "medium") -> None:
    path = root / "research" / "claims" / f"{claim_id}-test.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        f"""# Claim\n\n```yaml\nid: {claim_id}\nclaim: Test claim\nstatus: {status}\nconfidence: {confidence}\n```\n""",
        encoding="utf-8",
    )


def write_index(root: Path, rows: list[tuple[str, str, str]]) -> None:
    path = root / "research" / "claims" / "README.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    body = "\n".join(f"| {claim_id} | Summary | {status} | {confidence} |" for claim_id, status, confidence in rows)
    path.write_text(
        "# Claim Ledger\n\n| ID | Claim | Status | Confidence |\n|---|---|---|---|\n" + body + "\n",
        encoding="utf-8",
    )


class ClaimIndexCheckTests(unittest.TestCase):
    def test_synchronized_index_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_claim(root, "CLM-0001")
            write_index(root, [("CLM-0001", "supported", "medium")])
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
            write_index(root, [("CLM-0001", "proposed", "medium")])
            codes = {issue.code for issue in check_claim_index(root)}
            self.assertIn("CLAIM_INDEX_STATUS_MISMATCH", codes)

    def test_stale_confidence_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_claim(root, "CLM-0001", confidence="high")
            write_index(root, [("CLM-0001", "supported", "medium")])
            codes = {issue.code for issue in check_claim_index(root)}
            self.assertIn("CLAIM_INDEX_CONFIDENCE_MISMATCH", codes)

    def test_stale_index_row_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_index(root, [("CLM-9999", "supported", "medium")])
            codes = {issue.code for issue in check_claim_index(root)}
            self.assertIn("CLAIM_INDEX_OUT_OF_SYNC", codes)


if __name__ == "__main__":
    unittest.main()
