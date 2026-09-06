# EVD-0118 — Human-AI synergy varied materially by task type

```yaml
id: EVD-0118
source_id: vaccaro-2024-human-ai-synergy-meta-analysis
status: reviewed
type: meta-analytic-result
title: "Decision tasks showed pooled synergy losses; creation tasks fared comparatively better"

locator:
  pages: []
  section: "Heterogeneity of human-AI synergy"
  figure_or_table: "Figure 2 and supplementary moderator analyses"

source_fingerprint: ""

source_statement: >
  Task type significantly moderated human-AI synergy in the meta-analysis. Decision tasks had a significantly negative pooled
  synergy effect (g=-0.27, 95% CI -0.44 to -0.10), while creation tasks had a positive but individually non-significant pooled
  estimate (g=0.19, 95% CI -0.09 to 0.48). The difference between the task categories was statistically significant.

what_was_measured_or_examined: >
  Meta-analytic moderation of the combined-system-versus-best-standalone performance effect by whether experiments involved
  finite-option decision tasks or open-response creation tasks.

authors_interpretation: >
  Task structure is an important determinant of when human-AI combinations lose or gain relative to standalone performance,
  and creation tasks may be a more promising setting for future synergy research.

our_use: >
  Strengthens the project's refusal to treat collaboration value as occupation-level or configuration-level constant. It also
  shows why a positive-looking average for one task family should not be converted into a universal allocation rule.

scope:
  population_or_domain: "Cross-domain human-AI experimental literature"
  task_or_setting: "Decision versus creation tasks in studies published 2020 through June 2023"
  model_or_tool: "Multiple AI systems"
  time_context: "Nature Human Behaviour meta-analysis published 2024"

caveats:
  - "The creation-task pooled estimate was not itself statistically distinguishable from zero."
  - "Task categories are coarse and contain heterogeneous underlying activities."
  - "The review predates much current generative-AI deployment evidence."
  - "Task type is a moderator, not a deterministic routing rule."

does_not_show:
  - "That creation tasks always benefit from human-AI collaboration."
  - "That decision tasks should always be automated."
  - "That task type alone determines the best allocation."
  - "That the same moderator magnitude applies to modern frontier generative AI."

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
    criteria: "Moderator estimate, creation-arm non-significance, coarse-category boundary, and routing overreach."
    result: pass
    reviewed_at: "2026-09-06"

related_claims: []
tags: [allocation, task-fit, synergy, meta-analysis, heterogeneity]
```
