import hashlib
import json
import unittest

from tools.build_exp0009_blind_corpus import (
    BLIND_OUTPUT_FIELDS,
    LEAK_PATTERNS,
    SCHEMA,
    build,
    render_json,
)


class Exp0009BlindCorpusTests(unittest.TestCase):
    def test_build_is_deterministic_and_reviewed_only(self):
        corpus_a, manifest_a = build()
        corpus_b, manifest_b = build()
        self.assertEqual(corpus_a, corpus_b)
        self.assertEqual(manifest_a, manifest_b)
        self.assertEqual(corpus_a["schema"], SCHEMA)
        self.assertGreater(len(corpus_a["records"]), 0)
        self.assertEqual(corpus_a["record_count"], len(corpus_a["records"]))
        self.assertEqual(manifest_a["included_reviewed_count"], len(corpus_a["records"]))
        self.assertEqual(corpus_a["source_family_count"], manifest_a["blind_source_family_count"])
        self.assertTrue(all(row["status"] != "reviewed" for row in manifest_a["excluded_nonreviewed"]))

    def test_projection_is_pseudonymized_and_source_bounded(self):
        corpus, manifest = build()
        allowed = set(BLIND_OUTPUT_FIELDS)
        blind_ids = []
        source_family_ids = set()
        for record in corpus["records"]:
            self.assertTrue(set(record).issubset(allowed))
            self.assertNotIn("id", record)
            self.assertNotIn("source_id", record)
            self.assertNotIn("title", record)
            self.assertNotIn("our_use", record)
            self.assertNotIn("related_claims", record)
            self.assertNotIn("tags", record)
            self.assertNotIn("caveats", record)
            self.assertNotIn("does_not_show", record)
            self.assertNotIn("reviews", record)
            self.assertNotIn("extraction", record)
            self.assertRegex(record["blind_id"], r"^B\d{3}$")
            self.assertRegex(record["source_family_id"], r"^S\d{3}$")
            blind_ids.append(record["blind_id"])
            source_family_ids.add(record["source_family_id"])
        self.assertEqual(len(blind_ids), len(set(blind_ids)))
        self.assertEqual(len(source_family_ids), corpus["source_family_count"])
        self.assertIn("canonical EVD id", manifest["explicitly_withheld_fields"])
        self.assertIn("canonical source id/slug", manifest["explicitly_withheld_fields"])

    def test_rendered_corpus_passes_project_leak_sentinels(self):
        corpus, manifest = build()
        text = render_json(corpus)
        for name, pattern in LEAK_PATTERNS.items():
            self.assertIsNone(pattern.search(text), name)
            self.assertEqual(manifest["leak_checks"][name], "pass")
        self.assertEqual(
            manifest["corpus_sha256_lf_utf8"],
            hashlib.sha256(text.encode("utf-8")).hexdigest(),
        )
        self.assertNotIn("builder_git_sha", manifest)
        self.assertIn("builder_sha256_lf_utf8", manifest)

    def test_manifest_unblinding_mapping_matches_corpus_exactly(self):
        corpus, manifest = build()
        corpus_ids = [record["blind_id"] for record in corpus["records"]]
        mapping_ids = [row["blind_id"] for row in manifest["record_mapping"]]
        self.assertEqual(corpus_ids, mapping_ids)
        self.assertEqual(len(mapping_ids), len(set(mapping_ids)))

        source_map = {row["source_family_id"]: row["source_id"] for row in manifest["source_mapping"]}
        self.assertEqual(len(source_map), corpus["source_family_count"])
        for record, mapping in zip(corpus["records"], manifest["record_mapping"], strict=True):
            self.assertEqual(record["blind_id"], mapping["blind_id"])
            self.assertEqual(record["source_family_id"], mapping["source_family_id"])
            self.assertEqual(source_map[record["source_family_id"]], mapping["source_id"])

        json.loads(render_json(corpus))
        json.loads(render_json(manifest))


if __name__ == "__main__":
    unittest.main()
