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


class SafeErrorTests(unittest.TestCase):
    def test_parsed_fields_are_captured_without_accessing_raw_error_content(self):
        class ParsedError(Exception):
            def __str__(self):
                raise AssertionError("Raw exception text must never be inspected")

            def __getattribute__(self, name):
                if name in {"message", "body", "headers", "response", "request", "args"}:
                    raise AssertionError("Forbidden raw error attribute: " + name)
                return super().__getattribute__(name)

        exc = ParsedError("Authorization: Bearer unit-test-placeholder-credential")
        exc.status_code = 400
        exc.request_id = "req_safe_123"
        exc.code = "unsupported_value"
        exc.param = "reasoning.effort"
        exc.type = "invalid_request_error"
        record = harness.safe_error(exc, "unit-test-placeholder-credential")
        self.assertEqual("ParsedError", record["error_type"])
        self.assertEqual(400, record["http_status"])
        self.assertEqual("req_safe_123", record["server_request_id"])
        self.assertEqual("unsupported_value", record["api_error_code"])
        self.assertEqual("reasoning.effort", record["api_error_param"])
        self.assertEqual("invalid_request_error", record["api_error_type"])
        self.assertNotIn("Authorization", json.dumps(record))

    def test_scalar_bounds_character_allowlist_and_credential_rejection(self):
        secret = "unit-test-placeholder-credential"
        class NoStringification:
            def __str__(self):
                raise AssertionError("Non-string scalar must not be stringified")

        accepted = ["reasoning.effort", "input[0].content[1].type", "a-b_c.9", "x" * 128]
        rejected = [None, 1, True, [], {}, NoStringification(), "", "x" * 129,
                    "two words", "bad\n", "bad\r", "bad\x00", "caf\u00e9", "a/b", '"body"',
                    secret, "prefix." + secret + ".suffix"]
        for value in accepted + rejected:
            with self.subTest(value_type=type(value).__name__):
                exc = RuntimeError(secret)
                exc.code = exc.param = exc.type = value
                record = harness.safe_error(exc, secret)
                for field in ("api_error_code", "api_error_param", "api_error_type"):
                    self.assertEqual(value if value in accepted else None, record[field])
                self.assertNotIn(secret, json.dumps(record))

    def test_absent_parsed_fields_are_null(self):
        record = harness.safe_error(RuntimeError("omitted"), "placeholder")
        for field in ("api_error_code", "api_error_param", "api_error_type"):
            self.assertIsNone(record[field])


class HarnessFixture(unittest.TestCase):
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


