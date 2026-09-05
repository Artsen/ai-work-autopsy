import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

import yaml

from tools import run_api_review as harness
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


class PreflightTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.config = yaml.safe_load(
            (Path(__file__).resolve().parents[1] / "experiments/EXP-0008/config.yaml").read_text(encoding="utf-8")
        )
        for relative, text in (
            (self.config["developer_message_path"], "Follow the supplied instruction.\n"),
            (harness.PREFLIGHT_STIMULUS, "Return exactly API_PREFLIGHT_OK.\n"),
        ):
            path = self.root / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        # Deliberately do not create either experimental stimulus.
        self.config_path = self.root / "config.yaml"
        self.config_path.write_text(yaml.safe_dump(self.config), encoding="utf-8")
        self.fake_sdk = SimpleNamespace(OpenAI=MagicMock())
        self.client = self.fake_sdk.OpenAI.return_value.__enter__.return_value
        self.usage = {"input_tokens": 20, "output_tokens": 8, "total_tokens": 28,
                      "input_tokens_details": {"cached_tokens": 0}}
        self.response = SimpleNamespace(
            status="completed", output_text="API_PREFLIGHT_OK\n", model="returned-model-id",
            id="resp_fake", _request_id="req_fake",
            usage=SimpleNamespace(model_dump=lambda **kwargs: self.usage),
        )
        self.client.responses.create.return_value = self.response
        self.secret = "unit-test-placeholder-credential"

    def execute(self, dry_run=False, key_present=True):
        self.console = io.StringIO()
        with (
            patch.object(harness, "__file__", str(self.root / "tools/run_api_review.py")),
            patch.object(harness, "git_sha", return_value="test-commit"),
            patch.object(harness.importlib.metadata, "version", return_value="3.8.0"),
            patch.dict("os.environ", {"OPENAI_API_KEY": self.secret} if key_present else {}, clear=True),
            patch.dict("sys.modules", {"openai": self.fake_sdk}),
            patch("socket.socket", side_effect=AssertionError("Network forbidden in unit tests")),
            patch.object(harness, "build_schedule", side_effect=AssertionError("Preflight must not schedule trials")),
            contextlib.redirect_stdout(self.console), contextlib.redirect_stderr(self.console),
        ):
            code = harness.run(self.config_path, dry_run, None, preflight=True)
        self.assertFalse((self.root / self.config["results_root"]).exists())
        self.assertNotIn(self.secret, self.console.getvalue())
        return code

    def result(self):
        paths = list((self.root / harness.PREFLIGHT_RESULTS).glob("*/preflight.json"))
        self.assertEqual(1, len(paths))
        text = paths[0].read_text(encoding="utf-8")
        self.assertNotIn(self.secret, text)
        return json.loads(text)

    def test_preflight_preview_needs_neither_key_sdk_nor_experiment_stimuli(self):
        self.assertEqual(0, self.execute(dry_run=True, key_present=False))
        self.fake_sdk.OpenAI.assert_not_called()
        self.assertFalse((self.root / harness.PREFLIGHT_RESULTS).exists())
        preview = json.loads(self.console.getvalue())
        self.assertFalse(preview["counts_as_experiment_trial"])
        self.assertNotIn("schedule", preview)

    def test_missing_key_refuses_request(self):
        self.assertEqual(2, self.execute(key_present=False))
        self.fake_sdk.OpenAI.assert_not_called()
        self.assertFalse((self.root / harness.PREFLIGHT_RESULTS).exists())

    def test_one_request_preserves_settings_and_records_separate_metadata(self):
        self.assertEqual(0, self.execute())
        self.fake_sdk.OpenAI.assert_called_once_with(api_key=self.secret, max_retries=0, timeout=60.0)
        self.client.responses.create.assert_called_once()
        self.client.models.retrieve.assert_not_called()
        request = self.client.responses.create.call_args.kwargs
        self.assertEqual(self.config["model"], request["model"])
        self.assertEqual({"effort": "high"}, request["reasoning"])
        self.assertEqual([], request["tools"])
        self.assertIs(False, request["store"])
        self.assertEqual("disabled", request["truncation"])
        self.assertEqual(512, request["max_output_tokens"])
        self.assertNotIn("conversation", request)
        self.assertNotIn("previous_response_id", request)
        self.assertEqual(["developer", "user"], [item["role"] for item in request["input"]])
        self.assertEqual("Return exactly API_PREFLIGHT_OK.\n", request["input"][1]["content"])
        result = self.result()
        self.assertEqual("passed", result["status"])
        self.assertEqual(self.usage, result["usage"])
        self.assertEqual("returned-model-id", result["model_returned"])
        self.assertFalse(result["counts_as_experiment_trial"])
        self.assertNotIn("trial", result)
        self.assertNotIn("experiment", result)
        self.assertGreaterEqual(result["wall_clock_seconds"], 0)

    def test_incomplete_response_is_not_success_even_with_sentinel(self):
        self.response.status = "incomplete"
        self.assertEqual(4, self.execute())
        self.assertEqual("failed", self.result()["status"])
        self.client.responses.create.assert_called_once()

    def test_missing_or_wrong_text_is_not_success(self):
        for output in ("", "wrong", None):
            with self.subTest(output=output):
                self.response.output_text = output
                self.assertEqual(4, self.execute())

    def test_missing_usage_or_model_is_not_success(self):
        self.response.usage = None
        self.response.model = None
        self.assertEqual(4, self.execute())
        self.assertFalse(self.result()["checks"]["usage_recorded"])
        self.assertFalse(self.result()["checks"]["model_recorded"])

    def test_unserializable_usage_is_a_recorded_error(self):
        self.usage["bad"] = object()
        self.assertEqual(4, self.execute())
        self.assertEqual("error", self.result()["status"])

    def test_api_error_is_not_retried_or_serialized_with_credentials(self):
        error = RuntimeError(f"Authorization: Bearer {self.secret}")
        error.status_code = 401
        self.client.responses.create.side_effect = error
        self.assertEqual(4, self.execute())
        self.client.responses.create.assert_called_once()
        result = self.result()
        self.assertEqual("error", result["status"])
        self.assertEqual(401, result["http_status"])
        self.assertNotIn("Authorization", json.dumps(result))

    def test_echoed_credential_is_redacted_from_response_metadata(self):
        self.response.output_text = self.secret
        self.response.model = self.secret
        self.assertEqual(4, self.execute())
        result = self.result()
        self.assertEqual("[REDACTED]", result["raw_output_text"])
        self.assertEqual("[REDACTED]", result["model_returned"])

    def test_store_true_is_rejected_before_any_request(self):
        self.config["store"] = True
        self.config_path.write_text(yaml.safe_dump(self.config), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "store"):
            self.execute()
        self.fake_sdk.OpenAI.assert_not_called()


if __name__ == "__main__":
    unittest.main()
