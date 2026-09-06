"""Offline, mechanical preservation/packet builder for one frozen run; no API client."""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime
import hashlib
import json
from pathlib import Path
import re
import statistics
import subprocess

ROOT = Path(__file__).resolve().parents[1]
RUN_ID = '20260906T015421Z-6e37faa7'
HARNESS_SHA = 'da50faff23a9b116a1caafb992db1ac69380ca84'
BASE = Path('experiments/EXP-0008')
RUN = BASE / 'results/api' / RUN_ID
ANALYSIS = BASE / 'analysis'
PACKET = ANALYSIS / 'coding-packet-v1'
SEED = 'EXP-0008-coding-packet-v1-20260906-8008'
RULES = {
    'api_key_pattern': re.compile(r'(?i)\bsk-[a-z0-9_-]{16,}'),
    'github_token': re.compile(r'\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})'),
    'bearer_value': re.compile(r'(?i)\bBearer\s+[a-z0-9_.-]{12,}'),
    'private_key': re.compile(r'-----BEGIN (?:[A-Z]+ )?PRIVATE KEY-----'),
    'url_userinfo': re.compile(r'(?i)https?://[^\s/]+:[^\s/]+@'),
    'windows_absolute_path': re.compile(r'(?i)\b[a-z]:[\\/]'),
    'secret_assignment': re.compile(r'''(?i)["']?(?:api[_-]?key|access[_-]?token|client[_-]?secret|password)["']?\s*[:=]\s*["'][A-Za-z0-9_./+-]{16,}["']'''),
}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def encode_json(value):
    return (json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False) + '\n').encode('utf-8')


def read_json(path):
    return json.loads(path.read_bytes())


def scan_bytes(data):
    """Only rule names leave this function: never matches, snippets, keys or env reads."""
    text = data.decode('utf-8', errors='replace')
    return [name for name, pattern in RULES.items() if pattern.search(text)]


def scan_files(root, paths, staged=False):
    findings = []
    for path in sorted(set(paths)):
        data = (subprocess.check_output(['git', 'show', ':' + path.as_posix()], cwd=root)
                if staged else (root / path).read_bytes())
        if path.as_posix() == 'tests/test_run_api_review.py':
            # One reviewed, pre-existing literal fixture; not a file/rule-wide exemption.
            data = data.replace(b'Bearer ' + b'unit-test-placeholder-credential"', b'Bearer [TEST-FIXTURE]"')
        findings.extend({'file': path.as_posix(), 'rule': rule} for rule in scan_bytes(data))
    return findings


def verify_hashes(root, staged=False):
    pinned = read_json(root / ANALYSIS / 'raw-artifact-sha256.json')['artifacts']
    require(len(pinned) == 16 and len({p['path'] for p in pinned}) == 16, 'Expected 16 unique raw hashes')
    for item in pinned:
        path = Path(item['path'])
        require(not path.is_absolute() and '..' not in path.parts, 'Unsafe hash path')
        data = (subprocess.check_output(['git', 'show', ':' + path.as_posix()], cwd=root)
                if staged else (root / path).read_bytes())
        require(sha(data) == item['sha256'], 'Raw artifact hash mismatch: ' + path.as_posix())
    return pinned


def seconds(start, end):
    a, b = datetime.fromisoformat(start), datetime.fromisoformat(end)
    require(a.tzinfo is not None and b.tzinfo is not None and b >= a, 'Invalid timestamp ordering')
    return (b - a).total_seconds()


def token_usage(usage):
    json.dumps(usage, allow_nan=False)
    result = {name: usage[name] for name in ('input_tokens', 'output_tokens', 'total_tokens')}
    result['cached_input_tokens'] = usage['input_tokens_details']['cached_tokens']
    result['reasoning_tokens'] = usage['output_tokens_details']['reasoning_tokens']
    # Extra provider detail is retained without implying a price/billing treatment.
    result['cache_write_tokens'] = usage['input_tokens_details'].get('cache_write_tokens')
    require(all(type(v) is int and v >= 0 for k, v in result.items()
                if k != 'cache_write_tokens' or v is not None), 'Invalid usage counts')
    require(result['total_tokens'] == result['input_tokens'] + result['output_tokens'], 'Token sum mismatch')
    require(result['cached_input_tokens'] <= result['input_tokens'] and
            result['reasoning_tokens'] <= result['output_tokens'], 'Invalid token subsets')
    return result