class PreflightTests(HarnessFixture):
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
        record = json.loads(text)
        self.assertEqual(self.config["service_tier"], record["service_tier"])
        self.assertEqual(record["service_tier"], record["request_payload"]["service_tier"])
        return record

    def test_preflight_preview_needs_neither_key_sdk_nor_experiment_stimuli(self):
        self.assertEqual(0, self.execute(dry_run=True, key_present=False))
        self.fake_sdk.OpenAI.assert_not_called()
        self.assertFalse((self.root / harness.PREFLIGHT_RESULTS).exists())
        preview = json.loads(self.console.getvalue())
        self.assertFalse(preview["counts_as_experiment_trial"])
        self.assertNotIn("schedule", preview)
        self.assertEqual("default", preview["service_tier"])
        self.assertEqual("default", preview["request_payload"]["service_tier"])

    def test_missing_key_refuses_request(self):
        self.assertEqual(2, self.execute(key_present=False))
        self.fake_sdk.OpenAI.assert_not_called()
        self.assertFalse((self.root / harness.PREFLIGHT_RESULTS).exists())

    def test_one_request_preserves_settings_and_records_separate_metadata(self):
        self.assertEqual(0, self.execute())
        self.fake_sdk.OpenAI.assert_called_once_with(api_key=self.secret, max_retries=0, timeout=600.0)
        self.client.responses.create.assert_called_once()
        self.client.models.retrieve.assert_not_called()
        request = self.client.responses.create.call_args.kwargs
        self.assertEqual(self.config["model"], request["model"])
        self.assertEqual({"effort": "high"}, request["reasoning"])
        self.assertEqual("default", request["service_tier"])
        self.assertEqual([], request["tools"])
        self.assertIs(False, request["store"])
        self.assertEqual("disabled", request["truncation"])
        self.assertEqual(2048, request["max_output_tokens"])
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

    def test_service_tier_is_read_from_config_for_preflight(self):
        # An alternate value only in the offline fixture detects hardcoded defaults.
        self.config["service_tier"] = "flex"
        self.config_path.write_text(yaml.safe_dump(self.config), encoding="utf-8")
        self.assertEqual(0, self.execute(dry_run=True, key_present=False))
        preview = json.loads(self.console.getvalue())
        self.assertEqual("flex", preview["service_tier"])
        self.assertEqual("flex", preview["request_payload"]["service_tier"])
        self.assertEqual(0, self.execute())
        self.assertEqual("flex", self.client.responses.create.call_args.kwargs["service_tier"])
        self.assertEqual("flex", self.result()["service_tier"])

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

    def test_unserializable_usage_is_a_recorded_failure(self):
        self.usage["bad"] = object()
        self.assertEqual(4, self.execute())
        self.assertEqual("failed", self.result()["status"])
        self.assertFalse(self.result()["checks"]["usage_serializable"])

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

    def test_parsed_api_error_fields_are_saved_in_preflight_record(self):
        exc = RuntimeError(f"Authorization: Bearer {self.secret}")
        exc.status_code = 400
        exc.request_id = "req_preflight_safe"
        exc.code = "unsupported_value"
        exc.param = "reasoning.effort"
        exc.type = "invalid_request_error"
        self.client.responses.create.side_effect = exc
        self.assertEqual(4, self.execute())
        self.client.responses.create.assert_called_once()
        result = self.result()
        self.assertEqual("unsupported_value", result["api_error_code"])
        self.assertEqual("reasoning.effort", result["api_error_param"])
        self.assertEqual("invalid_request_error", result["api_error_type"])
        self.assertEqual(400, result["http_status"])
        self.assertEqual("req_preflight_safe", result["server_request_id"])
        self.assertEqual("error", result["status"])

    def test_store_true_is_rejected_before_any_request(self):
        self.config["store"] = True
        self.config_path.write_text(yaml.safe_dump(self.config), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "store"):
            self.execute()
        self.fake_sdk.OpenAI.assert_not_called()


    def test_budget_exhaustion_is_distinct_from_compatibility_failure(self):
        self.response.status = "incomplete"
        self.response.incomplete_details = SimpleNamespace(reason="max_output_tokens")
        self.assertEqual(4, self.execute())
        result = self.result()
        self.assertEqual("output_budget_exhausted", result["failure_class"])
        self.assertEqual({"reason": "max_output_tokens"}, result["incomplete_details"])
        self.client.responses.create.assert_called_once()


