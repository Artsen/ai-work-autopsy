# DEC-0008 — Derived backreferences should not become manually synchronized state

```yaml
id: DEC-0008
date: 2026-09-05
status: accepted
title: "Compute reverse claim/evidence relationships instead of manually duplicating them"

context: >
  The first claim-synthesis pilot exposed a flaw in Research Integrity Engine V1. CLM-0001 correctly references its
  supporting/counter evidence, but every referenced EVD still reported ORPHAN_EVIDENCE because V1 only looked at the
  EVD's manually maintained `related_claims` field. Silencing that by editing every EVD whenever a claim changes would
  duplicate graph state and create synchronization debt.

options_considered:
  - option: "Manually update related_claims on every EVD whenever claims change"
    advantages:
      - simple implementation
      - bidirectional links visible in raw Markdown
    problems:
      - duplicates canonical relationship state
      - easy to become stale
      - creates bookkeeping proportional to graph degree
      - makes the integrity engine reward manual synchronization work it could derive itself
  - option: "Treat claim -> evidence references as canonical and derive evidence -> claim backreferences"
    advantages:
      - one canonical relationship direction
      - eliminates false ORPHAN_EVIDENCE reports
      - reverse links can be generated in indexes/context packs
      - fewer manual edits and fewer stale-state opportunities
    problems:
      - readers opening a single EVD file do not see reverse links unless generated/displayed elsewhere
      - requires a small validator/index update

decision: >
  Accepted: claim -> evidence references are the canonical manually authored relationship. Evidence -> claim
  backreferences are computed from claim records for validation and may later be surfaced in generated indexes/context
  packs. Historical `related_claims` fields remain optional/legacy metadata; humans are not required to maintain both directions.

why:
  - "If the graph can derive an edge, do not make a human copy it twice."
  - "The first real claim immediately demonstrated the synchronization failure mode."
  - "Executable integrity should remove clerical state, not create more of it."
  - "Research Integrity V1.1 implements the derivation and regression tests; PR #4 CI passed validator tests and ledger checks."

rejected_because: []
supersedes: []
superseded_by: []
related_claims:
  - CLM-0001
related_sources: []
related_evidence: []
related_commits:
  - 59faaa371500a8d57615fa0adde0f5a447299c6e
  - 9420e195e75a410d372d52e1046652e9957a4f83
```

## Trigger

Research Integrity V1 reported EVD-0022 and EVD-0027 through EVD-0033 as `ORPHAN_EVIDENCE` even after `CLM-0001` referenced them.

That was not an evidence problem. It was a graph-direction problem.

## Implementation

Research Integrity V1.1 adds `derive_evidence_claim_backrefs()` and derives reverse relationships from the claim fields:

- `supporting_evidence`
- `counterevidence`
- `field_evidence`

`ORPHAN_EVIDENCE` now means an EVD is not referenced by any claim record. It no longer means somebody forgot to copy a claim ID into the EVD's legacy `related_claims` field.

The implementation also closes a small V1 omission by validating `field_evidence` references like the other claim/evidence relationships.

## Verification

PR #4's `validate-ledger` job passed both:

- validator unit tests, including referenced-vs-orphan regression cases;
- the repository ledger check against the real project state.

`REV-0003` records the producer-side implementation review and its independence limitation.

## Consequence

Claim -> evidence is authored state. Evidence -> claim is derived state.

Do not reintroduce a requirement to hand-maintain both directions just because raw Markdown looks more symmetrical that way.
