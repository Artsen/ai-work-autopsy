"""Check the private V6.4 draft, reading controls and Figure 07 recount."""
from collections import Counter
from hashlib import sha256
import json
import re
import unittest
import xml.etree.ElementTree as ET

if __package__:
    from .test_v63_proof import BOOK, ORDER, Proof, manuscript
else:
    from test_v63_proof import BOOK, ORDER, Proof, manuscript


ART = BOOK / "graphics/v6.4"
PREVIOUS = BOOK / "graphics/v6.3"


def content(path):
    data = path.read_bytes()
    return data if path.suffix == ".png" else data.replace(b"\r\n", b"\n")


class TestProof64(unittest.TestCase):
    def test_sources(self):
        old, new = (manuscript(v) for v in ("6.3", "6.4"))

        def refs(s):
            return s.split("# References\n", 1)[1].split("## Project records", 1)[0]

        self.assertEqual(refs(old), refs(new))
        self.assertEqual(re.findall(r"^> .+$", old, re.M), re.findall(r"^> .+$", new, re.M))
        self.assertEqual(re.findall(r"https://[^)]+", old), re.findall(r"https://[^)]+", new))
        self.assertEqual(len(re.findall(r"^# [1-9]\. ", new, re.M)), 9)
        self.assertIn("Monday, September 7", new)
        self.assertNotIn("fraction of a cent", new)
        self.assertEqual(new.count("take a wheel"), 1)

    def test_artifacts(self):
        names = set()
        for line in (ART / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
            checksum, name = line.split("  ", 1)
            target = (ART / name).resolve()
            self.assertIn(BOOK, target.parents)
            self.assertNotIn(name, names)
            names.add(name)
            self.assertEqual(sha256(content(target)).hexdigest(), checksum, name)
        self.assertEqual(len(names), 31)
        self.assertIn("../cover/AI-Work-Autopsy-Cover-Proof-02.png", names)
        self.assertIn("source/reading.js", names)
        self.assertIn("source/reading.css", names)

    def test_reading_controls_and_artwork(self):
        for name, prefix in (("preview.html", "fig"), ("reading-proof.html", "fig-")):
            proof = Proof(ART / name)
            self.assertEqual(len(proof.ids), len(set(proof.ids)))
            self.assertFalse(set(proof.targets) - set(proof.ids))
            self.assertEqual(proof.plates, [prefix + f"{i:02d}" for i in range(1, 11)])
        doc = (ART / "reading-proof.html").read_text(encoding="utf-8")
        self.assertIn('id="reading-progress"', doc)
        self.assertIn('role="progressbar"', doc)
        self.assertNotIn("<script src", doc)
        for part in ("reading.css", "reading.js"):
            self.assertIn((ART / "source" / part).read_text(encoding="utf-8"), doc)
        article = doc.split("<article>", 1)[1].split("</article>", 1)[0]
        self.assertEqual(len(re.findall(r"<h[123] id=", article)), 46)
        self.assertEqual(proof.images[0]["src"], "../cover/AI-Work-Autopsy-Cover-Proof-02.png")
        self.assertEqual(len(proof.images), 11)
        self.assertEqual(doc.count("<summary>Read as text</summary>"), 10)
        for i, (art_id, img) in enumerate(zip(ORDER, proof.images[1:]), 1):
            file, = (ART / "figures").glob(f"{art_id:02d}-*.svg")
            self.assertEqual(img["src"], "outlined/" + file.name)
            self.assertTrue(img["alt"].strip())
            master = ET.parse(file).getroot()
            outlined = ET.parse(ART / img["src"]).getroot()
            self.assertIn(f"FIG. {i:02d}", "".join(master.itertext()))
            self.assertEqual(master.get("viewBox"), outlined.get("viewBox"))
            self.assertEqual(master.get("height"), img["height"])
            self.assertIsNone(outlined.find(".//{*}text"))
            self.assertIsNotNone(outlined.find(".//{*}path"))
            for kind in ("figures", "outlined"):
                self.assertEqual(content(ART / kind / file.name) != content(PREVIOUS / kind / file.name),
                                 i in {1, 7, 8}, file.name)

    def test_figure_07_against_first_trial(self):
        source = BOOK.parent / "research/audits/DEC-0007-source-state-dry-run.json"
        records = json.loads(source.read_text(encoding="utf-8"))["records"]
        self.assertEqual(len({r["id"] for r in records}), 77)
        counts = Counter()
        for record in records:
            dims = {k for k, v in record["dimensions"].items() if v["proposed"] == "UNRESOLVED"}
            self.assertNotEqual(dims, {"rights_status"})
            if "rights_status" in dims:
                counts["rights-and-other"] += 1
            else:
                counts["unresolved-cell" if dims else "resolved-cell"] += 1
        self.assertEqual(counts, {"rights-and-other": 30, "unresolved-cell": 19, "resolved-cell": 28})
        svg = ET.parse(ART / "figures/03-source-migration.svg").getroot()
        href = "{http://www.w3.org/1999/xlink}href"
        # Count plotted groups only. The key repeats two marks below the plot.
        plotted = Counter(use.get(href)[1:] for use in svg.findall("./{*}g[@aria-label]/{*}use"))
        row = svg.find(".//{*}g[@id='resolved-row']")
        plotted["resolved-cell"] = plotted.pop("resolved-row") * len(row.findall("{*}use"))
        self.assertEqual(plotted, counts)


if __name__ == "__main__":
    unittest.main()
