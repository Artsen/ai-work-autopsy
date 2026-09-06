# EXP-0008 post-run preservation and adjudication

Canonical run: `20260906T015421Z-6e37faa7`; recorded harness commit:
`da50faff23a9b116a1caafb992db1ac69380ca84`.

EXP-0008 is **completed** and DEC-0010 is **accepted** following metadata-blinded
proposition coding and post-reveal adjudication.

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
remains pending because the repository has no adequate pinned exact-model/date rate table.

Duration is manifest completion minus start (UTC). Latency is the harness's recorded
per-trial monotonic wall-clock measurement, including client creation/closure rather
than pure server compute. Sum/mean/median/range are descriptive only. Character counts
are Python Unicode code-point counts; byte counts and output hashes use UTF-8 with no
added newline.

## Blinded coding and reveal

The frozen [coding packet](coding-packet-v1/) contains 14 neutral response documents:
ten API outputs and four archived EXP-0002 UI outputs. It was prepared before semantic
coding, with condition/configuration metadata held separately in [reveal-map.json](reveal-map.json).

The adjudicator coded underlying criticism propositions before receiving the reveal map.
The frozen row-level coding is in [coding-v1.csv](coding-v1.csv). The revealed comparison,
codebook, limitations, and decision are in [adjudication-v1.md](adjudication-v1.md).

The coding unit is the underlying criticism, not exact prose or verdict label.
`evidence_basis_if_present` and `materiality_if_present` were left unset where reviewers
did not explicitly provide them; those annotations were not reverse-engineered after reveal.

The blinding boundary was procedural rather than cryptographic or semantically perfect:
reviewer-authored content/style could still suggest context exposure or configuration.

## Main adjudication result

Five blind and five informed API trials all produced valid responses and all recommended
`revise`. Blind trials recovered the core criticism structure without project context.
Informed context broadened project-specific critique, most clearly by introducing the
objection that project working principles are framing rather than empirical evidence.

Repeated API trials showed high proposition overlap (mean pairwise Jaccard 0.842 blind,
0.854 informed), making the harness useful for observing configuration variance while also
showing why separate calls should not be counted as independent evidence by default.

Historical UI responses substantially overlapped the API criticism structure but remain a
different reviewer configuration. The calibration therefore supports API-by-default for
controlled reviewer experiments while retaining UI runs for product-realism questions.

> **Statelessness is a controlled execution property, not an independence guarantee.**

## Offline reproduction and validation

The preservation/preparation tooling remains reproducible with:

```powershell
py -B tools/prepare_exp0008_analysis.py
py -B tools/prepare_exp0008_analysis.py --scan-worktree
py -B -m unittest discover -s tests -p 'test_*.py'
py -B tools/research_integrity.py
py -B tools/claim_index_check.py
py -B tools/prepare_exp0008_analysis.py --staged
```

Default mode checks frozen bytes and deterministically rebuilds the mechanically derived
artifacts in memory for comparison. Existing coded/adjudicated files are intentionally not
regenerated by that tool; a new protocol should use a new version rather than silently
rewriting the frozen adjudication.
