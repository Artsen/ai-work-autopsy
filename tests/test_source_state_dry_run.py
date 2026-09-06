"""Offline audit reproducibility and no-promotion/no-write regression checks."""
import copy
import json
from pathlib import Path
import unittest
from unittest.mock import patch

from tools.research_integrity import extract_yaml
from tools.source_state_dry_run import ROOT, REPORT, ENUMS, build_report, map_source, pointer, render_markdown


class SourceStateDryRunTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = build_report()
        cls.rows = {r['id']: r for r in cls.report['records']}
        cls.frozen = json.loads((ROOT / (REPORT + '.json')).read_text(encoding='utf-8'))
        cls.frozen_rows = {r['id']: r for r in cls.frozen['records']}

    def test_original_77_source_counts_remain_frozen(self):
        self.assertEqual(self.frozen['source_count'], 77)
        self.assertEqual(len(self.frozen_rows), 77)
        self.assertEqual(self.frozen['legacy_status_counts'], {'candidate': 49, 'canonical': 22, 'reviewed': 6})
        self.assertEqual(self.frozen['unresolved_counts'], {'review_status': 29, 'version_status': 25, 'artifact_status': 30, 'publication_status': 30, 'rights_status': 30})
        for dim, counts in self.frozen['counts'].items():
            self.assertEqual(set(counts), set(ENUMS[dim]) | {'UNRESOLVED'})
            self.assertEqual(sum(counts.values()), 77)
        # New legitimate sources may be added after this historical audit; that must not rewrite its sample size.
        self.assertGreaterEqual(self.report['source_count'], self.frozen['source_count'])
        self.assertTrue(set(self.frozen_rows).issubset(self.rows))

    def test_historical_report_is_a_frozen_self_consistent_receipt(self):
        """Later policy/tooling and source additions must not rewrite the completed V1 audit."""
        json_path = ROOT / (REPORT + '.json')
        md_path = ROOT / (REPORT + '.md')
        committed_text = json_path.read_text(encoding='utf-8')
        committed = json.loads(committed_text)

        self.assertEqual(committed['schema'], 'dec-0007-read-only-audit-v1')
        self.assertEqual(committed['baseline_commit'], 'ef51b48c384c51a801c244e7d66feef4a3c544ac')
        self.assertEqual(committed_text, json.dumps(committed, ensure_ascii=False, indent=2) + '\n')
        self.assertEqual(md_path.read_text(encoding='utf-8'), render_markdown(committed))
        self.assertIn('decisions/DEC-0007-separate-source-state-dimensions.md', committed['input_sha256_lf_utf8'])

    def test_live_receipts_resolve_to_exact_current_metadata(self):
        cache = {}
        for row in self.report['records']:
            receipts = list(row['preserve_without_lifecycle_conversion'])
            for mapping in row['dimensions'].values():
                self.assertTrue(mapping['evidence'])
                self.assertTrue(mapping['basis'])
                receipts += mapping['evidence']
            for receipt in receipts:
                file = receipt['file']
                if file not in cache:
                    cache[file] = json.loads((ROOT / file).read_text(encoding='utf-8')) if file.endswith('.json') else extract_yaml(ROOT / file)
                self.assertEqual(receipt['value'], pointer(cache[file], receipt['pointer']))

    def test_live_dry_run_never_writes_or_connects(self):
        with patch.object(Path, 'write_text', side_effect=AssertionError('write')), \
             patch.object(Path, 'write_bytes', side_effect=AssertionError('write')), \
             patch('socket.socket.connect', side_effect=AssertionError('network')):
            self.assertEqual(build_report(), self.report)

    def test_review_is_scoped_to_recorded_evds_not_legacy_or_independence(self):
        self.assertEqual(self.rows['dr-0002-sodamem-paper']['dimensions']['review_status']['proposed'], 'reviewed')
        self.assertEqual(self.rows['dr-0002-sodamem-paper']['evidence_ids'], ['EVD-0055', 'EVD-0056', 'EVD-0057', 'EVD-0099'])
        self.assertEqual(self.rows['dr-0002-agent-tracing-repo']['dimensions']['review_status']['proposed'], 'extracted')
        self.assertEqual(self.rows['anthropic-ai-fluency-summary']['dimensions']['review_status']['proposed'], 'extracted')
        self.assertEqual(self.rows['dellacqua-2026-jagged-frontier']['dimensions']['review_status']['proposed'], 'UNRESOLVED')

    def test_broken_or_nonpass_review_cannot_promote_source(self):
        source = extract_yaml(ROOT / 'research/sources/dr-0002-sodamem-paper.md')
        evd = extract_yaml(ROOT / 'research/evidence/EVD-0055-dr-0002-sodamem-paper.md')
        for field, value in [('source_fingerprint', 'not-the-artifact'), ('status', 'disputed')]:
            changed = copy.deepcopy(evd)
            changed[field] = value
            out = map_source('source.md', source, [('evd.md', changed)])
            self.assertEqual(out['dimensions']['review_status']['proposed'], 'UNRESOLVED')
        changed = copy.deepcopy(evd)
        changed['reviews'][0]['result'] = 'revise'
        self.assertEqual(map_source('source.md', source, [('evd.md', changed)])['dimensions']['review_status']['proposed'], 'UNRESOLVED')

    def test_url_hash_and_legacy_status_alone_are_not_state_receipts(self):
        s = {'id': 'synthetic', 'status': 'canonical', 'type': 'empirical-study',
             'provenance': {'canonical_url': 'https://arxiv.org/abs/1234.56789', 'sha256': 'a' * 64, 'license': 'CC BY 4.0'}}
        result = map_source('synthetic.md', s, [])
        for dimension in ENUMS:
            self.assertEqual(result['dimensions'][dimension]['proposed'], 'UNRESOLVED')

    def test_version_and_publication_do_not_imply_retention_or_rights(self):
        r = self.rows['chao-2026-stale']['dimensions']
        self.assertEqual(r['version_status']['proposed'], 'pinned')
        self.assertEqual(r['publication_status']['proposed'], 'preprint')
        self.assertEqual(r['artifact_status']['proposed'], 'UNRESOLVED')
        self.assertEqual(r['rights_status']['proposed'], 'UNRESOLVED')

    def test_mutable_snapshot_retired_version_and_composite_targets(self):
        self.assertEqual(self.rows['dr-0002-mlflow-tracking']['dimensions']['version_status']['proposed'], 'mutable')
        self.assertEqual(self.rows['dr-0002-slsa']['dimensions']['version_status']['proposed'], 'pinned')
        for sid in ['dr-0002-cito', 'dr-0002-swhid', 'dr-0002-openlineage']:
            self.assertEqual(self.rows[sid]['dimensions']['version_status']['proposed'], 'UNRESOLVED')

    def test_external_alternatives_do_not_select_reviewed_artifact(self):
        for sid in ['cui-2026-high-skilled-work', 'walczak-2026-unit-test-generation']:
            for dimension in ['artifact_status', 'publication_status', 'version_status']:
                self.assertEqual(self.rows[sid]['dimensions'][dimension]['proposed'], 'UNRESOLVED')

    def test_dr0002_rights_full_blocks_and_corrections_preserved(self):
        for sid, row in self.rows.items():
            if not sid.startswith('dr-0002-'):
                continue
            source = extract_yaml(ROOT / row['file'])
            rights = row['dimensions']['rights_status']
            self.assertEqual(rights['proposed'], source['redistribution']['classification'])
            self.assertEqual(rights['evidence'][0]['value'], source['redistribution'])
            history = next(r for r in row['preserve_without_lifecycle_conversion'] if r['pointer'] == '/reviewed_object/historical_dr_exact_artifact_match')
            self.assertTrue(history['value'].startswith('unresolved:'))
            if source['citation_correction']:
                correction = next(r for r in row['preserve_without_lifecycle_conversion'] if r['pointer'] == '/citation_correction')
                self.assertEqual(correction['value'], source['citation_correction'])
                for artifact in correction['value']['mismatch_pdf_evidence']:
                    self.assertNotIn(artifact['sha256'], source['reviewed_object']['reviewed_representation_sha256'])

    def test_original_ambiguity_and_migration_target_list_remain_frozen(self):
        self.assertEqual(len(self.frozen['ambiguous_records']), 49)
        self.assertEqual(self.frozen['fully_resolved_sources'], 28)
        self.assertEqual({r['id'] for r in self.frozen['ambiguous_records']}, {r['id'] for r in self.frozen['records'] if r['unresolved_dimensions']})
        for file in self.frozen['later_migration_files']:
            self.assertTrue((ROOT / file).is_file())
        self.assertNotIn('decisions/DEC-0007-separate-source-state-dimensions.md', self.frozen['later_migration_files'])


if __name__ == '__main__':
    unittest.main()
