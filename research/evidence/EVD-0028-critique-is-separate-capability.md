# EVD-0028 — Generation skill does not fully predict critique/correction skill

```yaml
id: EVD-0028
source_id: lin-2024-criticbench
status: reviewed

type: experimental-result

title: "Critique and correction are distinct capabilities with task- and pairing-dependent performance"

locator:
  pages: [1552]
  section: "Abstract"
  figure_or_table: "Figure 1 summarizes G/Q/C knowledge consistency"

source_statement: >
  CriticBench evaluates 17 LLMs across 15 datasets in five reasoning domains and finds generation, critique, and
  correction capabilities related but non-identical. Critique-focused training improves critique performance;
  correction effectiveness varies by task; and inter-model patterns show stronger models usually critique weaker
  models better while weaker models can sometimes outperform stronger models at self-critique.

what_was_measured_or_examined: >
  Correctness on the same underlying problems when models generate answers, critique reasoning, and correct errors,
  including cross-model reviewer/producer pairings.

authors_interpretation: >
  Critical reasoning should be evaluated independently rather than inferred from general generation performance.

our_use: >
  Reviewer selection is a capability-matching problem. "Use the smartest model" is not enough; the reviewing task
  itself needs evidence/calibration.

scope:
  population_or_domain: "15 reasoning datasets across math, commonsense, symbolic, coding, and algorithmic tasks"
  task_or_setting: "Generation/critique/correction benchmark"
  model_or_tool: "17 LLMs evaluated in 2024"
  time_context: "Findings of ACL 2024"

caveats:
  - "Benchmark reasoning errors are cleaner than real professional artifacts."
  - "Model rankings may age rapidly."

does_not_show:
  - "That a particular current model is the best general reviewer."
  - "That critique benchmark accuracy equals real-world review recall."

related_claims: []
tags: [VERIFY, critique, correction, reviewer-selection]
```
