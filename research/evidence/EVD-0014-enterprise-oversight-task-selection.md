# EVD-0014 — Lower human review correlated with higher productivity in selected enterprise cases, but task selection is a major confound

```yaml
id: EVD-0014
source_id: stanford-2026-enterprise-ai-playbook
status: reviewed
type: observational-result
title: "Escalation-based oversight showed higher median gains, with explicit task-selection caveat"

locator:
  pages: [29, 30, 32]
  section: "Chapter 3 — How much human oversight is optimal?"
  figure_or_table: "Figure 6"

source_statement: >
  In the report's selected successful cases, escalation-based models in which AI handled 80%+ autonomously and humans reviewed
  exceptions showed a reported median productivity gain of 71%, versus 30% for approval models where humans reviewed every output.
  The authors explicitly note that this partly reflects task selection: escalation was used for high-volume, recoverable work while
  approval/collaboration served higher-stakes or regulated work.

what_was_measured_or_examined: >
  Cross-case classification of human-in-the-loop patterns and reported productivity outcomes among successful enterprise deployments.

authors_interpretation: >
  Human oversight should be designed around error tolerance, regulation, and task complexity rather than treated as a universal constant.

our_use: >
  Supports risk-tiered verification and exception-based review as a practical design pattern, while simultaneously warning us not to
  claim that "less human review causes more productivity."

scope:
  population_or_domain: "selected successful enterprise AI deployments"
  task_or_setting: "mixed enterprise workflows"
  model_or_tool: "mixed systems"
  time_context: "2025-2026 deployments"

caveats:
  - "Non-randomized cross-case comparison."
  - "Strong task-selection confounding."
  - "Success-selected sample."

does_not_show:
  - "That escalation review is causally superior to approval review."
  - "That high-stakes work should use less human oversight."

related_claims: []
tags: [oversight, escalation, risk, verification, enterprise, verify]
```
