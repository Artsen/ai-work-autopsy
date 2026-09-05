# EVD-0022 — More agents do not reliably beat strong single-agent baselines

```yaml
id: EVD-0022
source_id: zhang-2025-stop-overvaluing-mad
status: reviewed

type: experimental-result

title: "Multi-agent debate often failed to beat CoT/self-consistency despite greater inference cost"

locator:
  pages: [1, 2]
  section: "Abstract; Introduction"
  figure_or_table: "Detailed heterogeneous-model comparisons appear in later results tables"

source_statement: >
  Across five representative multi-agent-debate methods, nine benchmarks, and four foundation models, the paper
  reports that multi-agent debate often fails to outperform simpler single-agent baselines such as chain-of-thought
  and self-consistency while using substantially more inference-time computation. Heterogeneous-model variants
  improve several debate methods, but the improvement is not universal.

what_was_measured_or_examined: >
  Comparative benchmark performance, robustness, and inference efficiency of representative multi-agent debate
  protocols versus stronger single-agent baselines, plus homogeneous-versus-heterogeneous model configurations.

authors_interpretation: >
  The field has overvalued multi-agent debate partly because evaluations used weak baselines and narrow setups;
  model heterogeneity is a useful design variable but requires systematic evaluation.

our_use: >
  Direct counterevidence to a naive verification strategy in which extra agents are assumed to produce extra safety.
  Every additional reviewer has to earn its cost against a simpler baseline.

scope:
  population_or_domain: "LLM benchmark tasks across knowledge, reasoning, math/programming-style domains"
  task_or_setting: "Multi-agent debate/discussion at inference time"
  model_or_tool: "Four foundation-model backbones evaluated in v3"
  time_context: "arXiv v3, June 2025"

caveats:
  - "Benchmark results are not direct workplace review-cost measurements."
  - "The paper's heterogeneity claim is stronger than the evidence needed for our narrower conclusion; do not treat it as proof that cross-family review is always superior."

does_not_show:
  - "That debate never works."
  - "That a particular heterogeneous review configuration is optimal for professional artifacts."

related_claims: []
tags: [VERIFY, COLLABORATE, multi-agent, debate, reviewer-independence, efficiency]
```
