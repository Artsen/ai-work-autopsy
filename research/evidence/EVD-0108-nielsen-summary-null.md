# EVD-0108 — AI-generated legal summaries did not improve measured performance

```yaml
id: EVD-0108
source_id: nielsen-2024-building-better-lawyer
status: reviewed
type: experimental-result
title: "Law students: AI-generated complaint summaries produced no change in measured performance"

locator:
  pages: []
  section: "Abstract; main experimental results"
  figure_or_table: ""

source_fingerprint: ""

source_statement: >
  In the same law-student experiment, providing AI-generated summaries of legal complaints produced no change in the reported
  performance metrics relative to the comparison condition.

what_was_measured_or_examined: >
  Completion-time and quality outcomes under an experimentally assigned AI-summary condition for private-law complaint tasks.

authors_interpretation: >
  AI support is not uniformly useful across output forms; generic summarization did not produce the efficiency gain observed
  for source-text highlighting.

our_use: >
  This is a clean warning against treating more generated content as automatically better assistance. Interface/output form
  can dominate the simple question of whether AI is present.

scope:
  population_or_domain: "206 law students"
  task_or_setting: "Private-law complaint analysis"
  model_or_tool: "AI-generated one-sentence summaries"
  time_context: "Journal publication 2024"

caveats:
  - "A null result for this summary design and legal task is not evidence that summarization is generally ineffective."
  - "The study evaluates one bounded legal workflow and specific generated summaries."
  - "No performance change does not imply participants ignored the summaries or that the summaries had no cognitive effect."

does_not_show:
  - "That AI summarization is useless in other legal or knowledge-work settings."
  - "That summaries cannot help when source material is longer, less structured, or harder to navigate."
  - "That the same result applies to interactive summarization or retrieval-grounded systems."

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
    criteria: "Null-result wording, assistance-form scope, and anti-universalization check."
    result: pass
    reviewed_at: "2026-09-06"

related_claims: []
tags: [legal-work, summarization, null-result, interface, experimental]
```
