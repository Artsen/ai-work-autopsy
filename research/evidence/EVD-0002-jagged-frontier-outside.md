# EVD-0002 — AI reduced correctness on a task outside the tested capability frontier

```yaml
id: EVD-0002
source_id: dellacqua-2026-jagged-frontier
status: reviewed
type: experimental-result
title: "Outside-frontier consulting task: lower correctness with AI"

locator:
  pages: [2, 16]
  section: "Abstract; limitations/boundary conditions"
  figure_or_table: ""

source_statement: >
  On a complex managerial task selected to be outside GPT-4's tested capability frontier,
  participants using AI were 19% less likely to produce a correct solution than participants
  working without AI.

what_was_measured_or_examined: >
  Correctness on a managerial strategy task with an objectively correct recommendation.
  The task was designed so that simply handing the instructions to the model would not reliably solve it.

authors_interpretation: >
  Knowledge workers can over-rely on AI when the location of the capability frontier is not obvious,
  degrading combined human-machine performance.

our_use: >
  This is the ugly twin of EVD-0001 and a key reason the project needs a CHOOSE step. A model being
  excellent at neighboring tasks does not tell us that this task belongs to it.

scope:
  population_or_domain: "management consultants / knowledge workers"
  task_or_setting: "one complex managerial task selected as outside the frontier"
  model_or_tool: "GPT-4"
  time_context: "GPT-4-era capability boundary"

caveats:
  - "One deliberately selected outside-frontier task is not a map of all AI failure modes."
  - "The frontier is model- and time-dependent."
  - "The experiment's incentive structure emphasized quality within allocated time; other workplaces may differ."

does_not_show:
  - "That AI generally reduces knowledge-worker accuracy."
  - "That a later model would fail on the same task."

related_claims: []
tags: [overreliance, task-fit, jagged-frontier, accuracy, choose]
```
