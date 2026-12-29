# Source — Pride and Prejudice

```yaml
id: xu-2024-pride-prejudice
title: "Pride and Prejudice: LLM Amplifies Self-Bias in Self-Refinement"
authors:
  - Wenda Xu
  - Guanglei Zhu
  - Xuandong Zhao
  - Liangming Pan
  - Lei Li
  - William Yang Wang
published: "2024"
type: empirical-study
status: canonical

provenance:
  canonical_url: "https://aclanthology.org/2024.acl-long.826/"
  doi: "10.18653/v1/2024.acl-long.826"
  retrieved_at: "2026-09-05"
  local_archive: "Working-chat attachment: 2024.acl-long.826.pdf"
  sha256: ""
  license: "CC BY 4.0 via ACL Anthology"

summary: >
  Across six LLMs the authors found a preference for self-generated answers. In the tasks studied,
  self-refinement could increase fluency and this preference without improving task performance.
  More accurate external feedback could reduce bias.

method:
  sample: "Six LLMs across four languages and three tasks covering translation, constrained generation and mathematical reasoning"
  design: "Controlled self-evaluation/self-refinement experiments comparing model assessments with reference/human evaluation"
  measures: "Self-bias statistics, downstream task quality, fluency/understandability, external-feedback effects"
  important_limitations:
    - "Tasks are bounded NLP/reasoning benchmarks, not long-form professional artifact review"
    - "External feedback conditions should not be treated as equivalent to an arbitrary second LLM"
    - "Model set is 2024-era"

claims_supported: []
claims_weakened: []
useful_quotes: []

what_it_establishes:
  - "Self-review can be systematically biased toward the model's own output."
  - "Additional self-refinement may optimize superficial qualities without improving the intended task."
  - "More accurate external assessment can reduce self-bias and improve downstream performance."
what_it_does_not_establish:
  - "That any fresh session or different model provides accurate independent feedback."
  - "That self-review is never useful."

used_in: []
notes:
  - "Very directly relevant to the project's instinct to separate producer and reviewer."
```
