import unittest

from tools.run_api_research import build_request, collect_web_metadata, validate_condition_result


class RunApiResearchTests(unittest.TestCase):
    def setUp(self):
        self.config = {
            "model": "gpt-5.6-sol",
            "reasoning_effort": "high",
            "service_tier": "default",
            "truncation": "disabled",
        }

    def test_no_tools_condition_keeps_tools_empty(self):
        condition = {"tool_mode": "none", "max_output_tokens": 1000}
        payload = build_request(self.config, condition, "developer", "user")
        self.assertEqual([], payload["tools"])
        self.assertNotIn("include", payload)
        self.assertNotIn("tool_choice", payload)
        self.assertFalse(payload["store"])

    def test_web_search_condition_records_sources(self):
        condition = {
            "tool_mode": "web_search",
            "max_output_tokens": 1000,
            "search_context_size": "high",
        }
        payload = build_request(self.config, condition, "developer", "user")
        self.assertEqual(
            [{"type": "web_search", "search_context_size": "high"}],
            payload["tools"],
        )
        self.assertEqual("auto", payload["tool_choice"])
        self.assertEqual(["web_search_call.action.sources"], payload["include"])

    def test_collect_web_metadata_counts_calls_and_deduplicates_urls(self):
        output = [
            {
                "type": "web_search_call",
                "action": {
                    "type": "search",
                    "sources": [
                        {"type": "url", "url": "https://example.com/a"},
                        {"type": "url", "url": "https://example.com/a"},
                        {"type": "url", "url": "https://example.com/b"},
                    ],
                },
            }
        ]
        calls, urls = collect_web_metadata(output)
        self.assertEqual(1, calls)
        self.assertEqual(["https://example.com/a", "https://example.com/b"], urls)

    def test_research_validity_requires_json_and_expected_tool_behavior(self):
        result = {
            "valid": True,
            "raw_output_text": '{"ok": true}',
            "checks": {"response_completed": True},
            "web_search_call_count": 1,
            "web_source_urls": ["https://example.com"],
            "failure_class": None,
        }
        validate_condition_result(result, "web_search")
        self.assertTrue(result["valid"])
        self.assertEqual({"ok": True}, result["parsed_output_json"])

        bad = {
            "valid": True,
            "raw_output_text": "not-json",
            "checks": {"response_completed": True},
            "web_search_call_count": 0,
            "web_source_urls": [],
            "failure_class": None,
        }
        validate_condition_result(bad, "none")
        self.assertFalse(bad["valid"])
        self.assertEqual("research_condition_validity_failed", bad["failure_class"])


if __name__ == "__main__":
    unittest.main()
