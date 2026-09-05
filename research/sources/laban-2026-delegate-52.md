# Source — LLMs Corrupt Your Documents When You Delegate

```yaml
id: laban-2026-delegate-52
title: "LLMs Corrupt Your Documents When You Delegate"
authors:
  - Philippe Laban
  - Tobias Schnabel
  - Jennifer Neville
published: "2026"
type: empirical-study
status: canonical

provenance:
  canonical_url: "https://arxiv.org/abs/2604.15597"
  doi: "10.48550/arXiv.2604.15597"
  retrieved_at: "2026-09-05"
  local_archive: "ChatGPT Project Sources: 2604.15597v1.pdf"
  sha256: ""
  license: "Preprint; redistribution license not yet verified for public repo"

summary: >
  Introduces DELEGATE-52, a benchmark of long document-editing workflows across 52 professional domains. Across
  19 LLMs, including frontier systems, document state degraded over repeated delegated edits. The paper reports
  roughly 25% content corruption on average among frontier models at the end of long workflows, with larger
  documents, longer interactions, and distractor files worsening degradation; agentic tool use did not solve it.

method:
  sample: "52 professional domains; 19 LLMs; repeated 20-interaction editing workflows"
  design: "Long-horizon document-editing benchmark measuring cumulative document fidelity"
  measures: "Document detail/fidelity after repeated edits, model/tool configuration effects, sensitivity to size/length/distractors"
  important_limitations:
    - "Benchmark rather than observed workplace deployment"
    - "Document corruption mixes multiple possible failure mechanisms rather than isolating context attention alone"
    - "Preprint/under review in the uploaded version"

claims_supported: []
claims_weakened: []
useful_quotes: []

what_it_establishes:
  - "Current frontier models can silently accumulate substantial document corruption during long delegated editing workflows."
  - "Longer interactions, larger documents, and distractor files increased degradation in this benchmark."
what_it_does_not_establish:
  - "That all delegated work corrupts 25% of content in practice."
  - "That human supervision would fail to detect the same errors."
  - "That context length alone causes the observed degradation."

used_in: []
notes:
  - "Directly relevant to CHOOSE/DELEGATE and COMPOUND; unusually close to the project's real long-running artifact-editing use case."
```
