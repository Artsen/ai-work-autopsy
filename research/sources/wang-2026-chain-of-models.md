# Source — Chain-of-Models

```yaml
id: wang-2026-chain-of-models
title: "Chain-of-Models: Cross-Model Auditing for Bias-Robust LLM Judges"
authors:
  - Qian Wang
  - Zhanzhi Lou
  - Zhenheng Tang
  - Nuo Chen
  - Bingsheng He
published: "2026"
type: empirical-study
status: canonical

provenance:
  canonical_url: "https://arxiv.org/abs/2607.28636"
  doi: "10.48550/arXiv.2607.28636"
  retrieved_at: "2026-09-05"
  local_archive: "Working-chat attachment: 2607.28636v1.pdf"
  sha256: ""
  license: "arXiv preprint; redistribution license not yet verified for public repo"

summary: >
  Tests whether one model can audit another model's biased reasoning trace. Across nine models from six families,
  four cognitive biases, and factual/preference tasks, auditor identity and failure mode both matter. No single auditor
  dominates across biases; a calibrated per-bias selector outperforms both a fixed auditor and no-audit baseline.

method:
  sample: "Nine models from six families; four cognitive-bias conditions; four factual datasets plus preference-judging track"
  design: "Cross-model sequential auditing with calibration/test split and same-/different-family comparisons"
  measures: "Final judgment accuracy by producer/auditor pairing and bias type"
  important_limitations:
    - "Preprint/WIP evidence"
    - "Assumes bias type is known at inference time for the selector"
    - "Single-turn judge setup; RAG, tools, multimodal, and multi-turn use remain untested"
    - "A two-model chain roughly doubles sequential latency on audited queries"

claims_supported: []
claims_weakened: []
useful_quotes: []

what_it_establishes:
  - "Standalone model strength does not predict auditing effectiveness."
  - "The best auditor depends on the failure/bias type."
  - "The reported selector reached 0.884 accuracy versus 0.824 for the strongest fixed auditor and 0.805 for no audit across the four biased slices."
what_it_does_not_establish:
  - "That a different model family is automatically independent or better."
  - "That the correct auditor can be selected without calibrated deployment-domain evidence."
  - "That cross-model auditing generalizes to arbitrary workplace artifacts."

used_in: []
notes:
  - "Strongly supports functional reviewer diversity rather than model-count/provider-brand heuristics."
```
