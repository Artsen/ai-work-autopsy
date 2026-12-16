"""Protect John Crafts' approved V6.7 reading proof and the files extracted from it."""
from base64 import b64decode
from hashlib import sha256
from html.parser import HTMLParser
from pathlib import Path
import unittest


BOOK = Path(__file__).resolve().parents[1] / "manuscript"
ART = BOOK / "graphics/v6.7"
PROOF = ART / "reading-proof.html"
MANUSCRIPT = BOOK / "v3/AI-WORK-AUTOPSY-V3.1-READER-DRAFT-v6.7.md"
COVER = BOOK / "graphics/cover/AI-Work-Autopsy-Cover-Proof-02.png"
PROOF_HASH = "075ce7b1cb503b3921eabe4fcc7d1704f17ec0bf932979bc1576317983a012e5"
TEXT_HASH = "9dc309aadb809af033bdad5d6b152812b1ddc1537924294fd0d6edf95eaa4f26"
# Artwork IDs predate the reader-facing figure numbers.
ART_IDS = (1, 2, 4, 5, 6, 7, 3, 8, 10, 9)


class EmbeddedFiles(HTMLParser):
    def __init__(self):
        super().__init__()
        self.images = []
        self.downloads = []

    def handle_starttag(self, tag, attrs):
        item = dict(attrs)
        if tag == "img":
            self.images.append(item["src"])
        if tag == "a" and "download" in item:
            self.downloads.append((item["download"], item["href"]))


def unpack(uri):
    return b64decode(uri.split(";base64,", 1)[1], validate=True)


class TestV67Freeze(unittest.TestCase):
    def test_author_copy(self):
        self.assertEqual(sha256(PROOF.read_bytes()).hexdigest(), PROOF_HASH)
        self.assertEqual(sha256(MANUSCRIPT.read_bytes()).hexdigest(), TEXT_HASH)

    def test_inventory(self):
        expected = {MANUSCRIPT, PROOF}
        expected.update((ART / "records").glob("*.csv"))
        expected.update((ART / "outlined").glob("*.svg"))
        entries = (ART / "SHA256SUMS").read_text(encoding="utf-8").splitlines()
        self.assertEqual(len(entries), 14)
        for entry in entries:
            digest, name = entry.split("  ", 1)
            path = (ART / name).resolve()
            self.assertIn(path, expected)
            expected.remove(path)
            self.assertEqual(sha256(path.read_bytes()).hexdigest(), digest, name)
        self.assertFalse(expected)

    def test_embedded_files_match_checkout(self):
        doc = EmbeddedFiles()
        doc.feed(PROOF.read_text(encoding="utf-8"))
        doc.close()
        self.assertEqual(len(doc.images), 11)
        self.assertEqual(unpack(doc.images[0]), COVER.read_bytes())
        for asset_id, uri in zip(ART_IDS, doc.images[1:]):
            path, = (ART / "outlined").glob(f"{asset_id:02d}-*.svg")
            self.assertEqual(unpack(uri), path.read_bytes(), path.name)
        self.assertCountEqual(
            [name for name, uri in doc.downloads],
            ["AI-Work-Autopsy-10-reviews.csv", "AI-Work-Autopsy-77-sources.csv"],
        )
        for name, uri in doc.downloads:
            self.assertEqual(unpack(uri), (ART / "records" / name).read_bytes(), name)


if __name__ == "__main__":
    unittest.main()
