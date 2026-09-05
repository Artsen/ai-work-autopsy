# Source — Lost in the Noise

```yaml
id: lee-2026-noisybench
title: "Lost in the Noise: How Reasoning Models Fail with Contextual Distractors"
authors:
  - Seongyun Lee
  - Yongrae Jo
  - Minju Seo
  - Moontae Lee
  - Minjoon Seo
published: "2026"
type: empirical-study
status: canonical

provenance:
  canonical_url: "https://arxiv.org/abs/2601.07226"
  doi: "10.48550/arXiv.2601.07226"
  retrieved_at: "2026-09-05"
  local_archive: "ChatGPT Project Sources: 2601.07226v1.pdf"
  sha256: ""
  license: "arXiv preprint; redistribution license not yet verified for public repo"

summary: >
  Introduces NoisyBench across 11 datasets spanning RAG, reasoning, alignment, and tool use. The benchmark injects
  random documents, irrelevant chat history, and hard-negative distractors into modern reasoning-model contexts.
  Performance drops sharply under plausible noise; agentic workflows can amplify errors by overtrusting contaminated
  tool/context signals, and additional test-time reasoning can worsen performance in noisy conditions.

method:
  sample: "11 datasets across RAG, reasoning, alignment, and tool-use tasks"
  design: "Controlled contextual-noise benchmark on modern reasoning models and agentic workflows"
  measures: "Task performance under clean, random-document, random-chat, and hard-negative conditions; agentic/base comparisons; mitigation experiments"
  important_limitations:
    - "Benchmark rather than longitudinal professional work"
    - "Uploaded local copy is arXiv v1 from January 2026; DR-0001 reported a later August revision, so version-sensitive numbers should be checked before publication"
    - "Noise regimes are constructed and may differ from organic project context"

claims_supported: []
claims_weakened: []
useful_quotes: []

what_it_establishes:
  - "Modern reasoning models can lose substantial performance when plausible irrelevant or misleading context is added."
  - "Agentic workflows can amplify rather than absorb contextual noise."
  - "More test-time reasoning is not guaranteed to rescue a noisy context and can worsen performance in evaluated settings."
what_it_does_not_establish:
  - "A universal degradation rate for real projects."
  - "That all forms of larger context are harmful."
  - "That context curation alone solves noisy-context failure."

used_in: []
notes:
  - "Important provenance warning: do not silently cite later-revision numbers as though they came from the uploaded v1 PDF."
```
