# DEC-0008 — Derived backreferences should not become manually synchronized state

```yaml
id: DEC-0008
date: 2026-09-05
status: proposed
title: "Compute reverse claim/evidence relationships instead of manually duplicating them"

context: >
  The first claim-synthesis pilot exposed a flaw in Research Integrity Engine V1. CLM-0001 correctly references its
  supporting/counter evidence, but every referenced EVD still reports ORPHAN_EVIDENCE because V1 only looks at the
  EVD's manually maintained `related_claims` field. We can silence that by editing eight records every time a claim is
  created, but that creates duplicated relationship state and exactly the synchronization burden the engine is meant to reduce.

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
  Proposed: make claim -> evidence references the canonical manually authored relationship. Compute evidence -> claim
  backreferences from claim records for validation, indexes, and context packs. Keep `related_claims` on historical EVD
  files as optional/legacy metadata until the migration is implemented; do not require humans to maintain both directions.

why:
  - "If the graph can derive an edge, do not make a human copy it twice."
  - "The first real claim immediately demonstrated the synchronization failure mode."
  - "Executable integrity should remove clerical state, not create more of it."

rejected_because: []
supersedes: []
superseded_by: []
related_claims:
  - CLM-0001
related_sources: []
related_evidence: []
related_commits: []
```

## Trigger

Research Integrity run #7 passed with `CLM-0001` referencing EVD-0022/EVD-0027–0033, while the engine still reported those EVDs as `ORPHAN_EVIDENCE` because their local `related_claims` arrays were empty.

That is not an evidence problem. It is a graph-direction problem.

Do not "fix" it by hand-editing eight EVDs.

## Current state after EXP-0002

The claim pilot is now complete and `CLM-0001` is supported, which makes the false orphan signal even more obviously an integrity-engine implementation issue rather than missing claim linkage.

This decision intentionally remains **proposed** in PR #2. Issue #3 owns the V1.1 implementation and tests. Do not expand the completed claim-synthesis PR into a validator refactor merely to make the warning disappear.
