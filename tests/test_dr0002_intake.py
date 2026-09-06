"""Offline invariants for the candidate intake; not semantic evidence adjudication."""
import json
from pathlib import Path, PurePosixPath
import re
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]


def read_record(relative):
    text = (ROOT / relative).read_text(encoding="utf-8")
    return yaml.safe_load(re.search(r"```yaml\n(.*?)\n```", text, re.S).group(1))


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

    def test_evidence_remains_unadjudicated(self):
        for entry in self.evidence:
            evd = read_record(entry["path"])
            self.assertEqual(evd["status"], "extracted")
            self.assertEqual(evd["intake_status"], "candidate")
            self.assertEqual(evd["adjudication_status"], "unadjudicated")
            self.assertEqual(evd["reviews"], [])
            self.assertEqual(evd["related_claims"], [])
            self.assertNotEqual(evd["source_statement"], evd["our_use"])

    def test_source_evidence_crosswalk(self):
        mapped = [eid for source in self.sources for eid in source["candidate_evidence"]]
        indexed = [evd["id"] for evd in self.evidence]
        self.assertEqual(len(set(mapped)), len(mapped))
        self.assertCountEqual(mapped, indexed)
        self.assertEqual(len(indexed), self.manifest["counts"]["candidate_evds"])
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

    def test_no_exact_duplicate_candidate_statements(self):
        statements = [read_record(e["path"])["source_statement"].strip().casefold() for e in self.evidence]
        self.assertEqual(len(statements), len(set(statements)))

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
