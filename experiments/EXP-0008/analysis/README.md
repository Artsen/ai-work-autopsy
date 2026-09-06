# EXP-0008 post-run preservation and coding preparation

Canonical run: `20260906T015421Z-6e37faa7`; recorded harness commit:
`da50faff23a9b116a1caafb992db1ac69380ca84`. This area is **not an adjudication**.
DEC-0010 and EXP-0008 remain proposed pending calibration-output adjudication.

## Preservation and mechanical summary

- [Mechanical summary](mechanical-summary.json): exact schedule/file mapping, individual
  and aggregate usage/latency, returned models, visible output sizes and hashes.
- [Raw artifact hashes](raw-artifact-sha256.json): original SHA-256 byte fingerprints
  of the manifest, ten trials, and all five preflights, captured before normalization.
- [Run log](../run-log.md): chronological diagnostic history and operator-attributed postmortem.

Raw JSON is not reformatted or rewritten. Scoped Git attributes disable line-ending
conversion for these raw records and derived analysis files. Repository-relative source
paths are used throughout. Source scans cover all 16 raw JSON files and four historical UI
archives; derived scans cover every generated file. After staging, the same offline command
scans all staged additions/modifications and compares staged raw blob hashes with the
original byte fingerprints. Scans report only file/rule identifiers, never matching text.
These pattern checks are not a mathematical guarantee against arbitrary unknown secrets.
The optional whole-worktree scan excludes one exact, reviewed literal bearer placeholder
in the pre-existing harness test; it does not exempt that file or any real credential.
No credential environment variable is read by the preparation/verification tool.

Token totals cover the ten experiment trials only, excluding preflights and private
diagnostics. Cached input is a subset of input; reasoning tokens are a subset of output:
do not add either subset again to total tokens. `cache_write_tokens` is retained as an
additional observed provider usage detail, with no inferred billing treatment. Dollar cost
is pending: the repository's informational pricing metadata has a date but no adequate
pinned model/date rate table. No new pricing or invoice estimate has been invented.

Duration is manifest completion minus start (UTC). Latency is the harness's recorded
per-trial monotonic wall-clock measurement, including client creation/closure rather
than pure server compute. Sum/mean/median/range are descriptive only. Character counts
are Python Unicode code-point counts; byte counts and output hashes use UTF-8 with no
added newline. They measure visible response text, not JSON wrappers or reasoning text.

## Adjudicator handoff boundary

Give adjudicators **only the contents of [coding-packet-v1/](coding-packet-v1/)**,
not this README, the repository, run summary, or [reveal-map.json](reveal-map.json).
That folder contains 14 neutral response documents and a blank CSV template. Neutral
documents contain only visible reviewer response text, with no added titles or metadata.
The seed, algorithm and API/UI/condition/trial/order provenance live in the separate reveal
map. Freeze completed coding before releasing that map. This is a procedural blinding
boundary, not access control: the map is tracked in the same repository.

All ten API outputs and all four archived EXP-0002 UI outputs are shuffled together using
the recorded seed and SHA-256 sort algorithm, then assigned A01-A14. API text is extracted
exactly from `raw_output_text`. UI text starts after the unique `Raw response` or `Raw first
response` heading; wrapper metadata and separating leading blank lines are removed.
UI line endings are normalized to LF; source hashes explicitly identify this normalization.
No model is inferred for anonymous UI sessions; reported High product selection stays
distinct from API configuration. No historical cross-session execution order is invented.

Reviewer-authored prose, evidence IDs, headings and formatting are retained. Consequently
content/style may suggest context exposure or configuration; this is metadata-blinded,
not proof that conditions are unguessable. No semantic redaction or objection classification
was used to prepare this packet.

## Blank coding schema

Use one CSV row per substantive objection proposition; duplicate a neutral response ID
when it has multiple propositions. Only neutral IDs are prefilled; no verdicts or criticisms
are entered. A response with no coded objections can retain a blank row and an explanatory
note supplied later by the adjudicator.

Fields: response ID, objection proposition ID, normalized underlying criticism, evidence
basis if present, materiality if present, verdict/recommendation, distinct-or-restatement
link to another proposition ID, and notes. Record absence/uncertainty rather than inventing
an evidence basis or materiality. Reuse a proposition ID or explicitly cross-reference it
when two passages express the same underlying criticism. Category names, prose differences,
and verdict labels alone do not establish distinct objections. Coding is not filled in yet.

## Offline reproduction and validation

```powershell
py -B tools/prepare_exp0008_analysis.py
py -B tools/prepare_exp0008_analysis.py --scan-worktree
py -B -m unittest discover -s tests -p 'test_*.py'
py -B tools/research_integrity.py
py -B tools/claim_index_check.py
py -B tools/prepare_exp0008_analysis.py --staged
```

Default mode checks frozen bytes and deterministically rebuilds derived artifacts in memory
for comparison. `--write` only creates missing derived files and refuses differing existing
files; it never writes raw inputs. No mode makes network calls. Existing files are not
silently regenerated after coding starts: use a new packet version if a new protocol is needed.
