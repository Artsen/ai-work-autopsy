# Source — The Coin Flip Judge?

```yaml
id: yagubyan-2026-coin-flip-judge
title: "The Coin Flip Judge? Reliability and Bias in LLM-as-a-Judge Evaluation"
authors:
  - Abel Yagubyan
published: "2026"
type: empirical-study
status: canonical

provenance:
  canonical_url: "https://arxiv.org/abs/2606.13685"
  doi: "10.48550/arXiv.2606.13685"
  retrieved_at: "2026-09-05"
  local_archive: "ChatGPT Project Sources: 2606.13685v1.pdf"
  sha256: ""
  license: "arXiv preprint; redistribution license not yet verified for public repo"

summary: >
  Repeats identical LLM-as-a-judge evaluations many times to measure stochastic instability, prompt sensitivity,
  position bias, and disagreement across judges. Single pairwise verdicts are often substantially noisier than their
  apparent precision suggests.

method:
  sample: "29 tasks spanning 10 categories; two OpenAI judge models; 50 pairwise and 50 pointwise trials per question"
  design: "Repeated-measures judge reliability study with temperature, prompt-template, and response-order ablations"
  measures: "Pairwise flip rate, pointwise scores, position bias, cross-judge agreement, prompt sensitivity, majority-vote reliability"
  important_limitations:
    - "Only two OpenAI judge models; cross-provider replication is explicitly missing"
    - "29-task sample is useful for reliability characterization but not a universal rate estimate"
    - "The 50-trial majority reference is an internal stability reference, not external ground truth"

claims_supported: []
claims_weakened: []
useful_quotes: []

what_it_establishes:
  - "A single LLM-judge call can be a noisy measurement."
  - "Across the studied judges, pairwise preferences flipped 13.6% on average; 28% of questions exceeded a 20% flip rate."
  - "Cross-judge agreement was 76% (kappa 0.51), and semantically equivalent prompt templates changed majority outcomes in 25% of tested cases."
  - "In this dataset, roughly 11 repeated trials were needed on average to recover the 50-trial majority verdict with 95% probability."
what_it_does_not_establish:
  - "That all frontier judges have the same instability."
  - "That repeated majority voting produces factual truth."

used_in: []
notes:
  - "Useful warning against letting one critic call become a binary quality gate."
```