def validate_trial(trial, item, manifest):
    require(all(trial[k] == item[k] for k in ('condition', 'trial', 'execution_order')), 'Trial/schedule mismatch')
    expected = {'experiment': 'EXP-0008', 'run_id': RUN_ID, 'harness_git_sha': HARNESS_SHA,
                'model_requested': 'gpt-5.6-sol', 'reasoning_effort_requested': 'high',
                'service_tier': 'default', 'validity_rule': 'response-envelope-v1',
                'trial_status': 'valid', 'response_status': 'completed',
                'max_retries': 0, 'timeout_seconds': 600.0, 'client_lifetime': 'one_request'}
    require(all(trial.get(k) == v for k, v in expected.items()), 'Unexpected trial envelope')
    require(trial['valid'] is True and trial['incomplete_details'] is None and
            trial['refusal_present'] is False and trial['failure_class'] is None, 'Invalid trial')
    require(all(trial['checks'].get(k) is True for k in ('response_completed', 'no_incomplete_details',
            'model_recorded', 'usage_serializable', 'usage_recorded', 'visible_output_usable')), 'Failed validity checks')
    for name in ('model_returned', 'response_id', 'server_request_id', 'client_request_id', 'raw_output_text'):
        require(isinstance(trial.get(name), str) and bool(trial[name].strip()), 'Missing trial field: ' + name)
    payload = trial['request_payload']
    require(payload['model'] == trial['model_requested'] and payload['reasoning'] == {'effort': 'high'}
            and payload['service_tier'] == 'default' and payload['store'] is False
            and payload['tools'] == [] and payload['truncation'] == 'disabled'
            and payload['max_output_tokens'] == 12000, 'Unexpected request settings')
    require(trial['developer_sha256'] == manifest['developer_sha256'], 'Developer hash mismatch')
    require(seconds(manifest['started_at'], trial['request_started_at']) >= 0, 'Trial before run')
    seconds(trial['request_started_at'], trial['response_received_at'])
    seconds(trial['response_received_at'], trial['finished_at'])
    seconds(trial['finished_at'], manifest['completed_at'])
    require(type(trial['wall_clock_seconds']) in (int, float) and trial['wall_clock_seconds'] >= 0,
            'Invalid latency')
    return token_usage(trial['usage'])


def ui_text(source):
    # Strip only the archive wrapper, never classify, paraphrase or censor reviewer prose.
    text = source.decode('utf-8').replace('\r\n', '\n')
    matches = list(re.finditer(r'^## Raw (?:first )?response\n', text, re.MULTILINE))
    require(len(matches) == 1, 'UI raw-response boundary is missing or ambiguous')
    output = text[matches[0].end():].lstrip('\n')
    require(bool(output.strip()), 'Empty UI response')
    return output


def shuffled(corpus):
    # Hash-sort is a deterministic pseudorandom permutation, independent of Python RNG versions.
    return sorted(corpus, key=lambda row: (sha((SEED + '\0' + row['source_file']).encode()), row['source_file']))


