# EVD-0021 — AI predictions did not improve average radiologist performance

```yaml
id: EVD-0021
source_id: agarwal-2026-radiology
status: reviewed

type: experimental-result

title: "Radiology experiment favored conditional routing over routine AI-assisted human judgment"

locator:
  pages: [2]
  section: "Abstract"
  figure_or_table: "Detailed treatment and allocation analyses appear later in the paper"

source_statement: >
  In the professional-radiologist information experiment, providing AI predictions did not improve performance on
  average, while providing additional contextual information did. The authors report that radiologists underweighted
  AI predictions while also treating their own information and AI information as more independent than they were.
  Under the estimated environment, the optimal collaboration design delegates cases either to humans or AI but rarely
  to AI-assisted humans unless those belief-updating errors can be corrected.

what_was_measured_or_examined: >
  Professional radiologists made diagnostic/classification decisions under experimentally varied information sets,
  allowing the researchers to estimate how AI predictions and contextual information were incorporated.

authors_interpretation: >
  Human-AI complementarity depends not only on each side's raw accuracy but on whether humans correctly combine
  correlated information sources.

our_use: >
  A second, independent reason to demote COLLABORATE from moral center to allocation option. More information and
  more human-AI interaction can fail when the combined system integrates signals badly.

scope:
  population_or_domain: "Professional radiologists"
  task_or_setting: "Diagnostic/classification decisions with AI predictions and contextual information"
  model_or_tool: "Predictive radiology AI; preserve source-specific implementation when writing claims"
  time_context: "NBER working paper revised August 2026"

caveats:
  - "Highly structured expert domain."
  - "Does not directly study generative LLM collaboration."
  - "Optimal routing conclusion is conditional on the estimated behavior/information structure."

does_not_show:
  - "That human-AI teams are generally worse than either humans or AI."
  - "That contextual information always matters more than model predictions."

related_claims: []
tags: [CHOOSE, COLLABORATE, allocation, expertise, radiology, belief-updating]
```
