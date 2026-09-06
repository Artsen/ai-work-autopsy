# EVD-0101 — AI business-assistance effects reversed across baseline-performance groups

```yaml
id: EVD-0101
source_id: otis-2026-uneven-entrepreneurial-performance
status: reviewed
type: experimental-result
title: "Kenyan entrepreneurs: lower baseline performers worsened while higher performers may have benefited"

locator:
  pages: []
  section: "Published abstract; Results"
  figure_or_table: ""

source_fingerprint: ""

source_statement: >
  The published study reports that the treatment effect for entrepreneurs who were low performing at baseline was more than
  0.20 standard deviations lower than for initial high performers. Subsample analyses report that lower performers did nearly
  10% worse with the AI assistant, while higher performers may have benefited by more than 15%.

what_was_measured_or_examined: >
  Heterogeneous treatment effects of randomized AI-assistant access on firm performance, stratified by entrepreneurs' baseline
  business performance.

authors_interpretation: >
  Generative-AI assistance can produce uneven and unexpected real-world effects; who benefits depends on more than simply
  having access to the same model.

our_use: >
  This is important counterevidence to any simple rule that lower-skill or lower-performing workers necessarily gain more from
  AI. Alongside customer-support evidence where novices gained more, it supports the narrower conclusion that worker-effect
  heterogeneity is itself task- and workflow-dependent.

scope:
  population_or_domain: "640 Kenyan entrepreneurs / microbusiness owners"
  task_or_setting: "Open-ended business decisions and advice implementation"
  model_or_tool: "GPT-4-powered AI business assistant"
  time_context: "Field experiment conducted in 2023; final Management Science publication 2026"

caveats:
  - "The exact subgroup percentages are subsample/heterogeneity estimates and are more fragile than the randomized average-treatment comparison."
  - "Baseline business performance is not interchangeable with a universal construct such as intelligence, expertise, education, or occupational skill."
  - "The result should be interpreted with the study's own mechanism analysis rather than as evidence that AI inherently favors stronger workers."
  - "Earlier working-paper versions reported somewhat different subgroup magnitudes; this record uses the final published/revised wording."

does_not_show:
  - "That AI generally harms novices or low-skilled workers."
  - "That high performers always benefit more from AI."
  - "That baseline performance alone causally determines the treatment response."
  - "That the same heterogeneity direction should appear in structured customer support or coding tasks."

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
    criteria: "Primary-source wording, subgroup-result scope, version consistency, and anti-universalization check."
    result: pass
    reviewed_at: "2026-09-06"

related_claims: []
tags: [heterogeneity, entrepreneurship, baseline-performance, field-experiment, worker-differences]
```
