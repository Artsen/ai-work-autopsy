# REV-0003 — Derived backreference implementation review

```yaml
id: REV-0003
status: complete
subject: DEC-0008 / Research Integrity V1.1
reviewer: "GPT-5.6 Sol, implementation-producing project conversation"
independent: false
result: pass_with_ci_required
reviewed_at: "2026-09-05"
```

## Question

Does the implementation solve the actual synchronization problem raised by CLM-0001 without quietly creating a second source of truth?

## Review

The V1.1 change makes claim records the canonical authored direction for claim/evidence edges. `derive_evidence_claim_backrefs()` reads `supporting_evidence`, `counterevidence`, and `field_evidence`, then computes reverse EVD -> claim relationships in memory.

`ORPHAN_EVIDENCE` no longer depends on an EVD's manually maintained `related_claims` field. A referenced EVD therefore stops looking orphaned without requiring a second edit.

The change also validates `field_evidence` references, which were already part of the claim schema but were omitted from V1 relationship validation.

## Tests added

- a claim reference suppresses `ORPHAN_EVIDENCE` even when `related_claims` is empty;
- genuinely unreferenced evidence remains orphaned;
- `field_evidence` participates in derived backreferences and reference validation.

## Deliberate limits

- V1.1 does not generate reverse links into individual EVD Markdown files;
- it does not remove historical `related_claims` fields;
- it does not attempt semantic stale-state inference;
- it does not decide whether a rejected/superseded claim should erase historical graph linkage. A reference remains a graph edge regardless of claim status.

## Independence caveat

This is a producer-side implementation review, not independent verification. Acceptance of DEC-0008 should additionally require the repository's existing test/CI gate to pass on the PR.
