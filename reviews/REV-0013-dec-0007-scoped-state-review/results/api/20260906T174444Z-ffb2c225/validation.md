# REV-0013 authorized replacement-run validation

Date: 2026-09-06. Run: `20260906T174444Z-ffb2c225`.
Execution/harness commit: `be3d2200459262ecb4ee220b5345e50c2eedb2a3`.
Branch: `feat/source-state-v2`; existing draft PR #19.

## Authorization and execution

Executed `tools/run_api_review.py` once with
`reviews/REV-0013-dec-0007-scoped-state-review/config-v2.yaml`, following
`replacement-run-protocol-v2.md`. No model override, live preflight, extra diagnostic
request, or retry was performed. The original `config.yaml` was not executed.

The original run `20260906T172604Z-5bffa075` remains invalid output-budget-exhausted
execution provenance, byte-for-byte unchanged. It contributes no verdict, objection,
convergence assessment, reviewer vote, or independent evidence to this replacement.

The v2 request differs only in its authorized output ceiling, 24,000 rather than
10,000 tokens. Its informational pricing note also records that authorization;
that note is not part of the API request. Developer message, blind stimulus,
informed appendix, random seed and all other request settings are unchanged.

Actual settings: `gpt-5.6-sol`, reasoning effort `high`, service tier `default`,
`store: false`, truncation `disabled`, `tools: []`, maximum output tokens `24000`,
SDK `3.8.0`, `max_retries: 0`, timeout `600.0` seconds, one fresh client per request.
Application-level execution was stateless: no conversation object or previous
response identifier. This does not assert absence of provider/model-level context.

The frozen seed scheduled informed first and blind second. Both requests completed
and satisfied `response-envelope-v1`: completed response, no incomplete details,
returned model recorded, serializable nonnegative token usage and usable visible
output without refusal. Returned model was `gpt-5.6-sol` in both cases.

| Order | Condition | Trial | Validity | Reported verdict | Input tokens | Output tokens | Reasoning tokens within output |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | informed | 1 | valid / completed | REVISE | 3094 | 7858 | 6126 |
| 2 | blind | 1 | valid / completed | REVISE | 2450 | 7945 | 6136 |

Manifest: completed; two scheduled, two attempted, two valid trials. Each call has
distinct client/response identifiers. Completed at `2026-09-06T17:49:58.741297+00:00`.
These are provenance-distinct same-model observations, not independent evidence.
Verdicts are transcribed from the completed outputs, not operator adjudications.

## Preservation and offline verification

Exact harness-written JSON bytes are preserved, including Windows line endings.
Staging uses a command-local `core.autocrlf=false` override; no repository settings,
attributes, payloads or result metadata were rewritten.

| Raw artifact | SHA-256 |
| --- | --- |
| `01-informed-trial-01.json` | `06c227491c6577a5edb25cd6ec0facfc2756aeb44d90fb7ded818f02e8fb6bf5` |
| `02-blind-trial-01.json` | `512082a53a782d320ada23c30453dce323b95465d6c4df789e2fbc00e43d425c` |
| `manifest.json` | `6619753c5d2cdafd1206048c27c8da1ffb609439e5e794d319f2416a44811ce4` |

- Reconstructed each request from committed v2 config and exact prompt files;
  verified payload equality, config/prompt hashes, schedule, condition, trial,
  model, client policy, validity checks, usage arithmetic and distinct identifiers.
- Exact-credential scan passed before the process credential was cleared.
  The encrypted handoff was removed after execution. No secret values were printed.
- Raw artifact credential-like-key and absolute-machine-path scans passed. The
  manifest's environment-variable name is provenance, not a credential value.
- Full Windows suite: `py -B -m unittest discover -s tests -p 'test_*.py'`:
  **78 passed**.
- `py -B tools/research_integrity.py --json`: **0 errors, 23 warnings, 133 info**;
  77 sources, 99 EVDs, 5 claims, 11 decisions. Warnings are pre-existing.
- `py -B tools/claim_index_check.py`: synchronized, 5 claims.
- Only the three new raw JSON files and this validation record are in scope for
  the result commit. Raw/index/commit hash checks and CRLF-aware diff-check are
  performed at publication; hosted CI status/link is returned with that commit.

No replacement execution anomaly occurred. No DEC-0007 edit, source migration,
template/integrity-rule/claim/EVD/decision change, browsing, reviewer tool use,
or reviewer-objection adjudication occurred. The initial invalid run is unchanged.
PR #19 remains draft/unmerged; the orchestrator retains adjudication authority.
