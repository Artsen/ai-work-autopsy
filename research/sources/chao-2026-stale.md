# Source — STALE

```yaml
id: chao-2026-stale
title: "STALE: Can LLM Agents Know When Their Memories Are No Longer Valid?"
authors:
  - Hanxiang Chao
  - Yihan Bai
  - Rui Sheng
  - Tianle Li
  - Yushi Sun
published: "2026"
type: empirical-study
status: canonical

provenance:
  canonical_url: "https://arxiv.org/abs/2605.06527"
  doi: "10.48550/arXiv.2605.06527"
  retrieved_at: "2026-09-05"
  local_archive: "ChatGPT Project Sources: 2605.06527v1.pdf"
  sha256: ""
  license: "Preprint; redistribution license not yet verified for public repo"

summary: >
  Introduces a benchmark for implicit memory conflict: later observations invalidate earlier state without explicit
  negation. STALE contains 400 expert-validated scenarios and 1,200 evaluation queries spanning more than 100 topics
  and contexts up to 150K tokens. Even when systems retrieve updated evidence, they often continue to accept stale
  premises or fail to propagate state changes into later behavior.

method:
  sample: "400 expert-validated conflict scenarios; 1,200 evaluation queries; 100+ everyday topics"
  design: "Benchmark of State Resolution, Premise Resistance, and Implicit Policy Adaptation under evolving memory"
  measures: "Accuracy across direct state resolution, resistance to stale premises, and downstream policy adaptation"
  important_limitations:
    - "Synthetic/curated benchmark rather than a months-long field deployment"
    - "Memory-framework rankings may change quickly with model/tool revisions"
    - "The benchmark tests specific forms of implicit conflict, not every project-state update problem"

claims_supported: []
claims_weakened: []
useful_quotes: []

what_it_establishes:
  - "Retrieving newer information does not guarantee that an LLM system will stop acting on stale state."
  - "Memory systems need explicit revision/invalidation behavior, not only storage and retrieval."
what_it_does_not_establish:
  - "A production failure rate for persistent assistants."
  - "That the paper's proposed CUPMEM architecture is the generally optimal project-memory design."

used_in: []
notes:
  - "Directly relevant to the repo's decision-log/supersession architecture and to COMPOUND."
```