class ExperimentTests(HarnessFixture):
    def setUp(self):
        super().setUp()
        for field, content in (("blind_stimulus_path", "Frozen blind review packet\n"),
                               ("informed_appendix_path", "Frozen informed appendix\n")):
            path = self.root / self.config[field]
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
        self.response.output_text = "A usable reviewer observation."

    def execute(self, dry_run=False, key_present=True):
        self.console = io.StringIO()
        results_root = self.root / self.config["results_root"]
        before = set(results_root.glob("*"))
        with (
            patch.object(harness, "__file__", str(self.root / "tools/run_api_review.py")),
            patch.object(harness, "git_sha", return_value="test-commit"),
            patch.object(harness.importlib.metadata, "version", return_value="3.8.0"),
            patch.dict("os.environ", {"OPENAI_API_KEY": self.secret} if key_present else {}, clear=True),
            patch.dict("sys.modules", {"openai": self.fake_sdk}),
            patch("socket.socket", side_effect=AssertionError("Network forbidden in unit tests")),
            contextlib.redirect_stdout(self.console), contextlib.redirect_stderr(self.console),
        ):
            code = harness.run(self.config_path, dry_run, None)
        self.assertFalse((self.root / harness.PREFLIGHT_RESULTS).exists())
        self.assertNotIn(self.secret, self.console.getvalue())
        new_dirs = set(results_root.glob("*")) - before
        self.run_dir = next(iter(new_dirs)) if new_dirs else None
        self.assertLessEqual(len(new_dirs), 1)
        if self.run_dir:
            for path in self.run_dir.glob("*.json"):
                self.assertNotIn(self.secret, path.read_text(encoding="utf-8"))
        return code

    def records(self):
        manifest = json.loads((self.run_dir / "manifest.json").read_text(encoding="utf-8"))
        trials = [json.loads(p.read_text(encoding="utf-8")) for p in sorted(self.run_dir.glob("*.json"))
                  if p.name != "manifest.json"]
        self.assertEqual(self.config["service_tier"], manifest["service_tier"])
        for record in trials:
            self.assertEqual(manifest["service_tier"], record["service_tier"])
            self.assertEqual(record["service_tier"], record["request_payload"]["service_tier"])
        return manifest, trials

    def test_ten_trials_use_shared_client_policy_and_only_scheduled_requests(self):
        self.assertEqual(0, self.execute())
        self.assertEqual(10, self.fake_sdk.OpenAI.call_count)
        for call in self.fake_sdk.OpenAI.call_args_list:
            self.assertEqual({"api_key": self.secret, "max_retries": 0, "timeout": 600.0}, call.kwargs)
        self.assertEqual(10, self.client.responses.create.call_count)
        self.client.models.retrieve.assert_not_called()
        self.assertEqual({"responses"}, {call[0].split(".")[0] for call in self.client.method_calls})
        manifest, trials = self.records()
        self.assertEqual("completed", manifest["status"])
        self.assertEqual(10, manifest["attempted_trials"])
        self.assertEqual(10, manifest["valid_trials"])
        self.assertEqual(10, len(trials))
        self.assertEqual(10, len({r["client_request_id"] for r in trials}))
        for item, record, call in zip(manifest["schedule"], trials, self.client.responses.create.call_args_list):
            self.assertEqual(item["condition"], record["condition"])
            self.assertEqual(item["trial"], record["trial"])
            self.assertEqual("valid", record["trial_status"])
            self.assertTrue(record["valid"])
            self.assertEqual("completed", record["response_status"])
            self.assertIsNone(record["incomplete_details"])
            self.assertEqual(self.usage, record["usage"])
            self.assertEqual("2026-09-05", record["pricing"]["source_date"])
            self.assertEqual("returned-model-id", record["model_returned"])
            self.assertEqual("req_fake", record["server_request_id"])
            for key, value in harness.client_policy().items():
                self.assertEqual(value, manifest[key])
                self.assertEqual(value, record[key])
            request = call.kwargs
            self.assertEqual(self.config["model"], request["model"])
            self.assertEqual({"effort": "high"}, request["reasoning"])
            self.assertEqual("default", request["service_tier"])
            self.assertEqual(12000, request["max_output_tokens"])
            self.assertEqual([], request["tools"])
            self.assertIs(False, request["store"])
            self.assertEqual("disabled", request["truncation"])
            self.assertNotIn("previous_response_id", request)
            self.assertNotIn("conversation", request)
            self.assertNotIn("API_PREFLIGHT_OK", json.dumps(request))
            self.assertEqual(item["condition"] == "informed", "Frozen informed appendix" in request["input"][1]["content"])

    def test_raw_credential_exception_is_never_read_serialized_or_retried(self):
        class CredentialError(Exception):
            def __str__(self):
                raise AssertionError("Raw exception text must never be inspected")

            @property
            def body(self):
                raise AssertionError("Raw body must never be inspected")

            @property
            def headers(self):
                raise AssertionError("Headers must never be inspected")

            @property
            def message(self):
                raise AssertionError("Raw message must never be inspected")

            @property
            def response(self):
                raise AssertionError("Raw HTTP response must never be inspected")

        exc = CredentialError(f"Authorization: Bearer {self.secret}")
        exc.status_code = 401
        exc.request_id = "req_safe_123"
        exc.code = "invalid_api_key"
        exc.param = "prefix." + self.secret
        exc.type = {"credential": self.secret}
        self.client.responses.create.side_effect = exc
        self.assertEqual(4, self.execute())
        self.client.responses.create.assert_called_once()
        manifest, trials = self.records()
        self.assertEqual(1, len(trials))
        self.assertEqual("error", trials[0]["trial_status"])
        self.assertFalse(trials[0]["valid"])
        self.assertEqual("CredentialError", trials[0]["error_type"])
        self.assertEqual(401, trials[0]["http_status"])
        self.assertEqual("req_safe_123", trials[0]["server_request_id"])
        self.assertEqual("invalid_api_key", trials[0]["api_error_code"])
        self.assertIsNone(trials[0]["api_error_param"])
        self.assertIsNone(trials[0]["api_error_type"])
        self.assertEqual("stopped_on_failed_trial", manifest["status"])
        self.assertEqual(0, manifest["valid_trials"])
        self.assertNotIn("completed_at", manifest)
        self.assertNotIn("Authorization", json.dumps(trials))

    def test_service_tier_is_read_from_config_for_experiment(self):
        # Only the temporary test config changes; no real SDK or network is used.
        self.config["service_tier"] = "flex"
        self.config_path.write_text(yaml.safe_dump(self.config), encoding="utf-8")
        self.assertEqual(0, self.execute(dry_run=True, key_present=False))
        self.assertEqual("flex", json.loads(self.console.getvalue())["service_tier"])
        self.assertEqual(0, self.execute())
        for call in self.client.responses.create.call_args_list:
            self.assertEqual("flex", call.kwargs["service_tier"])
        manifest, trials = self.records()
        self.assertEqual("flex", manifest["service_tier"])
        self.assertEqual(10, len(trials))

    def test_budget_exhaustion_after_valid_trial_stops_without_replacement(self):
        incomplete = SimpleNamespace(**vars(self.response))
        incomplete.status = "incomplete"
        incomplete.incomplete_details = SimpleNamespace(reason="max_output_tokens")
        self.client.responses.create.side_effect = [self.response, incomplete]
        self.assertEqual(4, self.execute())
        self.assertEqual(2, self.client.responses.create.call_count)
        manifest, trials = self.records()
        self.assertEqual(10, manifest["scheduled_trials"])
        self.assertEqual(2, manifest["attempted_trials"])
        self.assertEqual(1, manifest["valid_trials"])
        self.assertEqual(2, manifest["failed_execution_order"])
        self.assertEqual("invalid", trials[1]["trial_status"])
        self.assertEqual("output_budget_exhausted", trials[1]["failure_class"])
        self.assertEqual({"reason": "max_output_tokens"}, trials[1]["incomplete_details"])
        self.assertEqual(self.usage, trials[1]["usage"])

    def test_invalid_response_fields_fail_even_when_sdk_returns_successfully(self):
        cases = [
            {"status": "failed"}, {"status": "in_progress"}, {"model": " "},
            {"model": None}, {"output_text": "\n\t "}, {"output_text": None},
            {"usage": None}, {"usage": {"input_tokens": -1, "output_tokens": 1, "total_tokens": 0}},
            {"usage": {"input_tokens": True, "output_tokens": 1, "total_tokens": 2}},
            {"usage": {"input_tokens": 1, "output_tokens": 1, "total_tokens": 2, "bad": object()}},
            {"usage": {"input_tokens": 1, "output_tokens": 1, "total_tokens": 2, "bad": float("nan")}},
            {"incomplete_details": {"reason": "content_filter"}},
            {"output": [{"content": [{"type": "refusal"}]}]},
        ]
        for fields in cases:
            with self.subTest(fields=list(fields)):
                self.client.responses.create.reset_mock()
                self.client.responses.create.return_value = SimpleNamespace(**(vars(self.response) | fields))
                self.assertEqual(4, self.execute())
                self.client.responses.create.assert_called_once()
                manifest, trials = self.records()
                self.assertEqual("invalid", trials[0]["trial_status"])
                self.assertEqual("invalid_response", trials[0]["failure_class"])
                self.assertEqual(0, manifest["valid_trials"])

    def test_credential_echo_in_response_metadata_is_redacted(self):
        self.response.output_text = "A review containing " + self.secret
        self.response._request_id = "req_" + self.secret
        self.usage["extra"] = (self.secret,)
        self.assertEqual(0, self.execute())
        _, trials = self.records()
        self.assertIn("[REDACTED]", trials[0]["raw_output_text"])
        self.assertIsNone(trials[0]["server_request_id"])
        self.assertEqual(["[REDACTED]"], trials[0]["usage"]["extra"])

    def test_unsafe_error_request_identifier_is_omitted(self):
        exc = RuntimeError(self.secret)
        exc.request_id = "req_" + self.secret
        self.client.responses.create.side_effect = exc
        self.assertEqual(4, self.execute())
        _, trials = self.records()
        self.assertIsNone(trials[0]["server_request_id"])

    def test_dry_run_records_policy_without_key_or_client(self):
        self.assertEqual(0, self.execute(dry_run=True, key_present=False))
        self.fake_sdk.OpenAI.assert_not_called()
        self.assertIsNone(self.run_dir)
        plan = json.loads(self.console.getvalue())
        self.assertEqual(0, plan["max_retries"])
        self.assertEqual(600.0, plan["timeout_seconds"])
        self.assertEqual("default", plan["service_tier"])

    def test_missing_key_refuses_all_trial_requests(self):
        self.assertEqual(2, self.execute(key_present=False))
        self.fake_sdk.OpenAI.assert_not_called()
        self.assertIsNone(self.run_dir)


if __name__ == "__main__":
    unittest.main()
