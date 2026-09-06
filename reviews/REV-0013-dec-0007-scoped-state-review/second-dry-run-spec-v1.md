# DEC-0007 second read-only dry run — execution specification v1

Status: **completed and adjudicated**.  
Policy owner: orchestrator.  
Local operator: Astra/Codex only for corpus access, deterministic implementation, tests, and receipts.

## Purpose

Test whether the revised DEC-0007 normative invariants and non-normative candidate serialization can represent the complete current 77-source corpus plus bounded adversarial fixtures **without** fabricated facts, silent scope collapse, opaque catch-all dumping, or material provenance loss.

This was not a migration. It did not change canonical source records, templates, claims, EVDs, decisions, or Research Integrity rules.

## Completion

Executed result:

- commit: `e75bd75bbef2f65e057415f9c13a14117274a09a`
- report: `research/audits/DEC-0007-scoped-state-dry-run-v2.md`
- JSON receipt: `research/audits/DEC-0007-scoped-state-dry-run-v2.json`
- validation: `research/audits/DEC-0007-scoped-state-dry-run-v2-validation.md`
- adjudication: `research/audits/DEC-0007-scoped-state-dry-run-v2-adjudication.md`

The run tested all 77 source records and all 12 required adversarial fixtures. The orchestrator accepted DEC-0007's normative policy after adjudicating four serialization-only gaps (S1-S4). The literal earlier candidate YAML did not pass unchanged; the normative invariants did.

Canonical source migration remains separately unauthorized by this completion record.

## Authority used by the completed run

The run used the then-current branch versions of:

- `decisions/DEC-0007-separate-source-state-dimensions.md`
- `reviews/REV-0013-dec-0007-scoped-state-review/adjudication-v1.md`
- the frozen first audit under `research/audits/DEC-0007-source-state-dry-run.*`

The normative invariants in DEC-0007 controlled. The candidate YAML serialization was a test vehicle only. Where the literal serialization lacked a binding, the run reported the need explicitly rather than silently redesigning policy.

## Hard prohibitions used during execution

The run did not:

- browse the web;
- call any model/API;
- inspect untracked/private source bytes beyond declared tracked-input logic;
- mutate any canonical source record;
- mutate source/evidence/claim/decision/template/integrity semantics;
- promote unknown/unassessed facts by inference;
- use legacy `candidate`, `reviewed`, or `canonical` as evidence for new review/version/custody/publication/rights state;
- convert legacy `rejected` to a new exclusion assertion without evidence of that narrower meaning;
- treat a project fingerprint as proof of upstream immutability;
- treat URL presence as proof of exact-artifact availability;
- roll current EVD review receipts into source/object review without exact target-set semantics;
- treat reviewer overlap as independent evidence.

## Required live-corpus test — executed

All 77 current source records and their tracked dependencies were parsed using deterministic local code.

Each source mapping classified candidate assertions as:

- `mechanical` — directly copied/normalized from explicit tracked metadata under a documented deterministic rule;
- `unresolved_or_unassessed` — the repository does not establish the fact at the required scope;
- `requires_new_adjudication` — the representation can hold the fact, but selecting/normalizing the value requires new judgment.

Observed source-level maximum-action counts:

- mechanical: 0
- unresolved_or_unassessed: 28
- requires_new_adjudication: 49

Observed assertion-level counts:

- mechanical: 1,116
- unresolved_or_unassessed: 506
- requires_new_adjudication: 49

The source-level roll-up is not a quality/pass score; it reports each source's most demanding mapping action.

## Required adversarial fixtures — executed

The completed run exercised all required synthetic fixtures, none masquerading as real sources:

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

All 12 produced the expected behavior.

## Structural checks — executed

Under the explicitly reported S1-S4 serialization conventions, the run demonstrated:

- unique target identifiers within the simulated record set;
- resolvable assertion/review/assessment/observation targets;
- explicit revision/representation semantics rather than ambiguous hash bags;
- non-exclusive object roles;
- separate mutability and supersession/lifecycle relations;
- no timeless `current availability` as canonical state;
- scoped rights target + behavior + basis;
- repeatable publication manifestations;
- complete derived-view dependencies, derivation identity/version, target-set semantics, and invalidation on dependency change;
- legacy `status` cannot satisfy a new authority-bearing predicate;
- narrow exclusion/disposition cannot imply review/quality/support/etc.

The structural validator did not infer semantic truth, evidence support, reviewer independence, publication quality, or legal correctness.

## Round-trip / provenance accounting — executed

All 5,741 YAML leaves were accounted for exactly once across:

- represented in proposed structure;
- compatibility/history;
- existing canonical receipt references;
- unresolved/unassessed;
- requiring new adjudication.

The report did not use free text as an opaque substitute for missing target/scope/relationship structure.

## Serialization-only findings

The literal candidate serialization required four reported extensions:

- S1: typed/resolvable targets, revision binding, canonical receipt references, separate work kind and compatibility history;
- S2: lifecycle edges with target, basis, and receipt/provenance;
- S3: explicit disposition target scope;
- S4: paired target/revision dependencies plus named consumer contract and explicit noncanonical authority for derived views.

The orchestrator accepted these as serialization constraints implementing existing normative invariants, not new semantic policy.

## Success criterion — adjudicated

The dry run did not require every source to become fully known. It was judged successful because:

1. all 77 sources were represented without fabricated state or silent scope collapse under the tested serialization conventions;
2. all required adversarial fixtures behaved according to the DEC-0007 invariants;
3. material legacy provenance/state was accounted for rather than discarded or hidden;
4. unresolved/unassessed facts remained explicit;
5. structural references/dependencies were deterministically checkable;
6. remaining problems were reported precisely enough for orchestrator adjudication.

DEC-0007 was therefore accepted as a semantic contract. The earlier literal candidate serialization was revised by adopting S1-S4 as serialization constraints. Migration authorization remains separate.
