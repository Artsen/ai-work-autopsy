# EVD-0109 — Adding summaries to highlighting reduced the efficiency advantage of highlighting alone

```yaml
id: EVD-0109
source_id: nielsen-2024-building-better-lawyer
status: reviewed
type: experimental-result
title: "Law students: combined summary+highlighting was less efficient than highlighting alone"

locator:
  pages: []
  section: "Abstract; main experimental results"
  figure_or_table: ""

source_fingerprint: ""

source_statement: >
  The experiment reports that providing AI-generated summaries together with AI-generated highlighting improved efficiency
  relative to no AI assistance, but not as much as highlighting alone.

what_was_measured_or_examined: >
  Relative efficiency across experimentally assigned no-AI, summary-only, highlighting-only, and combined-assistance conditions.

authors_interpretation: >
  More AI output is not necessarily more useful; the optimal assistance configuration can require task-specific fine-tuning.

our_use: >
  This is unusually direct evidence against an additive-assistance assumption. A second AI feature did not simply stack value
  on top of the useful feature, reinforcing that workflow/interface design should be tested rather than maximized by default.

scope:
  population_or_domain: "206 law students"
  task_or_setting: "Private-law complaint analysis"
  model_or_tool: "Combined AI-generated summaries and text highlighting"
  time_context: "Journal publication 2024"

caveats:
  - "The result compares specific implementations in one task and does not establish a general cognitive-overload mechanism."
  - "Less efficient than highlighting alone does not mean the combined condition was harmful relative to no assistance."
  - "The study does not identify a universal rule for how many AI features or outputs an interface should expose."

does_not_show:
  - "That combining AI features is generally counterproductive."
  - "That summaries caused distraction or overload as a proven mechanism."
  - "That minimal interfaces are always superior to feature-rich ones."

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
    criteria: "Relative-condition wording, additive-value inference boundary, and mechanism-overreach check."
    result: pass
    reviewed_at: "2026-09-06"

related_claims: []
tags: [legal-work, interface, assistance-design, feature-combination, experimental]
```
