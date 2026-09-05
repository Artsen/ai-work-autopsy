# EVD-0033 — A single LLM-judge call can be a noisy measurement

```yaml
id: EVD-0033
source_id: yagubyan-2026-coin-flip-judge
status: reviewed

type: experimental-result

title: "Repeated identical LLM judgments frequently changed verdict"

locator:
  pages: [1, 2]
  section: "Abstract; Introduction"
  figure_or_table: "Reliability curve and prompt/temperature ablations later in paper"

source_statement: >
  Across 29 tasks and two OpenAI judge models, repeated pairwise preferences flip 13.6% on average; 28% of questions
  exceed a 20% flip rate and one reaches 56%. Cross-judge agreement is 76% (kappa 0.51), semantically equivalent
  prompt templates change majority outcomes in 25% of tested cases, and deterministic decoding reduces but does not
  eliminate inconsistency. In this dataset, 11 repeated trials are needed on average to recover the 50-trial reference
  majority with 95% probability.

what_was_measured_or_examined: >
  Fifty repeated pairwise and pointwise evaluation trials under fixed candidate responses, plus prompt-template,
  temperature, and order sensitivity analyses.

authors_interpretation: >
  High-stakes LLM judging should report uncertainty and use repeated/aggregated evaluation rather than treating a single
  stochastic verdict as a stable measurement.

our_use: >
  The critic's verdict itself needs verification. One independent-review call should flag a region for attention, not
  become a binary oracle simply because it arrived from a separate window.

scope:
  population_or_domain: "29 evaluation tasks across 10 categories"
  task_or_setting: "LLM-as-a-judge pairwise/pointwise evaluation"
  model_or_tool: "GPT-4o-mini and GPT-4.1-mini"
  time_context: "arXiv v1 April 2026"

caveats:
  - "Only two judges from one provider."
  - "The 50-trial majority is a stability reference, not external factual ground truth."
  - "Reported flip rates should not be generalized to all current judges."

does_not_show:
  - "That 11 repeats is a universal evaluation prescription."
  - "That majority voting makes a biased judge correct."

related_claims: []
tags: [VERIFY, llm-judge, reliability, uncertainty, repeated-review]
```
