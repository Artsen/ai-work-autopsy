import hashlib
import json
import unittest

from tools.build_exp0009_blind_corpus import (
    ALLOWED_FIELDS,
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
        self.assertTrue(all(row["status"] != "reviewed" for row in manifest_a["excluded_nonreviewed"]))

    def test_projection_contains_only_frozen_fields(self):
        corpus, _ = build()
        allowed = set(ALLOWED_FIELDS)
        ids = []
        for record in corpus["records"]:
            self.assertTrue(set(record).issubset(allowed))
            self.assertNotIn("our_use", record)
            self.assertNotIn("related_claims", record)
            self.assertNotIn("tags", record)
            self.assertNotIn("reviews", record)
            self.assertNotIn("extraction", record)
            ids.append(record["id"])
        self.assertEqual(len(ids), len(set(ids)))
        # The stimulus order is intentionally not chronological/ID-sorted.
        if len(ids) > 3:
            self.assertNotEqual(ids, sorted(ids))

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

    def test_manifest_and_corpus_ids_match_exactly(self):
        corpus, manifest = build()
        self.assertEqual(
            manifest["included_ids_in_stimulus_order"],
            [record["id"] for record in corpus["records"]],
        )
        # Ensure JSON serialization itself remains valid and ordinary data.
        json.loads(render_json(corpus))
        json.loads(render_json(manifest))


if __name__ == "__main__":
    unittest.main()
