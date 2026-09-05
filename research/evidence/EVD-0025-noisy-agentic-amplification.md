# EVD-0025 — Agentic workflows can amplify noisy-context errors

```yaml
id: EVD-0025
source_id: lee-2026-noisybench
status: reviewed

type: experimental-result

title: "Tools and multi-step planning made several models more vulnerable under noisy conditions"

locator:
  pages: [5]
  section: "Agentic Workflow Results"
  figure_or_table: "Figure 2"

source_statement: >
  In NoisyBench's agentic comparisons, tools improve performance in clean conditions but agentic workflows perform
  worse than their underlying reasoning-model baselines under several noisy conditions. The authors attribute this to
  overtrust in tool/context signals, error propagation through multi-step planning, and contaminated tool routing that
  accumulates additional irrelevant information.

what_was_measured_or_examined: >
  Base reasoning-model performance versus agentic tool-using workflows under clean and noisy context conditions.

authors_interpretation: >
  Agentic scaffolding can magnify contextual-noise failures because erroneous partial hypotheses and tool outputs are
  reintroduced into later planning steps.

our_use: >
  Important warning for our own multi-agent/research pipeline: orchestration does not average errors away by default.
  Every additional loop can be an error amplifier if contaminated state is allowed to re-enter downstream decisions.

scope:
  population_or_domain: "NoisyBench agentic benchmark conditions"
  task_or_setting: "Tool-using multi-step workflows"
  model_or_tool: "Qwen/DeepSeek reasoning backbones in the uploaded study"
  time_context: "arXiv v1 January 2026"

caveats:
  - "Agent implementations and models are benchmark-specific."
  - "Does not imply tools/agents are generally worse; clean-condition performance improved."

does_not_show:
  - "That multi-agent systems should be avoided."
  - "That independent verification agents necessarily share the same amplification mechanism."

related_claims: []
tags: [GROUND, VERIFY, agents, context, error-propagation]
```
