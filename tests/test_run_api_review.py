import unittest

from tools.run_api_review import build_schedule, compose_user_text, sha256_text


class ApiReviewHarnessTests(unittest.TestCase):
    def test_schedule_contains_balanced_conditions_and_is_deterministic(self):
        first = build_schedule(5, 8008)
        second = build_schedule(5, 8008)
        self.assertEqual(first, second)
        self.assertEqual(10, len(first))
        self.assertEqual(5, sum(1 for item in first if item["condition"] == "blind"))
        self.assertEqual(5, sum(1 for item in first if item["condition"] == "informed"))
        self.assertEqual(list(range(1, 11)), [item["execution_order"] for item in first])

    def test_informed_condition_adds_only_appendix_after_separator(self):
        blind = "BASE\n"
        appendix = "APPENDIX\n"
        self.assertEqual("BASE\n", compose_user_text(blind, appendix, False))
        self.assertEqual("BASE\n\n---\n\nAPPENDIX\n", compose_user_text(blind, appendix, True))

    def test_hash_is_stable(self):
        self.assertEqual(sha256_text("same"), sha256_text("same"))
        self.assertNotEqual(sha256_text("same"), sha256_text("different"))


if __name__ == "__main__":
    unittest.main()
