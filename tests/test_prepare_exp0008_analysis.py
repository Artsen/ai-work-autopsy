"""Offline preservation and normalization invariants, not semantic adjudication."""
import contextlib
import copy
import json
import unittest
from unittest.mock import patch

from tools import prepare_exp0008_analysis as prep


class PostRunTests(unittest.TestCase):
    def setUp(self):
        self.stack = contextlib.ExitStack()
        self.addCleanup(self.stack.close)
        for name in ('socket.socket.connect', 'socket.socket.connect_ex', 'socket.create_connection', 'socket.getaddrinfo'):
            self.stack.enter_context(patch(name, side_effect=AssertionError('No network authorized')))

    def test_frozen_raw_bytes_and_generated_artifacts_match(self):
        before = prep.verify_hashes(prep.ROOT)
        generated, report = prep.build(prep.ROOT)
        for path, data in generated.items():
            self.assertEqual(data, (prep.ROOT / path).read_bytes(), path.as_posix())
        self.assertEqual(before, prep.verify_hashes(prep.ROOT))
        self.assertEqual(10, report['valid'])
        self.assertEqual(0, report['invalid'])
        self.assertEqual(36323, report['token_totals']['total_tokens'])
        self.assertEqual(4, report['historical_ui_outputs_included'])
        self.assertEqual('pending', report['cost']['status'])

    def test_packet_exact_text_and_map_separation(self):
        generated, _ = prep.build(prep.ROOT)
        reveal = json.loads(generated[prep.ANALYSIS / 'reveal-map.json'])
        self.assertEqual(14, len(reveal['responses']))
        self.assertNotIn(prep.PACKET / 'reveal-map.json', generated)
        for neutral, item in reveal['responses'].items():
            self.assertRegex(neutral, r'^A\d{2}$')
            packet = generated[prep.PACKET / (neutral + '.md')]
            source = (prep.ROOT / item['source_file']).read_bytes()
            expected = (json.loads(source)['raw_output_text'] if item['configuration'] == 'API'
                        else prep.ui_text(source))
            self.assertEqual(expected.encode(), packet)
            self.assertEqual(item['packet_text_sha256'], prep.sha(packet))
            for wrapper in ('## Condition metadata', '## Raw response', '## Raw first response', 'harness_git_sha', 'request_payload'):
                self.assertNotIn(wrapper, packet.decode())

    def test_shuffle_is_deterministic_and_input_order_independent(self):
        corpus = [{'source_file': str(n)} for n in range(14)]
        self.assertEqual(prep.shuffled(corpus), prep.shuffled(list(reversed(corpus))))
        self.assertNotEqual(corpus, prep.shuffled(corpus))

    def test_blank_template_has_only_neutral_identifiers_filled(self):
        generated, _ = prep.build(prep.ROOT)
        lines = generated[prep.PACKET / 'coding-template.csv'].decode().splitlines()
        self.assertEqual(15, len(lines))
        self.assertEqual(8, len(lines[0].split(',')))
        for row in lines[1:]:
            self.assertEqual([''] * 7, row.split(',')[1:])

    def test_ui_extraction_is_boundary_only_and_fails_closed(self):
        self.assertEqual('Visible\n', prep.ui_text(b'condition: informed\r\n## Raw response\r\n\r\nVisible\r\n'))
        for bad in (b'No boundary', b'## Raw response\n\n', b'## Raw response\nA\n## Raw first response\nB'):
            with self.assertRaises(ValueError):
                prep.ui_text(bad)

    def test_validity_and_provenance_fail_closed(self):
        manifest = prep.read_json(prep.ROOT / prep.RUN / 'manifest.json')
        trial = prep.read_json(prep.ROOT / prep.RUN / '01-blind-trial-01.json')
        for field, value in (('valid', False), ('run_id', 'wrong'), ('harness_git_sha', 'wrong'),
                             ('response_id', None), ('server_request_id', ''), ('service_tier', 'auto'),
                             ('reasoning_effort_requested', 'low'), ('model_requested', 'other'),
                             ('response_status', 'incomplete'), ('max_retries', 2), ('condition', 'informed')):
            altered = copy.deepcopy(trial)
            altered[field] = value
            with self.subTest(field=field), self.assertRaises(ValueError):
                prep.validate_trial(altered, manifest['schedule'][0], manifest)

    def test_usage_subsets_are_not_double_counted(self):
        result = prep.token_usage({'input_tokens': 100, 'input_tokens_details': {'cached_tokens': 40},
                                  'output_tokens': 50, 'output_tokens_details': {'reasoning_tokens': 20}, 'total_tokens': 150})
        self.assertEqual(150, result['total_tokens'])
        self.assertIsNone(result['cache_write_tokens'])
        with self.assertRaises(ValueError):
            prep.token_usage({'input_tokens': 100, 'input_tokens_details': {'cached_tokens': 101},
                              'output_tokens': 50, 'output_tokens_details': {'reasoning_tokens': 20}, 'total_tokens': 150})

    def test_scan_reports_rule_names_never_secret_values(self):
        fake = 'sk-' + 'placeholder_' * 4
        examples = [fake, 'Bearer ' + 'placeholder' * 4,
                    'https://' + 'username:password' + '@proxy.example', 'Z:' + '\\private\\file',
                    'api_key="' + 'placeholder' * 4 + '"']
        for value in examples:
            found = prep.scan_bytes(value.encode())
            self.assertTrue(found)
            self.assertNotIn(value, json.dumps(found))
        self.assertEqual([], prep.scan_bytes(b'https://api.openai.com/v1/ model_requested OPENAI_API_KEY environment variable'))


if __name__ == '__main__':
    unittest.main()
