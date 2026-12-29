"""Regression checks for the private V6.3 proof. The V6.2 freeze suite is separate."""
from collections import Counter
from hashlib import sha256
from html.parser import HTMLParser
from pathlib import Path
import re
import unittest
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "manuscript"
ART = BOOK / "graphics/v6.3"
ORDER = [1, 2, 4, 5, 6, 7, 3, 8, 10, 9]


def manuscript(version):
    filename = "AI-WORK-AUTOPSY-V3.1-READER-DRAFT-v" + version + ".md"
    return (BOOK / "v3" / filename).read_text(encoding="utf-8")


class Proof(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids, self.targets, self.images, self.plates = [], [], [], []
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "figure":
            self.plates.append(a["id"])
        if tag == "label":
            self.targets.append(a["for"])
        if tag == "a" and a["href"].startswith("#"):
            self.targets.append(a["href"][1:])
        if tag == "img":
            self.images.append(a)


class TestReadingProof63(unittest.TestCase):
    def test_kept_evidence(self):
        old, new = (manuscript(v) for v in ("6.2", "6.3"))
        def references(text):
            return text.split("# References\n", 1)[1].split("## Project records", 1)[0]
        self.assertEqual(references(old), references(new))
        self.assertEqual(new.count("take a wheel"), 1)
        self.assertEqual(len(re.findall(r"^# [1-9]\. ", new, re.M)), 9)
        for quote in old.splitlines():
            if quote.startswith("> "):
                self.assertIn(quote, new)
        line = next(p for p in old.splitlines() if p.startswith("So we designed"))
        self.assertIn("> " + line.split(". ", 1)[0] + ".", new)
        self.assertEqual(old.split("```yaml")[1].split("```")[0],
                         new.split("```yaml")[1].split("```")[0])

    def test_inventory(self):
        names = []
        for record in (ART / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
            checksum, name = record.split("  ", 1)
            target = (ART / name).resolve()
            self.assertIn(BOOK, target.parents)
            data = target.read_bytes().replace(b"\r\n", b"\n")
            self.assertEqual(sha256(data).hexdigest(), checksum, name)
            names.append(name)
        self.assertEqual(len(set(names)), 24)

    def test_nav_art_and_text(self):
        for file, prefix in (("reading-proof.html", "fig-"), ("preview.html", "fig")):
            proof = Proof(ART / file)
            self.assertEqual(max(Counter(proof.ids).values()), 1)
            self.assertFalse(set(proof.targets) - set(proof.ids))
            self.assertEqual(proof.plates, [prefix + f"{i:02d}" for i in range(1, 11)])
            if file == "reading-proof.html":
                self.assertEqual(proof.images.pop(0)["src"], "../cover/AI-Work-Autopsy-Cover-Proof-02.png")
            self.assertEqual(len(proof.images), 10)
            for i, (asset, img) in enumerate(zip(ORDER, proof.images), 1):
                master, = (ART / "figures").glob(f"{asset:02d}-*.svg")
                self.assertEqual(img["src"], "outlined/" + master.name)
                live = ET.parse(master).getroot()
                copy = ET.parse(ART / img["src"]).getroot()
                text = " ".join(elem.text or "" for elem in live.findall(".//{*}text"))
                self.assertIn(f"FIG. {i:02d}", text)
                self.assertTrue(img["alt"].strip())
                self.assertEqual(copy.attrib["viewBox"], live.attrib["viewBox"])
                self.assertEqual(copy.attrib["height"], img["height"])
                self.assertEqual(live.find("{*}desc").text, copy.find("{*}desc").text)
                self.assertIsNone(copy.find(".//{*}text"))
                self.assertIsNotNone(copy.find(".//{*}path"))
                if asset == 7:
                    for result in ("+48%", "−17%", "+127%", "No significant gain"):
                        self.assertIn(result, text)


if __name__ == "__main__":
    unittest.main()

