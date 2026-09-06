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
        condition = {"tool_mode": "none", "require_json": True, "max_output_tokens": 1000}
        payload = build_request(self.config, condition, "developer", "user")
        self.assertEqual([], payload["tools"])
        self.assertNotIn("include", payload)
        self.assertNotIn("tool_choice", payload)
        self.assertFalse(payload["store"])

    def test_web_search_condition_records_sources(self):
        condition = {
            "tool_mode": "web_search",
            "require_json": False,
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

    def test_json_required_condition_fails_on_non_json(self):
        result = {
            "valid": True,
            "raw_output_text": "not-json",
            "checks": {"response_completed": True},
            "web_search_call_count": 0,
            "web_source_urls": [],
            "failure_class": None,
        }
        condition = {"tool_mode": "none", "require_json": True}
        validate_condition_result(result, condition)
        self.assertFalse(result["valid"])
        self.assertEqual("research_condition_validity_failed", result["failure_class"])
        self.assertFalse(result["output_format"]["json_parseable"])
        self.assertTrue(result["output_format"]["json_required_for_validity"])

    def test_web_discovery_json_is_requested_but_not_validity_gate(self):
        result = {
            "valid": True,
            "raw_output_text": "usable research prose with citation rendering",
            "checks": {"response_completed": True},
            "web_search_call_count": 1,
            "web_source_urls": ["https://example.com"],
            "failure_class": None,
        }
        condition = {"tool_mode": "web_search", "require_json": False}
        validate_condition_result(result, condition)
        self.assertTrue(result["valid"])
        self.assertIsNone(result["parsed_output_json"])
        self.assertFalse(result["output_format"]["json_parseable"])
        self.assertFalse(result["output_format"]["json_required_for_validity"])
        self.assertNotIn("valid_json_object", result["checks"])

    def test_web_discovery_still_requires_search_receipt(self):
        result = {
            "valid": True,
            "raw_output_text": '{"ok": true}',
            "checks": {"response_completed": True},
            "web_search_call_count": 0,
            "web_source_urls": [],
            "failure_class": None,
        }
        condition = {"tool_mode": "web_search", "require_json": False}
        validate_condition_result(result, condition)
        self.assertFalse(result["valid"])
        self.assertEqual("research_condition_validity_failed", result["failure_class"])


if __name__ == "__main__":
    unittest.main()
