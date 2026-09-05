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
  Studies self-bias in LLM self-refinement across six model families and multiple tasks/languages. Models systematically
  favor their own generations; iterative self-refinement can improve fluency while amplifying self-bias rather than the
  intended task metric. Larger models and genuinely accurate external feedback reduce the problem.

method:
  sample: "Six LLM families across translation, constrained text generation, and mathematical reasoning, with multiple languages"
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
