# DEC-0007 dry-run execution / validation

Date: 2026-09-06. Branch: `feat/source-state-v2`, existing draft PR #19.

Starting tracked worktree was clean. Fetched origin, switched to the existing remote branch and confirmed fast-forward synchronization. Main was exactly `104adac53892a111a1cae3919eb34f29c1231bed`; branch baseline `ef51b48c384c51a801c244e7d66feef4a3c544ac` contains that merge. The branch baseline only proposes DEC-0007 policy; this follow-up does not accept, reject or edit it.

## Outputs and boundaries

- [Generated mapping report](DEC-0007-source-state-dry-run.md): counts, schema pressure, compatibility plan, per-source index and complete ambiguous-record list.
- [Generated JSON receipts](DEC-0007-source-state-dry-run.json): all 77 sources, exact parsed field values and file/pointer references, normalized input fingerprints and exact later migration file targets.
- `tools/source_state_dry_run.py`: reads repository metadata and emits reports to stdout, or checks their freshness. It has no write/migrate option, network client or private-corpus access.
- `tests/test_source_state_dry_run.py`: 12 offline regression tests. They verify reproducibility, exact receipts, full inventory, no writes/connections, non-entailment, review/fingerprint failures, zero-EVD behavior, publication/artifact ambiguity, rights conditions and citation mismatch preservation.

All canonical source records were parsed. The audit also inspected the source template, source schema conventions, current EVD review receipts, DEC-0006, proposed DEC-0007, REV-0010, DR-0002 crosswalk, deterministic validator, relevant existing tests and CI workflow. This was metadata inspection, not source reinterpretation or another semantic review.

28/77 sources have proposals for all five dimensions; 49 have at least one unresolved mapping. Unresolved counts: review 29, version 25, artifact 30, publication 30, rights 30 (144 cells of 385). The ambiguous-record set is all 30 pre-DR-0002 sources, all 14 DR-0002 papers, the Trusty URI/OpenTelemetry overviews, and CiTO/SWHID/OpenLineage. Even fully mapped proposals remain subject to policy ratification, particularly the current-EVD review roll-up.

The 47 local-retention proposals describe existing tracked assertions, not a new physical hash/existence audit. No private acquisition files or bytes were needed to derive those assertions; physical revalidation would require them. External availability was not tested. No missing fact was filled from outside knowledge.

## Validation

On Windows:

- `py -B tools/source_state_dry_run.py --check`: both reports synchronized; no writes.
- `py -B -m unittest discover -s tests -p 'test_*.py'`: **78 passed**, including all 66 existing tests and 12 new dry-run tests.
- `py -B tools/research_integrity.py --json`: **0 errors, 23 existing warnings, 133 informational findings**; 77 sources, 99 EVDs, 5 claims, 11 decisions.
- `py -B tools/claim_index_check.py`: synchronized, 5 claims.
- Protected-path diff against the branch baseline: no changes to sources, EVDs, claims, decisions, templates, existing validator/tests, or DR-0002 crosswalk.
- Staged `git diff --cached --check` passed. The exact five-file allowlist passed; changed-file absolute-machine-path, credential-like key and private-key marker scans found zero matches. Hosted CI's exact link/status is returned with the commit.

Only this audit's tooling, two generated reports, tests and validation record are included in the follow-up commit. No source migration, policy acceptance/rejection, claim-support changes, web browsing, live model/API inference, or PR merge occurred. Git synchronization/publication and CI inspection are separate network activity. PR #19 remains draft.