def build(root):
    pinned = verify_hashes(root)
    raw_paths = [Path(p['path']) for p in pinned]
    ui_paths = sorted(Path('experiments/EXP-0002/results') / name for name in (
        'blind-01-anonymous-free.md', 'blind-02-gpt-5.6-high.md',
        'informed-01-anonymous-free.md', 'informed-02-gpt-5.6-high.md'))
    require(not scan_files(root, raw_paths + ui_paths), 'Artifact scan failed; do not stage')
    manifest = read_json(root / RUN / 'manifest.json')
    require(manifest['run_id'] == RUN_ID and manifest['experiment'] == 'EXP-0008'
            and manifest['harness_git_sha'] == HARNESS_SHA and manifest['status'] == 'completed', 'Wrong canonical run')
    require(all(manifest[k] == 10 for k in ('scheduled_trials', 'attempted_trials', 'valid_trials')), 'Manifest counts mismatch')
    require(manifest['max_retries'] == 0 and manifest['failure_policy'] ==
            'stop_on_first_invalid_or_error; no automatic retry or replacement', 'Unexpected retry/replacement policy')
    schedule = manifest['schedule']
    require(len(schedule) == 10 and [s['execution_order'] for s in schedule] == list(range(1, 11)), 'Bad execution order')
    require({(s['condition'], s['trial']) for s in schedule} ==
            {(c, t) for c in ('blind', 'informed') for t in range(1, 6)}, 'Schedule is not 5+5 unique trials')
    paths = [RUN / f"{s['execution_order']:02d}-{s['condition']}-trial-{s['trial']:02d}.json" for s in schedule]
    require({p.name for p in (root / RUN).iterdir()} == {'manifest.json', *(p.name for p in paths)}, 'Missing/extra raw run artifacts')
    rows, corpus, identifiers = [], [], set()
    for path, item in zip(paths, schedule):
        trial = read_json(root / path)
        usage = validate_trial(trial, item, manifest)
        for name in ('client_request_id', 'response_id', 'server_request_id'):
            require((name, trial[name]) not in identifiers, 'Repeated trial identifier')
            identifiers.add((name, trial[name]))
        output = trial['raw_output_text']
        rows.append({**item, 'source_file': path.as_posix(), 'valid': trial['valid'],
                     'latency_seconds': trial['wall_clock_seconds'], **usage,
                     'model_returned': trial['model_returned'], 'output_characters': len(output),
                     'output_utf8_bytes': len(output.encode('utf-8')), 'output_text_sha256': sha(output.encode()),
                     'raw_file_sha256': sha((root / path).read_bytes())})
        corpus.append({**item, 'source_file': path.as_posix(), 'original_artifact': path.as_posix(),
                       'configuration': 'API', 'configuration_detail': 'gpt-5.6-sol / high / Responses API',
                       'source_file_sha256': sha((root / path).read_bytes()),
                       'extraction': 'raw_output_text, exact Unicode string encoded as UTF-8', 'text': output})
    for path in ui_paths:
        data = (root / path).read_bytes()
        condition, trial_number, _ = path.name.split('-', 2)
        corpus.append({'source_file': path.as_posix(), 'original_artifact': path.as_posix(),
                       'configuration': 'ChatGPT UI', 'condition': condition, 'trial': int(trial_number),
                       'execution_order': None, 'execution_order_note': 'No cross-session execution order inferred.',
                       'configuration_detail': ('anonymous/free; backend model unobserved' if trial_number == '01'
                                                else 'GPT-5.6 High reasoning; user-reported product selection'),
                       'source_utf8_lf_sha256': sha(data.replace(b'\r\n', b'\n')),
                       'extraction': 'After unique Raw response/Raw first response heading; LF-normalized, leading separator blank lines removed',
                       'text': ui_text(data)})
    generated, mapping = {}, {}
    for n, row in enumerate(shuffled(corpus), 1):
        neutral = f'A{n:02d}'
        entry = dict(row)
        text = entry.pop('text')
        generated[PACKET / (neutral + '.md')] = text.encode('utf-8')
        mapping[neutral] = {**entry, 'packet_text_sha256': sha(text.encode('utf-8'))}
    fields = ['response_id', 'objection_proposition_id', 'normalized_underlying_criticism',
              'evidence_basis_if_present', 'materiality_if_present', 'verdict_recommendation',
              'distinct_or_restatement_of_proposition_id', 'notes']
    generated[PACKET / 'coding-template.csv'] = (','.join(fields) + '\n' +
        ''.join(neutral + ',' * (len(fields) - 1) + '\n' for neutral in mapping)).encode()
    generated[ANALYSIS / 'reveal-map.json'] = encode_json({
        'access': 'WITHHOLD from adjudicators until coding is frozen; not part of coding-packet-v1',
        'seed': SEED, 'shuffle_algorithm': 'Sort ascending SHA-256(UTF-8(seed + NUL + repository-relative source_file)); source_file tie-break',
        'neutral_id_assignment': 'A01 onward after shuffling all 14 API/UI responses together',
        'responses': mapping})
    latencies = [row['latency_seconds'] for row in rows]
    totals = {name: sum(row[name] for row in rows) for name in (
        'input_tokens', 'cached_input_tokens', 'output_tokens', 'reasoning_tokens', 'total_tokens')}
    totals['cache_write_tokens'] = (sum(row['cache_write_tokens'] for row in rows)
                                    if all(row['cache_write_tokens'] is not None for row in rows) else None)
    report = {'scope': 'Mechanical only; no reviewer-quality classification or experimental adoption decision',
              'run_id': RUN_ID, 'harness_git_sha': HARNESS_SHA, 'started_at': manifest['started_at'],
              'completed_at': manifest['completed_at'], 'duration_seconds': seconds(manifest['started_at'], manifest['completed_at']),
              'scheduled': 10, 'attempted': 10, 'valid': 10, 'invalid': 0,
              'conditions': dict(Counter(row['condition'] for row in rows)),
              'retry_policy': manifest['failure_policy'], 'max_retries': manifest['max_retries'],
              'token_totals': totals, 'latency_seconds': {'sum': sum(latencies), 'mean': statistics.mean(latencies),
                  'median': statistics.median(latencies), 'minimum': min(latencies), 'maximum': max(latencies)},
              'model_returned_distribution': dict(Counter(row['model_returned'] for row in rows)),
              'output_totals': {name: sum(row[name] for row in rows) for name in ('output_characters', 'output_utf8_bytes')},
              'cost': {'status': 'pending', 'estimated_usd': None,
                       'reason': 'No adequate pinned model/date price table exists in repository; config pricing is informational_only with no rates.',
                       'pricing_metadata_path': (BASE / 'config.yaml').as_posix(),
                       'scope': 'Trial usage only; preflight and private diagnostic usage excluded.'},
              'trials': rows, 'raw_artifact_hashes': pinned,
              'historical_ui_outputs_included': len(ui_paths), 'coding_responses': len(corpus)}
    generated[ANALYSIS / 'mechanical-summary.json'] = encode_json(report)
    return generated, report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='Create missing derived files only; refuse to overwrite differing files')
    parser.add_argument('--staged', action='store_true', help='Also verify staged raw bytes and scan every staged file')
    parser.add_argument('--scan-worktree', action='store_true', help='Scan all nonignored tracked/untracked files before staging')
    args = parser.parse_args()
    generated, report = build(ROOT)
    require(not any(scan_bytes(data) for data in generated.values()), 'Derived artifact scan failed')
    if args.scan_worktree:
        paths = [Path(p) for p in subprocess.check_output(
            ['git', 'ls-files', '--cached', '--others', '--exclude-standard', '-z'], cwd=ROOT).decode().split('\0')
                 if p and (ROOT / p).is_file()]
        findings = scan_files(ROOT, paths)
        require(not findings, 'Worktree scan failed: ' + json.dumps(findings))
        print(f'Nonignored worktree secret/path scan: {len(set(paths))} files, zero pattern findings.')
    # Check every existing target before any creation. Never open raw inputs for writing.
    for path, data in generated.items():
        if (ROOT / path).exists():
            require((ROOT / path).read_bytes() == data, 'Derived file differs: ' + path.as_posix())
        elif not args.write:
            raise ValueError('Missing derived file: ' + path.as_posix())
    if args.write:
        for path, data in generated.items():
            if not (ROOT / path).exists():
                (ROOT / path).parent.mkdir(parents=True, exist_ok=True)
                with (ROOT / path).open('xb') as stream:
                    stream.write(data)
    if args.staged:
        verify_hashes(ROOT, staged=True)
        paths = [Path(p) for p in subprocess.check_output(
            ['git', 'diff', '--cached', '--name-only', '--diff-filter=ACM', '-z'], cwd=ROOT).decode().split('\0') if p]
        findings = scan_files(ROOT, paths, staged=True)
        require(not findings, 'Staged scan failed: ' + json.dumps(findings))
        print(f'Staged secret/path scan: {len(paths)} files, zero pattern findings. All 16 staged raw hashes match.')
    print(json.dumps({key: report[key] for key in ('run_id', 'valid', 'invalid', 'duration_seconds',
                      'token_totals', 'latency_seconds', 'output_totals', 'historical_ui_outputs_included')}, indent=2))
    print('Raw hashes, schedule/envelopes, derived artifacts and source/derived secret scans: PASS. No network used.')


if __name__ == '__main__':
    main()
