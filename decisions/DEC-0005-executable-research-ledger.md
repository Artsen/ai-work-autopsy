# DEC-0005 — Make the research ledger mechanically inspectable

```yaml
id: DEC-0005
date: 2026-09-05
status: accepted
title: "Keep Markdown as the human interface, but make record integrity executable"

context: >
  A cold adversarial review correctly identified that the project has already become a graph-shaped database represented
  as Markdown, while referential integrity, status rules, stale-state detection, and index synchronization still depend on
  human/LLM conscientiousness. The review also caught a stale root README shortly after the repository expanded. That is
  direct evidence that the synchronization problem is not hypothetical.

options_considered:
  - option: "Keep all integrity rules as prose and manually maintain indexes/backlinks"
    advantages:
      - zero implementation cost
      - maximum formatting freedom
    problems:
      - synchronization failures have already occurred
      - contradicts the project's argument that generated work can exceed casual human review capacity
      - makes stale state difficult to detect systematically
  - option: "Migrate immediately from Markdown to a dedicated database/application"
    advantages:
      - strong schemas and querying
      - explicit relationships
    problems:
      - major infrastructure cost before the research model stabilizes
      - damages the public, inspectable, hacker-zine quality of the repository
      - risks building software instead of learning what the software actually needs to enforce
  - option: "Keep Markdown records with machine-readable YAML and add a small validator/generator"
    advantages:
      - preserves human readability and Git history
      - lets CI enforce high-value invariants
      - allows the schema to evolve cheaply
      - generated indexes can progressively replace fragile manual synchronization
    problems:
      - fenced-YAML parsing is less conventional than standalone data files
      - not every semantic-staleness problem can be reduced to a deterministic rule

decision: >
  Keep Markdown as the canonical human-facing representation for now. Treat the structured YAML blocks inside source,
  evidence, claim, and decision records as machine-readable project data. Build a small research-integrity engine before
  the next major expansion of the ledger. It should validate high-confidence invariants and generate selected indexes or
  stale-state reports. Do not build a full application until repeated project failures justify one.

why:
  - "The repo is now complicated enough that manual synchronization is itself a failure mode."
  - "A reference implementation should mechanically enforce at least some of the guarantees it teaches."
  - "Markdown is part of the public artifact; replacing it prematurely with a database would optimize the wrong thing."
  - "The validator itself can become an experiment in how much deterministic checking reduces AI-generated bookkeeping errors."

rejected_because: []
supersedes: []
superseded_by: []
related_claims: []
related_sources: []
related_evidence: []
related_commits: []
```

## V1 integrity checks

The first implementation should be deliberately small and should prefer checks with unambiguous failure conditions:

- duplicate IDs;
- malformed/missing structured record blocks;
- `EVD.source_id` that does not resolve to a source;
- dangling `related_evidence`, `related_sources`, `related_claims`, `supersedes`, and `superseded_by` references where those namespaces exist;
- accepted decisions whose declared evidence/source dependencies do not exist;
- canonical/accepted records missing required provenance fields;
- explicit source-version mismatch warnings;
- stale manually generated indexes where a deterministic comparison is possible;
- invalid status values;
- orphan evidence that is not reachable from any active research gap, decision, or eventual claim, reported as a warning rather than an error.

## Not in V1

Do not pretend the validator can deterministically decide:

- whether a source interpretation is intellectually fair;
- whether a research gap is substantively closed;
- whether a claim overgeneralizes;
- whether two model reviews are epistemically independent;
- whether the whole methodology is worth its cost.

Those remain evidence and experiment problems.
