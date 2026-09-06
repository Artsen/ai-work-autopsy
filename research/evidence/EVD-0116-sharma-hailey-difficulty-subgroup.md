# EVD-0116 — HAILEY's empathy gain was larger for supporters reporting difficulty

```yaml
id: EVD-0116
source_id: sharma-2023-hailey-empathy
status: reviewed
type: experimental-result
title: "The empathy increase reached 38.9% in a self-identified difficulty subgroup"

locator:
  pages: []
  section: "Abstract; subgroup analysis"
  figure_or_table: "Figure 2"

source_fingerprint: ""

source_statement: >
  Among peer supporters who self-identified as having difficulty providing support, the randomized HAILEY condition produced
  a 38.9% increase in measured conversational empathy, larger than the 19.6% overall effect.

what_was_measured_or_examined: >
  Treatment heterogeneity for the conversational-empathy outcome by whether participants self-identified as experiencing
  difficulty providing support.

authors_interpretation: >
  The feedback system may be especially useful for people who find the underlying interpersonal task difficult.

our_use: >
  Adds another bounded example of heterogeneous AI benefit, but because the subgroup is self-identified and task-specific it
  should not be converted into a universal rule that novices, lower-skilled workers, or lower performers benefit more.

scope:
  population_or_domain: "TalkLife peer supporters self-identifying difficulty providing support"
  task_or_setting: "Text-based supportive conversations"
  model_or_tool: "HAILEY AI-in-the-loop feedback"
  time_context: "Nature Machine Intelligence study published 2023"

caveats:
  - "The subgroup is defined by self-identified difficulty, not a universal skill or experience measure."
  - "The result concerns empathy in this specific social-writing task."
  - "The study does not establish why the subgroup benefited more or whether the effect transfers to other tasks."

does_not_show:
  - "That AI benefits low-skilled workers more in general."
  - "That self-reported difficulty is equivalent to objective low performance."
  - "That the subgroup gain persists after AI feedback is removed."

extraction:
  actor: model
  model: "GPT-5.6 Sol"
  run_id: "issue-24-chatgpt-source-intake-20260906"
  source_fingerprint: ""
  extracted_at: "2026-09-06"

reviews:
  - actor: model
    model: "GPT-5.6 Sol"
    run_id: "issue-24-chatgpt-source-intake-20260906"
    blind_to_prior_reasoning: false
    source_fingerprint: ""
    criteria: "Subgroup definition, effect-size scope, moderator overgeneralization, and mechanism boundary."
    result: pass
    reviewed_at: "2026-09-06"

related_claims: []
tags: [heterogeneity, feedback, empathy, subgroup, experimental]
```
