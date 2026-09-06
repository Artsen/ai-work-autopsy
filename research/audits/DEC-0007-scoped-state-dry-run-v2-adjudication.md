# DEC-0007 scoped-state dry run v2 — orchestrator adjudication

Date: 2026-09-06  
Dry-run commit: `e75bd75bbef2f65e057415f9c13a14117274a09a`  
Decision: `DEC-0007`

## Verdict

**Policy: ACCEPT.**  
**Literal prior candidate serialization: REVISE.**  
**Canonical source migration: NOT AUTHORIZED by this adjudication.**

The second dry run did what the acceptance gate required: it tested all 77 current source records, exercised the semantic branches missing from the live corpus with 12 bounded adversarial fixtures, preserved round-trip provenance accounting, and exposed remaining representation gaps instead of forcing them into `unknown`, free text, or fabricated mappings.

The four reported gaps S1-S4 are real, but they are serialization defects rather than failures of the DEC-0007 normative invariants. Each is already entailed by the accepted policy:

- exact target/revision/receipt ownership follows from neutral object identity, exact review targets, and one canonical owner;
- provenance-bearing lifecycle edges follow from separating mutability from supersession;
- target-scoped disposition follows from the narrow declared-use selection rule;
- paired dependency/revision plus consumer/authority binding follows from noncanonical dependency-bound derived views.

The dry-run implementation exercised those four conventions successfully. No further reviewer call is warranted merely to count another vote.

## Why `mechanical: 0` does not fail the gate

The per-source mapping class is the **maximum required action** across all candidate assertions for that source. Therefore no source can be counted mechanical if even one slot is unresolved or requires judgment.

The more informative assertion-level counts are:

- 1,116 mechanical assertions;
- 506 unresolved/unassessed slots;
- 49 adjudication-required slots.

The 49 adjudication-required slots are concentrated rather than general schema failure: 47 existing rights blocks need judgment before their prose scope/behavior can be normalized onto exact component targets, and two legacy final/alternative-manuscript cases need target selection. DEC-0007 explicitly permits unresolved/unassessed facts and requires new adjudication where normalization would otherwise invent scope.

## Fixture adjudication

All 12 required adversarial fixtures passed their expected behavior, including negative structural cases. They collectively exercised:

- multiple source objects and roles;
- zero-EVD and changing-EVD target sets;
- immutable plus superseded state;
- custody without fresh observation;
- available/unavailable/inconclusive time-bounded observations;
- conflicting component rights;
- multiple publication manifestations/maturity labels;
- historical mismatch/correction;
- narrow exclusion without cross-axis implications;
- dependency-revision invalidation;
- rejection of dangling/ambiguous target references.

This is sufficient evidence that the normative distinctions are structurally representable under the tested scope. It is not evidence that any source is true, high quality, legally cleared, independently reviewed, or substantively supportive of a claim.

## S1-S4 disposition

### S1 — typed targets, revision binding, receipt ownership, work kind/history

**ACCEPT as serialization constraint.**

The prior illustrative YAML did not fully serialize the exact target registry, typed revisions, canonical receipt references, work kind, or compatibility history. Those are implementation requirements already implied by normative invariants 1, 2, 5, 7, and 9.

### S2 — lifecycle assertion provenance

**ACCEPT as serialization constraint.**

A bare `superseded_by` identifier is insufficient. Lifecycle edges need target, basis, and receipt/provenance and remain independent of mutability.

### S3 — disposition target scope

**ACCEPT as serialization constraint.**

A declared-use eligibility/exclusion assessment needs an explicit target. Otherwise the repository cannot know whether the disposition concerns a source record, work, object, or other selected unit.

### S4 — derived dependency pairing and consumer/authority binding

**ACCEPT as serialization constraint.**

Parallel dependency ID/fingerprint lists are ambiguous. Dependencies need target/revision pairing, exact target-set semantics, derivation identity/version, explicit noncanonical authority, and a named consumer contract so freshness can be recomputed deterministically.

## Round-trip / provenance adjudication

The dry run accounts for all 5,741 YAML leaves exactly once across proposed structure, compatibility/history, existing canonical receipt references, unresolved/unassessed, and requires-new-adjudication categories. Complete source-file fingerprints preserve non-YAML narrative. Existing EVD/crosswalk receipts remain referenced at their canonical owner rather than duplicated into new source authority.

That satisfies the acceptance gate's requirement to avoid silent provenance loss or opaque catch-all storage.

## Acceptance boundary

DEC-0007 is accepted as a **semantic contract**. It does not canonize the dry-run tool's internal representation as a universal repository schema.

This distinction matters because otherwise the project would immediately turn a successful anti-overloading decision into another large bespoke provenance platform. Implementation should remain consumer-driven.

The 49 adjudication-required source cases are not a reason to delay policy acceptance, but they are a reason **not** to authorize a blanket corpus migration. A future migration may leave facts unassessed, preserve compatibility/history, or migrate only the structures required by a concrete consumer. It may not fabricate the missing judgments.

## Next work

Research Integrity V1.2 can now consume the accepted source-state semantics rather than inventing its own. The next implementation step should identify the smallest source-state predicates actually needed by integrity gates and existing consumers, especially:

- exact source-object/fingerprint dependencies;
- narrow source selection/exclusion behavior replacing the legacy rejected-source consumer;
- structural resolution/uniqueness rules;
- any dependency/freshness rules required by derived integrity views.

Rights, publication, custody, or other dimensions should not automatically become mandatory fields across all 77 records unless a concrete repository consumer justifies that migration and adjudication cost.

No source/template/claim/EVD migration is authorized by this adjudication. Any such change requires a separate patch, receipts, tests, compatibility behavior, and explicit authorization.
