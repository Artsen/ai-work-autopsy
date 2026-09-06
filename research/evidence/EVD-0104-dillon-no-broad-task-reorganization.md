# EVD-0104 — Individual AI provision did not measurably reorganize the broader task mix

```yaml
id: EVD-0104
source_id: dillon-2025-shifting-work-patterns
status: reviewed
type: experimental-result
title: "Cross-firm field experiment: local time savings without detected shifts in task quantity or composition"

locator:
  pages: []
  section: "NBER abstract / revised headline results"
  figure_or_table: ""

source_fingerprint: ""

source_statement: >
  Apart from individual time savings, the authors report that they did not detect shifts in the quantity or composition of
  workers' tasks resulting from individual-level generative-AI provision during the experiment.

what_was_measured_or_examined: >
  Changes in observable work patterns and task composition across a six-month randomized field experiment spanning 66 firms
  and 7,137 knowledge workers.

authors_interpretation: >
  Individual access to an integrated copilot changed some behaviors that workers could alter independently, but did not by
  itself produce broad work reorganization over the study horizon.

our_use: >
  This gives the project direct evidence for separating local efficiency from organizational transformation. A worker can save
  time inside an existing workflow without the organization changing what work exists, how it is coordinated, or how value is
  produced.

scope:
  population_or_domain: "7,137 knowledge workers across 66 firms"
  task_or_setting: "Ordinary email, meeting, and document workflows"
  model_or_tool: "Integrated generative-AI workplace assistant / Microsoft 365 Copilot"
  time_context: "Six-month field experiment; NBER revision November 2025"

caveats:
  - "Failure to detect broad task-composition changes over six months is not proof that no organizational effect existed."
  - "The intervention was individual-level tool provision, not a coordinated redesign of teams, incentives, workflows, or management processes."
  - "Administrative/application telemetry may miss some changes in output quality, informal coordination, or downstream business value."
  - "Organizational effects may require longer time horizons or complementary process changes."

does_not_show:
  - "That generative AI cannot transform organizations."
  - "That local time savings have no economic value."
  - "That the quantity/composition of all forms of work stayed exactly unchanged."
  - "That a firm-level AI redesign would produce the same result as individual copilot access."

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
    criteria: "Detection-versus-absence wording, treatment-level scope, organizational-generalization boundary, and atomicity."
    result: pass
    reviewed_at: "2026-09-06"

related_claims: []
tags: [organization, workflow, task-composition, field-experiment, transformation, copilot]
```
