# Source — Stop Overvaluing Multi-Agent Debate

```yaml
id: zhang-2025-stop-overvaluing-mad
title: "Stop Overvaluing Multi-Agent Debate—We Must Rethink Evaluation and Embrace Model Heterogeneity"
authors:
  - Hangfan Zhang
  - Zhiyao Cui
  - Jianhao Chen
  - Xinrun Wang
  - Qiaosheng Zhang
  - Zhen Wang
  - Dinghao Wu
  - Shuyue Hu
published: "2025"
type: empirical-study
status: canonical

provenance:
  canonical_url: "https://arxiv.org/abs/2502.08788"
  doi: "10.48550/arXiv.2502.08788"
  retrieved_at: "2026-09-05"
  local_archive: "ChatGPT Project Sources: 2502.08788v3.pdf"
  sha256: ""
  license: "arXiv distribution; redistribution license not yet verified for public repo"

summary: >
  Systematic evaluation of five representative multi-agent-debate methods across nine benchmarks and four foundation
  models. Many debate methods fail to outperform simpler single-agent baselines such as chain-of-thought and
  self-consistency despite consuming more inference compute. Heterogeneous model configurations improve several
  debate methods, but gains are not universal.

method:
  sample: "Five MAD methods across nine benchmarks using four foundation models"
  design: "Comparative benchmark evaluation emphasizing performance, efficiency, robustness, and baseline strength"
  measures: "Task performance across benchmarks, inference cost, homogeneous versus heterogeneous configurations"
  important_limitations:
    - "Benchmark evidence rather than deployed workplace review"
    - "Model set and debate protocols are time-specific"
    - "Heterogeneity gains do not identify model-family difference itself as the causal mechanism"

claims_supported: []
claims_weakened: []
useful_quotes: []

what_it_establishes:
  - "Adding agents/debate rounds does not reliably improve performance over strong simple baselines."
  - "Model heterogeneity improved several evaluated MAD configurations, but not every protocol/task."
what_it_does_not_establish:
  - "That multi-agent review is useless."
  - "That different providers automatically supply independent errors."
  - "That heterogeneous committees are cost-effective in professional workflows."

used_in: []
notes:
  - "Important framework breaker for any 'more reviewers = safer' intuition."
```
