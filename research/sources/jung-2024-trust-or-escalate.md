# Source — Trust or Escalate

```yaml
id: jung-2024-trust-or-escalate
title: "Trust or Escalate: LLM Judges with Provable Guarantees for Human Agreement"
authors:
  - Jaehun Jung
  - Faeze Brahman
  - Yejin Choi
published: "2024"
type: empirical-study
status: canonical

provenance:
  canonical_url: "https://arxiv.org/abs/2407.18370"
  doi: "10.48550/arXiv.2407.18370"
  retrieved_at: "2026-09-05"
  local_archive: "Working-chat attachment: 2407.18370v1.pdf"
  sha256: ""
  license: "arXiv preprint; redistribution license not yet verified for public repo"

summary: >
  Proposes selective LLM evaluation: estimate whether a judge is likely to agree with human preferences, trust it only
  above a calibrated threshold, and abstain or escalate otherwise. The cascaded version begins with cheaper judges and
  routes uncertain cases to stronger ones while controlling a user-defined human-agreement risk target.

method:
  sample: "Pairwise preference-evaluation datasets including summarization and Chatbot Arena-style interactions"
  design: "Calibration-based selective prediction and cascaded evaluation with theoretical risk guarantees and empirical tests"
  measures: "Human agreement, coverage before abstention, judge confidence calibration, evaluation cost/model routing"
  important_limitations:
    - "The guarantee is agreement with human majority judgments, not objective factual truth"
    - "Requires a representative calibration set and can degrade under distribution shift"
    - "Preference evaluation is narrower than code/research/document correctness"

claims_supported: []
claims_weakened: []
useful_quotes: []

what_it_establishes:
  - "Selective abstention/escalation can make automated evaluation more reliable than trusting every LLM-judge output."
  - "On the reported ChatArena subset, the cascade maintained over 80% human agreement at 79.1% coverage, with 88.1% of covered samples handled by cheaper Mistral-7B or GPT-3.5 rather than GPT-4."
what_it_does_not_establish:
  - "That human agreement equals correctness."
  - "That the same calibration transfers unchanged to new domains or distributions."
  - "That human review is unnecessary."

used_in: []
notes:
  - "Direct support for verification as calibrated routing/escalation rather than mandatory full review."
```
