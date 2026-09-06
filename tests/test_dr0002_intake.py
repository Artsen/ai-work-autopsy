"""Offline invariants for mechanical REV-0010 application; no new adjudication."""
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]


def read_record(relative):
    text = (ROOT / relative).read_text(encoding="utf-8")
    return yaml.safe_load(re.search(r"```yaml\n(.*?)\n```", text, re.S).group(1))


def stable_digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False,
                                     separators=(",", ":")).encode()).hexdigest()


class DR0002IntakeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest = json.loads((ROOT / "research/DR-0002-source-crosswalk.json").read_text(encoding="utf-8"))
        cls.sources = cls.manifest["records"]
        cls.evidence = cls.manifest["candidate_evidence_index"]

    def test_complete_conceptual_source_set(self):
        self.assertEqual(len(self.sources), 47)
        self.assertEqual(len({r["acquisition_id"] for r in self.sources}), 47)
        self.assertEqual(self.manifest["counts"]["source_types"], {"paper": 14, "standard": 20, "repository": 13})

    def test_source_states_and_fingerprints(self):
        for entry in self.sources:
            with self.subTest(source=entry["source_id"]):
                source = read_record(entry["source_record"])
                self.assertEqual(source["id"], entry["source_id"])
                self.assertEqual(source["status"], "candidate")
                self.assertEqual(source["provenance"]["sha256"], entry["primary_artifact"]["sha256"])
                self.assertFalse(source["intake"]["full_text_committed"])
                self.assertEqual(source["claims_supported"], [])

    def test_artifact_metadata_is_exact_and_role_typed(self):
        for entry in self.sources:
            self.assertTrue(entry["reviewed_version"])
            for artifact in entry["artifacts"]:
                self.assertRegex(artifact["sha256"], r"^[a-f0-9]{64}$")
                self.assertIsInstance(artifact["byte_size"], int)
                self.assertGreater(artifact["byte_size"], 0)
                self.assertTrue(artifact["role"])

    def test_evidence_has_frozen_rev0010_review(self):
        self.assertEqual(len(self.evidence), 66)
        self.assertEqual({e["id"] for e in self.evidence}, {f"EVD-{n:04d}" for n in range(34, 100)})
        for entry in self.evidence:
            evd = read_record(entry["path"])
            self.assertEqual(evd["status"], "reviewed")
            self.assertEqual(evd["intake_status"], "accepted")
            self.assertEqual(evd["adjudication_status"], "reviewed")
            self.assertEqual(evd["reviews"], [{
                "actor": "model", "model": "GPT-5.6 Sol", "run_id": "REV-0010",
                "blind_to_prior_reasoning": False, "source_fingerprint": evd["source_fingerprint"],
                "criteria": "source-bounded evidence adjudication against extracted DR-0002 primary-source corpus",
                "result": "pass", "reviewed_at": "2026-09-06",
            }])
            self.assertEqual(evd["related_claims"], [])
            self.assertIn("reviewed-evidence", evd["tags"])
            self.assertNotIn("candidate-intake", evd["tags"])
            self.assertIn("DR-0002", evd["tags"])
            self.assertNotEqual(evd["source_statement"], evd["our_use"])

    def test_source_evidence_crosswalk(self):
        mapped = [eid for source in self.sources for eid in source["candidate_evidence"]]
        indexed = [evd["id"] for evd in self.evidence]
        self.assertEqual(len(set(mapped)), len(mapped))
        self.assertCountEqual(mapped, indexed)
        self.assertEqual(len(indexed), self.manifest["counts"]["candidate_evds"])
        self.assertEqual(self.manifest["counts"]["reviewed_evds"], 66)
        self.assertEqual(self.manifest["original_intake_counts"]["candidate_evds"], 65)
        for source in self.sources:
            self.assertEqual(source["candidate_count"], len(source["candidate_evidence"]))
            if not source["candidate_evidence"]:
                self.assertTrue(source["zero_candidate_reason"])

    def test_evidence_locator_and_reviewed_object_agree(self):
        by_id = {s["source_id"]: s for s in self.sources}
        for entry in self.evidence:
            evd = read_record(entry["path"])
            locator = evd["locator"]
            fp = evd["source_fingerprint"]
            self.assertIn(fp, by_id[evd["source_id"]]["reviewed_representation_sha256"])
            self.assertEqual(fp, locator["artifact_sha256"])
            self.assertEqual(fp, evd["extraction"]["source_fingerprint"])
            self.assertTrue(locator["anchor_quote"])
            self.assertTrue(locator["source_url"].startswith("https://"))
            self.assertTrue(locator["pages"] or locator["section"] or locator.get("repository_file"))
            if locator.get("repository_file"):
                self.assertRegex(locator["commit"], r"^[a-f0-9]{40}$")
                start, end = locator["line_range"]
                self.assertGreaterEqual(start, 1)
                self.assertGreaterEqual(end, start)

    def test_repository_locators_resolve_to_pinned_file_index(self):
        by_id = {s["source_id"]: s for s in self.sources}
        for entry in self.evidence:
            loc = entry["locator"]
            if "repository_file" not in loc:
                continue
            files = by_id[entry["source_id"]]["repository_file_fingerprints"]
            file = next(f for f in files if f["file"] == loc["repository_file"])
            self.assertEqual(file["sha256"], loc["artifact_sha256"])
            self.assertEqual(file["commit"], loc["commit"])
            self.assertLessEqual(loc["line_range"][1], file["line_count"])

    def test_citation_mismatches_never_become_valid_source_artifacts(self):
        corrected = [s for s in self.sources if s["citation_correction"]]
        self.assertEqual({s["acquisition_id"] for s in corrected}, {"agenttrace", "agent-sentry"})
        for source in corrected:
            correction = source["citation_correction"]
            self.assertNotEqual(correction["incorrect_dr_0002_url"], correction["corrected_canonical_url"])
            for artifact in correction["mismatch_pdf_evidence"]:
                self.assertEqual(artifact["role"], "citation-mismatch-evidence")
                self.assertNotIn(artifact["sha256"], source["reviewed_representation_sha256"])

    def test_license_gate_and_no_full_text(self):
        classes = {"redistribution_confirmed", "limited_excerpt_only", "metadata_only", "unclear"}
        for source in self.sources:
            self.assertIn(source["redistribution"]["classification"], classes)
            self.assertTrue(source["redistribution"]["conditions"])
        self.assertEqual(self.manifest["counts"]["full_text_files_committed"], 0)
        self.assertEqual(self.manifest["counts"]["ocr_count"], 0)

    def test_no_exact_duplicate_reviewed_statements(self):
        statements = [read_record(e["path"])["source_statement"].strip().casefold() for e in self.evidence]
        self.assertEqual(len(statements), len(set(statements)))

    def test_source_packets_unchanged_from_frozen_head(self):
        # Frozen 245d302 baseline, normalized text to avoid checkout CRLF differences.
        sources = {r["source_record"]: (ROOT / r["source_record"]).read_text(encoding="utf-8")
                   for r in self.sources}
        self.assertEqual(stable_digest(sources), "7b9ecd915608e661a0494f7ee0dc8e4670bed072b034e099425f2d547a323543")

    def test_artifact_version_url_license_metadata_unchanged(self):
        keys = ("conceptual_identity", "reviewed_version", "primary_artifact", "artifacts",
                "reviewed_representation_sha256", "repository_file_fingerprints", "redistribution", "citation_correction")
        projection = {r["source_id"]: {k: r[k] for k in keys} for r in self.sources}
        self.assertEqual(stable_digest(projection), "d13c3d4e7490630dec5a1955f4c9a48649a175e690388b255d1f45fbb6270b49")

    def test_64_accepted_propositions_and_extractions_unchanged(self):
        ignored = {"status", "intake_status", "adjudication_status", "reviews", "tags"}
        projection = {}
        for e in self.evidence:
            if e["id"] in {"EVD-0056", "EVD-0099"}:
                continue
            evd = read_record(e["path"])
            projection[evd["id"]] = {k: v for k, v in evd.items() if k not in ignored}
        self.assertEqual(len(projection), 64)
        self.assertEqual(stable_digest(projection), "19d213e5845f75aa585413ad150c262e32fc3180d8993699ce3ed3ac31296ea2")

    def test_sodamem_frozen_split(self):
        old = read_record("research/evidence/EVD-0056-dr-0002-sodamem-paper.md")
        new = read_record("research/evidence/EVD-0099-dr-0002-sodamem-paper.md")
        self.assertEqual(old["title"], "SodaMem's reported 92.8% LongMemEval-S accuracy is the best of three runs")
        self.assertEqual(old["source_statement"], "For the store-of-record LongMemEval-S configuration, SodaMem reports 464/500 (92.8%) as the best of N=3 runs, with a reported median accuracy of 90.6%.")
        self.assertNotIn("self-grading", json.dumps(old))
        self.assertEqual(old["our_use"], "Preserve run-selection provenance when comparing reported system accuracy; a best-of-N headline should not be read as a single-run or central-tendency estimate.")
        self.assertEqual(old["locator"]["anchor_quote"], "best of N=3")
        self.assertEqual(old["locator"]["pages"], [1])
        self.assertEqual(old["locator"]["additional_locators"][0]["pages"], [5])
        self.assertEqual(new["title"], "SodaMem evaluates its store-of-record answers with the same Flash model used as reader")
        self.assertEqual(new["source_statement"], "The SodaMem store-of-record setup uses deepseek-v4-flash for planner, reader, and judge; the paper explicitly describes the evaluation as self-grading and notes that absolute accuracy may shift under an independent GPT-4o judge.")
        self.assertEqual(new["source_id"], "dr-0002-sodamem-paper")
        self.assertEqual(new["our_use"], "Preserve evaluator identity and dependence when interpreting model-graded benchmark results; same-model answer generation and judging is not an independent evaluation channel.")
        self.assertEqual(new["source_fingerprint"], "2378d50311b16c7a86b07363d45f4a52576e495b59ab66befddaec1c0e9dd2f7")
        self.assertEqual(new["locator"]["pages"], [5])
        self.assertEqual(new["extraction"], old["extraction"])
        self.assertNotEqual(new["extraction"]["run_id"], "REV-0010")
        self.assertEqual(new["candidate_basis"], "direct")
        source = next(r for r in self.sources if r["source_id"] == new["source_id"])
        self.assertEqual(source["candidate_evidence"], ["EVD-0055", "EVD-0056", "EVD-0057", "EVD-0099"])
        self.assertEqual(source["candidate_count"], 4)

    def test_additional_locators_and_index_match_records(self):
        for entry in self.evidence:
            evd = read_record(entry["path"])
            self.assertEqual(entry["title"], evd["title"])
            self.assertEqual(entry["locator"], evd["locator"])
            for loc in evd["locator"].get("additional_locators", []):
                self.assertEqual(loc["artifact_sha256"], evd["source_fingerprint"])
                self.assertTrue(loc["anchor_quote"])
                self.assertTrue(loc["pages"])
                self.assertTrue(loc["source_url"].startswith("https://"))

    def test_reviewed_index_contains_each_dr0002_id_once(self):
        text = (ROOT / "research/evidence/README.md").read_text(encoding="utf-8")
        ids = re.findall(r"\|\s*(EVD-\d{4,})\s*\|", text)
        for n in range(34, 100):
            self.assertEqual(ids.count(f"EVD-{n:04d}"), 1)

    def test_repository_paths_are_safe(self):
        for path in [s["source_record"] for s in self.sources] + [e["path"] for e in self.evidence]:
            self.assertFalse(PurePosixPath(path).is_absolute())
            self.assertNotIn("..", PurePosixPath(path).parts)
            self.assertNotIn("\\", path)
            self.assertTrue((ROOT / path).is_file())

    def test_intake_contains_no_machine_paths_or_credentials(self):
        paths = [ROOT / s["source_record"] for s in self.sources] + [ROOT / e["path"] for e in self.evidence]
        paths += list((ROOT / "research").glob("DR-0002-*"))
        for path in paths:
            text = path.read_text(encoding="utf-8")
            with self.subTest(path=path.name):
                self.assertNotRegex(text, r"(?<![A-Za-z0-9])[A-Za-z]:[\\/]")
                self.assertNotRegex(text, r"sk-(?:proj-)?[A-Za-z0-9_-]{20,}")
                self.assertNotIn("OPENAI" + "_API_KEY", text)


if __name__ == "__main__":
    unittest.main()
