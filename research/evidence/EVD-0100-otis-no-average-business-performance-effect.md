# EVD-0100 — AI business assistance did not produce a statistically distinguishable average performance gain

```yaml
id: EVD-0100
source_id: otis-2026-uneven-entrepreneurial-performance
status: reviewed
type: experimental-result
title: "Kenyan entrepreneurs: no statistically distinguishable average effect on revenues/profits"

locator:
  pages: []
  section: "Published abstract; Results"
  figure_or_table: ""

source_fingerprint: ""

source_statement: >
  In the randomized field experiment, the authors report that they were unable to reject the null hypothesis of no average
  treatment effect of access to the GPT-4-powered business assistant on firm revenues and profits.

what_was_measured_or_examined: >
  Small-business performance outcomes for Kenyan entrepreneurs randomly assigned to AI-business-assistant access versus
  the study's comparison condition over the field-experiment period.

authors_interpretation: >
  The absence of a positive average effect masks substantial heterogeneity in who benefited and who was harmed.

our_use: >
  This is a direct counterweight to treating access to a capable generative-AI assistant as an automatically positive
  intervention in open-ended real-world work. It supports keeping average outcome, subgroup heterogeneity, and mechanism
  separate rather than flattening them into one AI-productivity number.

scope:
  population_or_domain: "640 Kenyan entrepreneurs / microbusiness owners"
  task_or_setting: "Open-ended real-world business advice delivered through a GPT-4-powered assistant via WhatsApp"
  model_or_tool: "GPT-4-powered AI business assistant"
  time_context: "Field experiment conducted in 2023; final Management Science publication 2026"

caveats:
  - "Failure to reject a null average treatment effect is not proof that the true average effect is exactly zero."
  - "The result concerns revenues/profits/business performance in this field setting, not all useful outcomes of AI assistance."
  - "Average effects can conceal offsetting gains and harms across subgroups, which this same study reports."
  - "The setting involves entrepreneurial decision-making and advice implementation, not a standardized short knowledge-work task."

does_not_show:
  - "That generative AI has no effect on entrepreneurial performance."
  - "That AI assistance is generally useless for business owners."
  - "That the same average result applies in office, software, consulting, education, or other knowledge-work settings."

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
    criteria: "Primary-source wording, causal scope, null-result interpretation, and atomicity."
    result: pass
    reviewed_at: "2026-09-06"

related_claims: []
tags: [productivity, entrepreneurship, field-experiment, null-average-effect, heterogeneity]
```
