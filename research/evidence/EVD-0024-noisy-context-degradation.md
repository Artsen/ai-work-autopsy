# EVD-0024 — Plausible distractors can sharply degrade modern reasoning models

```yaml
id: EVD-0024
source_id: lee-2026-noisybench
status: reviewed

type: experimental-result

title: "Modern reasoning models lose substantial performance under contextual distractors"

locator:
  pages: [1]
  section: "Abstract; Introduction"
  figure_or_table: "Table 1 contains clean-versus-noise comparisons; verify exact version before manuscript use"

source_statement: >
  NoisyBench evaluates modern reasoning models across 11 datasets with random documents, irrelevant chat history,
  and hard-negative distractors. The authors report performance drops of up to 80% in evaluated models and find that
  contextual noise can misdirect reasoning rather than merely increase token cost.

what_was_measured_or_examined: >
  Task performance on RAG, reasoning, alignment, and tool-use tasks under clean versus controlled noisy-context conditions.

authors_interpretation: >
  Sanitized context benchmarks overstate real-world robustness; models need mechanisms that identify and suppress
  irrelevant or misleading contextual information.

our_use: >
  Strong modern support for GROUND meaning context selection rather than context accumulation. The existence of a
  huge context window is not an instruction to lovingly fill the whole bastard.

scope:
  population_or_domain: "11 benchmark datasets across RAG/reasoning/alignment/tool use"
  task_or_setting: "Controlled contextual distractors"
  model_or_tool: "Modern reasoning models including Gemini 2.5 Pro and multiple DeepSeek/Qwen variants in uploaded v1"
  time_context: "Uploaded local copy: arXiv v1, January 2026"

caveats:
  - "Constructed benchmark noise may not match naturally occurring project context."
  - "Exact model-level percentages are version-sensitive; the project currently has v1 while DR-0001 referenced a later revision."

does_not_show:
  - "That a specific token count is universally too much context."
  - "That summarization/RAG/context engineering automatically fixes distractor sensitivity."

related_claims: []
tags: [GROUND, context, distractors, long-context, robustness]
```
