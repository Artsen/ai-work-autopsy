# DEC-0007 second read-only dry run — execution specification v1

Status: authorized **read-only simulation only** after REV-0013 adjudication.  
Policy owner: orchestrator.  
Local operator: Astra/Codex only for corpus access, deterministic implementation, tests, and receipts.

## Purpose

Test whether the revised DEC-0007 normative invariants and non-normative candidate serialization can represent the complete current 77-source corpus plus bounded adversarial fixtures **without** fabricated facts, silent scope collapse, opaque catch-all dumping, or material provenance loss.

This is not a migration. It must not change canonical source records, templates, claims, EVDs, decisions, or Research Integrity rules.

## Authority

Use the current branch versions of:

- `decisions/DEC-0007-separate-source-state-dimensions.md`
- `reviews/REV-0013-dec-0007-scoped-state-review/adjudication-v1.md`
- the frozen first audit under `research/audits/DEC-0007-source-state-dry-run.*`

The normative invariants in DEC-0007 control. The candidate YAML serialization is a test vehicle only. If a smaller/different deterministic representation is necessary to preserve the invariants, report it as a proposed serialization change; do not silently redesign policy.

## Hard prohibitions

Do not:

- browse the web;
- call any model/API;
- inspect untracked/private source bytes unless already required by existing tracked metadata logic;
- mutate any canonical source record;
- mutate source/evidence/claim/decision/template/integrity semantics;
- promote unknown/unassessed facts by inference;
- use legacy `candidate`, `reviewed`, or `canonical` as evidence for any new review/version/custody/publication/rights state;
- convert a legacy `rejected` value to a new exclusion assertion unless tracked metadata establishes that exact narrower meaning;
- treat a project fingerprint as proof of upstream immutability;
- treat URL presence as proof of exact-artifact availability;
- roll current EVD review receipts into source/object review without exact target-set semantics;
- treat reviewer overlap as independent evidence.

## Required live-corpus test

Parse all 77 current source records and their tracked dependencies using deterministic local code.

For each source, produce a proposed read-only mapping with exact repository receipts for every asserted value. Every candidate assertion must be classified as one of:

- `mechanical` — directly copied/normalized from explicit tracked metadata under a documented deterministic rule;
- `unresolved_or_unassessed` — the repository does not establish the fact at the required scope;
- `requires_new_adjudication` — the representation is capable of holding the fact, but selecting/normalizing the value would require a new human/policy judgment.

Do not treat unresolved/unassessed as failure by itself.

## Required adversarial fixtures

Add synthetic test fixtures in test code or a dedicated noncanonical fixture file. They must not masquerade as real sources.

Exercise at least:

1. one source/work with multiple objects having different roles/version targets;
2. a zero-EVD source;
3. a source whose exact EVD target set changes, proving an old derived review summary invalidates;
4. an immutable object that is also superseded;
5. retained/custody assertion with no fresh physical verification;
6. exact external-artifact `available`, `unavailable`, and `inconclusive` observations at explicit times;
7. component-specific rights with conflicting postures/conditions;
8. one work with multiple publication manifestations and distinct maturity labels;
9. historical discovery mismatch followed by a corrected current object;
10. narrow source exclusion/disposition independent of review, quality, publication, rights, or availability;
11. a derived view whose dependency fingerprint/revision changes and therefore becomes stale;
12. a deliberately dangling/ambiguous target reference that structural validation rejects.

## Required structural checks

The read-only tool/test suite must demonstrate that the candidate representation can enforce:

- unique target identifiers within the simulated record set;
- resolvable assertion/review/assessment/observation targets;
- explicit revision/representation semantics for fingerprints/commits rather than ambiguous hash bags;
- non-exclusive object roles;
- separate mutability from supersession/lifecycle relation;
- no timeless `current availability` as canonical state;
- scoped rights target + behavior + basis;
- repeatable publication manifestations;
- complete derived-view dependencies, derivation identifier/version, target-set semantics, and invalidation on dependency change;
- legacy `status` cannot satisfy a new authority-bearing predicate;
- narrow exclusion/disposition cannot imply review/quality/support/etc.

The structural validator must not infer semantic truth, evidence support, reviewer independence, publication quality, or legal correctness.

## Round-trip / provenance accounting

For every live source, account for all material legacy source-state/provenance fields touched by the simulation.

The report must distinguish:

- represented canonically in the proposed structure;
- preserved as compatibility/history data;
- deliberately referenced from an existing canonical receipt rather than duplicated;
- unresolved/unassessed;
- requiring new adjudication.

Free text may preserve source-native labels/basis. It must not be used as an opaque bucket to claim a semantic distinction is represented when the structured target/scope/relationship is missing.

## Required outputs

Create a **new** V4/scoped dry-run tool/report set. Do not overwrite the frozen V1 five-flat audit.

Preferred paths:

- `tools/source_state_scoped_dry_run.py`
- `tests/test_source_state_scoped_dry_run.py`
- `research/audits/DEC-0007-scoped-state-dry-run-v2.json`
- `research/audits/DEC-0007-scoped-state-dry-run-v2.md`
- `research/audits/DEC-0007-scoped-state-dry-run-v2-validation.md`

If repository conventions require mechanically different names, state why in validation.

The JSON report must include at minimum:

- exact input file fingerprints;
- source count;
- fixture inventory/results;
- per-source mapping and receipt pointers;
- mapping-class counts (`mechanical`, `unresolved_or_unassessed`, `requires_new_adjudication`);
- structural-check results;
- round-trip/provenance accounting;
- explicit list of any normative distinction that could not be represented safely;
- any proposed **serialization-only** change needed to satisfy the normative invariants;
- explicit confirmation that no canonical migration occurred.

The Markdown report should summarize the same evidence for human review without hiding failures.

## Success criterion

A successful dry run does **not** mean every source becomes fully known or every field gets populated.

It succeeds only if:

1. all 77 current sources can be represented without fabricated state or silent scope collapse;
2. every required adversarial fixture behaves according to the DEC-0007 invariants;
3. material legacy provenance/state is accounted for rather than discarded or hidden;
4. unresolved/unassessed facts remain explicit;
5. structural references/dependencies can be deterministically checked;
6. any remaining problem is reported precisely enough for orchestrator adjudication.

If the candidate serialization cannot do this, that is a valid and useful result. Do not repair the policy yourself merely to make the test pass.

## Validation before push

Run:

- the full repository unit-test suite;
- the existing Research Integrity check;
- claim-index synchronization check;
- the new scoped dry-run reproduction/check mode;
- diff checks confirming canonical sources/templates/claims/EVDs/decisions/integrity rules were not modified by the dry-run implementation.

Commit/push only the new deterministic tool/tests/report/validation artifacts required by this specification. PR #19 remains draft.

## Return to orchestrator

Return:

- final commit SHA;
- exact files added/changed;
- 77-source mapping-class totals;
- fixture pass/fail summary;
- every normative distinction reported as not safely representable;
- every serialization-only change proposed by the dry run;
- tests and Research Integrity results;
- hosted CI status/link;
- any anomaly.

Do not adjudicate DEC-0007 or authorize migration. The orchestrator does that next.