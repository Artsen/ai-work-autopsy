# EVD-0119 — Relative standalone capability strongly moderated human-AI synergy

```yaml
id: EVD-0119
source_id: vaccaro-2024-human-ai-synergy-meta-analysis
status: reviewed
type: meta-analytic-result
title: "Combinations gained when humans were stronger alone and lost when AI was stronger alone"

locator:
  pages: []
  section: "Heterogeneity of human-AI synergy"
  figure_or_table: "Figure 2"

source_fingerprint: ""

source_statement: >
  Relative human-versus-AI standalone performance strongly moderated synergy. When humans alone outperformed AI alone, the
  combined system had a positive pooled synergy effect (g=0.46, 95% CI 0.28 to 0.66). When AI alone outperformed humans,
  the combined system lost relative to AI alone (g=-0.54, 95% CI -0.71 to -0.37).

what_was_measured_or_examined: >
  Meta-analytic moderation of human-AI synergy by which standalone actor, human or AI, performed better in each experiment.

authors_interpretation: >
  Effective human-AI system design depends in part on the relative strengths of the participants; adding a human to a stronger
  AI or adding AI to a stronger human does not have symmetric effects.

our_use: >
  Direct evidence that allocation should consider what each component actually contributes rather than assuming that more
  interaction or keeping a human nominally in the loop automatically improves the best available performance.

scope:
  population_or_domain: "Cross-domain experiments reporting human-alone, AI-alone, and combined performance"
  task_or_setting: "Experimental literature published 2020 through June 2023"
  model_or_tool: "Multiple AI systems"
  time_context: "Nature Human Behaviour meta-analysis published 2024"

caveats:
  - "Relative standalone performance is observed within study/task settings and is not always knowable prospectively."
  - "The result does not identify the causal mechanism of failed integration."
  - "The literature is heterogeneous and predates much current generative-AI evidence."
  - "The moderator does not imply a universal rule to automate whenever AI wins a benchmark."

does_not_show:
  - "That the stronger standalone actor should always receive the entire task."
  - "That human oversight has no value when AI standalone performance is higher."
  - "That relative capability can always be measured accurately before deployment."
  - "That a redesigned division of labor could not outperform the configurations in the included studies."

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
    criteria: "Relative-capability moderator, causal boundary, prospective-knowledge boundary, and automation overreach."
    result: pass
    reviewed_at: "2026-09-06"

related_claims: []
tags: [allocation, relative-capability, synergy, meta-analysis, routing]
```
