# EVD-0003 — Experienced developers misjudged whether AI was making them faster

```yaml
id: EVD-0003
source_id: metr-2025-experienced-oss-devs
status: reviewed
type: experimental-result
title: "Perceived speedup versus measured slowdown"

locator:
  pages: [1, 2, 3]
  section: "Abstract; Introduction"
  figure_or_table: "Figure 1"

source_statement: >
  In an RCT involving 16 experienced open-source developers and 246 real repository tasks,
  developers forecast that AI would reduce task time by 24% and later estimated that it had
  reduced time by 20%, while measured completion time was 19% longer when AI use was allowed.

what_was_measured_or_examined: >
  Task completion time on pre-defined real issues in mature repositories familiar to the participants.
  Tasks were randomized to AI-allowed or AI-disallowed conditions.

authors_interpretation: >
  The study reveals a substantial disconnect between perceived and measured productivity in this setting.

our_use: >
  This is direct evidence for "measure the work, not the vibes." It also warns us not to use our own
  subjective sense of being faster with AI as proof that the workflow is actually better.

scope:
  population_or_domain: "16 experienced open-source developers"
  task_or_setting: "246 real tasks in mature repositories; average participant familiarity about 5 years"
  model_or_tool: "primarily Cursor Pro with Claude 3.5/3.7 Sonnet"
  time_context: "February-June 2025 frontier tools"

caveats:
  - "Small participant count despite a larger task count."
  - "Highly experienced developers working in repositories they knew unusually well."
  - "Results are explicitly tied to early-2025 tools and this setting."

does_not_show:
  - "That AI slows software developers in general."
  - "That newer models or different scaffolds have the same effect."

related_claims: []
tags: [productivity, measurement, perception, software, verify]
```
