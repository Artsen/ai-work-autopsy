# EVD-0031 — The useful auditor depends on the failure mode, not just model strength or family

```yaml
id: EVD-0031
source_id: wang-2026-chain-of-models
status: reviewed

type: experimental-result

title: "Cross-model audit effectiveness was bias-specific and standalone strength did not predict reviewer quality"

locator:
  pages: [1, 2]
  section: "Abstract; Introduction; results summary"
  figure_or_table: "Per-bias auditor results and selector comparison in the main results"

source_statement: >
  Across nine models from six families, no single auditor performs best across all tested biases. GPT-4o leads on
  bandwagon, authority, and distraction, but performs worse than the no-audit baseline on one sycophancy slice where
  GLM-5 is strongest. A calibrated per-bias selector reaches 0.884 accuracy versus 0.824 for the strongest fixed
  auditor and 0.805 for no audit.

what_was_measured_or_examined: >
  A second model receives the original task plus the first model's reasoning trace and answer, then audits the judgment
  under bandwagon, authority, distraction, and sycophancy manipulations.

authors_interpretation: >
  Functional diversity and empirically calibrated audit effectiveness matter more than simply choosing the strongest
  model or a different family everywhere.

our_use: >
  Sharpens "use another AI" into something testable: reviewer independence is functional, not cosmetic. Different logo,
  different window, or different model family is not enough if the reviewer shares the same blind spot.

scope:
  population_or_domain: "Factual and preference-judging benchmarks with injected cognitive-bias cues"
  task_or_setting: "Sequential cross-model reasoning-trace audit"
  model_or_tool: "Nine models from six families"
  time_context: "arXiv v1 May 2026"

caveats:
  - "Preprint."
  - "Selector assumes the bias type is known and must be recalibrated for deployment domain."
  - "Single-turn judging; no RAG/tool/multiturn workplace artifacts."
  - "Sequential auditing adds substantial latency."

does_not_show:
  - "That different-family review is generally superior."
  - "That reviewer errors are statistically independent."

related_claims: []
tags: [VERIFY, reviewer-selection, cross-model, correlated-errors, calibration]
```
