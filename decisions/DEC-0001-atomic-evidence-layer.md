# DEC-0001 — Add an atomic evidence layer between sources and claims

```yaml
id: DEC-0001
date: 2026-09-04
status: accepted
title: "Add an atomic evidence layer between sources and claims"

context: >
  Source records are useful, but a 20-100 page paper is still too large a unit for reliable
  retrieval and reuse. Claims also should not jump directly from "this paper exists" to
  "therefore our sentence is supported." We need a smaller, inspectable unit that records
  one result, observation, limitation, or framework element at a time.

options_considered:
  - option: "Source records only"
    advantages:
      - fewer files
      - simpler structure
    problems:
      - future agents must repeatedly reinterpret whole sources
      - page-level provenance gets lost
      - easy to overstate what a source actually supports
  - option: "Claims cite sources directly"
    advantages:
      - conventional and lightweight
    problems:
      - hides the reasoning step between evidence and claim
      - makes claim audits expensive
      - encourages citation-by-vibe
  - option: "Atomic evidence records between sources and claims"
    advantages:
      - small retrieval units
      - page/section provenance
      - separates observation from our interpretation
      - reusable across multiple claims and chapters
      - easier adversarial review
    problems:
      - more bookkeeping
      - requires stable IDs and discipline

decision: >
  Create EVD records as the smallest durable research unit. Each EVD record captures one
  source-bounded finding, result, limitation, or framework element. Claims may cite one or
  more EVD records; EVD records point back to exactly one source and locator.

why:
  - '"The paper says something like this" is not good enough for a project whose whole gimmick is receipts.'
  - "Small evidence units let future agents receive only the pieces relevant to the current job."
  - "The extra bookkeeping is itself a test of whether our proposed second-brain workflow is actually usable."
  - "It creates an explicit place to separate what was observed, what the authors concluded, and what we infer."

rejected_because: []

supersedes: []
superseded_by: []

related_claims: []
related_sources: []
related_commits: []
```

## Operational rule

An evidence record is **not** a manuscript claim.

It should be boringly literal. If the source measured 16 experienced developers using early-2025 tools, the EVD record does not magically become "AI slows developers down." That broader sentence would need its own claim record, scope, counterevidence, and probably a good slap.
