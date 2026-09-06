# EVD-0121 — Lower initial performers received larger quality gains in the writing task

```yaml
id: EVD-0121
source_id: noy-2023-generative-ai-writing-productivity
status: reviewed
type: experimental-result
title: "ChatGPT compressed the performance distribution by benefiting lower initial performers more"

locator:
  pages: []
  section: "Heterogeneity and performance-distribution results"
  figure_or_table: ""

source_fingerprint: ""

source_statement: >
  The randomized experiment found larger quality improvements among participants who performed worse on the initial task,
  narrowing the observed output-quality distribution under ChatGPT access.

what_was_measured_or_examined: >
  Heterogeneity in treatment effects on evaluator-rated writing quality by participants' initial task performance.

authors_interpretation: >
  ChatGPT reduced performance inequality in the studied writing task by helping lower initial performers more, while changing
  the composition of effort from rough drafting toward idea generation and editing.

our_use: >
  Adds another bounded example in which lower baseline performers gain more, but must be read alongside Otis and other studies
  where the direction differs. The cross-study lesson is conditional heterogeneity, not a universal novice-benefit law.

scope:
  population_or_domain: "College-educated professionals in the randomized writing experiment"
  task_or_setting: "Short occupation-specific writing tasks"
  model_or_tool: "ChatGPT"
  time_context: "Science study published 2023"

caveats:
  - "Baseline performance on one writing task is not a general worker-skill measure."
  - "The result concerns immediate evaluator-rated output quality."
  - "The task was unusually bounded relative to many real workplace knowledge tasks."

does_not_show:
  - "That AI generally benefits lower-skilled workers more."
  - "That performance compression persists in long-run work or wages."
  - "That lower initial performers gained durable unaided skill."
  - "That expertise ceased to matter in the assisted condition."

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
    criteria: "Moderator definition, distributional interpretation, durable-skill boundary, and cross-study overgeneralization."
    result: pass
    reviewed_at: "2026-09-06"

related_claims: []
tags: [heterogeneity, baseline-performance, writing, experimental, inequality]
```
