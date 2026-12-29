"""Protect the frozen V6.2 text, approved figures and front cover."""
import hashlib
from html.parser import HTMLParser
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET


MANUSCRIPT = Path(__file__).resolve().parents[1] / "manuscript"
GRAPHICS = MANUSCRIPT / "graphics"


def digest(path):
    data = path.read_bytes()
    if path.suffix in {".md", ".svg"}:
        data = data.replace(b"\r\n", b"\n")
    return hashlib.sha256(data).hexdigest()


class Images(HTMLParser):
    def __init__(self):
        super().__init__()
        self.items = []

    def handle_starttag(self, tag, attrs):
        if tag == "img":
            self.items.append(dict(attrs))


class FrozenEdition(unittest.TestCase):
    def test_approved_text(self):
        document = MANUSCRIPT / "v3/AI-WORK-AUTOPSY-V3.1-READER-DRAFT-v6.2.md"
        self.assertEqual(
            digest(document),
            "62acd860230d90a7c665ed72b0f0c2b0926d3d87bdbf7f219076624252f2ac15",
            "Preserve the accepted text and use a new version for changes.",
        )

    def test_approved_front_cover(self):
        cover = "cover/AI-Work-Autopsy-Cover-Proof-02.png"
        self.assertEqual(
            digest(GRAPHICS / cover),
            "b3122afff786ab1c8fae3d559b68d440226c4c76338fbbab5e7cf323b2394d59",
        )
        proof = Images()
        proof.feed((GRAPHICS / "reading-proof.html").read_text(encoding="utf-8"))
        self.assertEqual([img["src"] for img in proof.items if img["src"].startswith("cover/")], [cover])
        gallery = (GRAPHICS / "preview.html").read_text(encoding="utf-8")
        self.assertIn(f'href="{cover}"', gallery)

    def test_figure_set(self):
        sums = (GRAPHICS / "SHA256SUMS").read_text(encoding="utf-8").splitlines()
        expected = {name: sha for sha, name in (line.split("  ") for line in sums)}
        self.assertEqual(len(expected), 30)
        for idx in range(1, 11):
            with self.subTest(figure=idx):
                master, = (GRAPHICS / "figures").glob(f"{idx:02d}-*.svg")
                outline = GRAPHICS / "outlined" / master.name
                raster = GRAPHICS / "exports" / (master.stem + ".png")
                for path in (master, outline, raster):
                    self.assertEqual(digest(path), expected[path.relative_to(GRAPHICS).as_posix()])
                live = ET.parse(master).getroot()
                fixed = ET.parse(outline).getroot()
                self.assertEqual(live.attrib["viewBox"], fixed.attrib["viewBox"])
                self.assertIsNotNone(live.find(".//{*}text"))
                self.assertIsNotNone(fixed.find(".//{*}path"))
                self.assertIsNone(fixed.find(".//{*}text"))
                for svg in (live, fixed):
                    for tag in ("script", "image", "foreignObject"):
                        self.assertIsNone(svg.find(".//{*}" + tag))

    def test_proofs_reference_the_approved_outlines(self):
        outlines = {p.relative_to(GRAPHICS).as_posix() for p in (GRAPHICS / "outlined").glob("*.svg")}
        for proof in ("preview.html", "reading-proof.html"):
            with self.subTest(proof=proof):
                parser = Images()
                parser.feed((GRAPHICS / proof).read_text(encoding="utf-8"))
                for img in parser.items:
                    self.assertTrue(img.get("alt", "").strip())
                    self.assertTrue((GRAPHICS / img["src"]).is_file())
                figures = [img["src"] for img in parser.items if img["src"].startswith("outlined/")]
                self.assertEqual(len(figures), 10)
                self.assertEqual(set(figures), outlines)
