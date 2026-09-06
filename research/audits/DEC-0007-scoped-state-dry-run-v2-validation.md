# DEC-0007 scoped dry run v2: local execution/validation receipt

Date: 2026-09-06. Branch: `feat/source-state-v2`; existing draft PR #19.
Synchronized starting HEAD: `39c5389b0532f0cf5556bbcce80caab8e6e15bed`.
The required commit is the baseline itself, not merely an assumed ancestor.

Authority: `reviews/REV-0013-dec-0007-scoped-state-review/second-dry-run-spec-v1.md`.
The current DEC-0007, REV-0013 adjudication, and both frozen first-audit files
were inspected. Their exact LF/UTF-8 fingerprints are in the new JSON report.
No prior flat-state proposal was used as new scoped authority.

## Scope and outputs

Only these five new files belonged to the local execution commit:

- `tools/source_state_scoped_dry_run.py`
- `tests/test_source_state_scoped_dry_run.py`
- `research/audits/DEC-0007-scoped-state-dry-run-v2.json`
- `research/audits/DEC-0007-scoped-state-dry-run-v2.md`
- `research/audits/DEC-0007-scoped-state-dry-run-v2-validation.md`

The tool emits text to stdout or compares committed reports; it has no write
mode. Generated report text was installed using the local patch operation.
Fixtures live in the test module, are explicitly synthetic, and are copied
with their observed/expected outcomes into the report. They are not sources.

No model/inference calls, browsing, key handoff, private-corpus reads, canonical
migration, template changes, integrity-rule changes, claim/EVD/decision changes,
or first-audit overwrites occurred. Git synchronization/push and hosted CI
inspection were repository operations only. No policy acceptance verdict was
made by the local operator.

## Mapping and representation findings

All 77 current sources were parsed. Source roll-up uses the most demanding
assertion class, not a quality or acceptance score:

- mechanical: **0**
- unresolved_or_unassessed: **28**
- requires_new_adjudication: **49**

There are 1,116 mechanical assertions, 506 unresolved/unassessed slots, and 49
adjudication-required slots. The latter are 47 existing rights blocks whose
prose scope/behavior is not silently assigned to exact component targets, plus
two legacy final/alternative-manuscript target selections. This does not mean
the other facts in those sources are unknown or non-mechanical.

All 5,741 YAML leaves are accounted for exactly once: 736 represented in the
proposed structure, 77 compatibility/history, 4,209 existing-canonical-receipt
references, 369 unresolved/unassessed, and 350 requiring adjudication. Receipt
references preserve information but do not claim missing structured meaning is
represented. Complete source-file hashes also bind non-YAML text.

The report explicitly identifies four unextended candidate-serialization gaps
and tests only the following proposed serialization conventions:

1. S1: typed/resolvable targets and bound revision/representation identity;
   receipt ownership/references; separate work-kind and compatibility history;
   manifestation/process/EVD target identities.
2. S2: lifecycle edges carry their target, basis and receipt independently of
   mutability, instead of bare supersession IDs.
3. S3: declared-use disposition assessments carry an explicit target ID.
4. S4: noncanonical derived views carry paired dependency IDs/revisions and a
   named consumer contract, with exact set reselection/freshness checks.

These conventions were not policy acceptance by the local operator. Rejecting
an unbound literal candidate form was an explicitly visible serialization
finding, not a policy adjudication. Unknown facts remained unknown. No component
rights, publication maturity, source review, legal clearance, truth, support,
quality, or reviewer independence was inferred to make fixtures pass.

## Executed Windows validation

Environment: `Windows-10-10.0.18363-SP0`, Python **3.13.14**.

| Check | Command | Observed result |
| --- | --- | --- |
| Complete unit suite | `py -B -m unittest discover -s tests -p "test_*.py"` | **93 tests passed**, 21.488 seconds, exit 0 |
| Research Integrity | `py -B tools/research_integrity.py` | **0 errors, 23 warnings, 133 info**, exit 0; 77 sources, 99 EVDs, 5 claims, 11 decisions |
| Claim-index synchronization | `py -B tools/claim_index_check.py` | **5 claims synchronized**, exit 0; no write |
| Scoped report reproduction | `py -B tools/source_state_scoped_dry_run.py --check` | **Both reports synchronized**, exit 0; no write |
| Bounded required fixtures | Included in suite and JSON `fixtures` | **12/12 expected behaviors passed**, including expected structural rejections |
| Corpus structure | JSON `structural_checks` | Global target IDs unique; **0 per-record structural errors** under S1-S4 proposals |
| Protected-file diff | `git diff --exit-code 39c5389b0532f0cf5556bbcce80caab8e6e15bed -- .` before staging new outputs | Empty diff, exit 0: **every previously tracked file unchanged**, including sources/templates/claims/EVDs/decisions/integrity rules and frozen first audit |

Additional offline regressions exercise removal of an EVD member, recomputation,
dependency-revision mutation, absence versus non-retention policy, assessed
unclear versus unassessed rights, literal unextended serialization gaps, and
no cross-axis promotion. Every assertion digest and receipt pointer is checked
against current fingerprinted metadata; every leaf is accounted once. The
no-write/no-network test also confines Path reads to the declared input files.

During development, the changed-dependency fixture caught a shared mutable
revision reference; dependency revisions are now copied into view snapshots,
and the regression passes. Report reproduction initially reported missing
outputs before their creation, as expected. No final execution anomaly remains.

Before commit, the complete staged name/status list was checked against the five
new-file allowlist above, and whitespace/diff checks passed. Hosted CI passed on
the exact local execution commit `e75bd75bbef2f65e057415f9c13a14117274a09a`
(run `34051813131`).

## Later orchestrator adjudication

The local execution did not decide DEC-0007. The subsequent orchestrator
adjudication is preserved separately at:

`research/audits/DEC-0007-scoped-state-dry-run-v2-adjudication.md`

That adjudication accepted DEC-0007's normative policy, accepted S1-S4 as
serialization constraints implementing the already-stated invariants, and did
**not** authorize a blanket canonical source migration.
