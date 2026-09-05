# EVD-0005 — AI assistance showed signs of durable learning, not only momentary substitution

```yaml
id: EVD-0005
source_id: brynjolfsson-2023-generative-ai-at-work
status: reviewed
type: observational-result
title: "Outage-period performance suggests some learning persisted without AI suggestions"

locator:
  pages: [5]
  section: "Mechanism findings"
  figure_or_table: ""

source_statement: >
  During periods when the AI system stopped supplying suggestions, previously exposed workers
  still performed above their pre-AI baseline. The gains during outages were larger among workers
  with more prior exposure to the assistant or higher adherence to its recommendations.

what_was_measured_or_examined: >
  Worker productivity during software outages, using prior exposure and recommendation adherence
  to investigate whether benefits persisted when AI assistance temporarily disappeared.

authors_interpretation: >
  The pattern is suggestive evidence that workers learned from the AI rather than receiving only
  transient output assistance.

our_use: >
  Important counterweight to the "AI necessarily causes skill atrophy" story. Depending on workflow,
  AI may sometimes transfer useful patterns to the human instead of merely replacing their effort.

scope:
  population_or_domain: "customer-support agents"
  task_or_setting: "support chats during assistant outages"
  model_or_tool: "workplace generative-AI assistant"
  time_context: "2023"

caveats:
  - "The authors describe the evidence as suggestive, not definitive proof of learning."
  - "The domain involved repeated, patterned work where best practices can plausibly transfer."

does_not_show:
  - "That AI use generally improves human skill."
  - "That learning persists indefinitely."

related_claims: []
tags: [learning, skill, cognition, augmentation, compound]
```
