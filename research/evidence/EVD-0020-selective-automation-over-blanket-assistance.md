# EVD-0020 — Selective automation nearly captured the value of the best policy

```yaml
id: EVD-0020
source_id: agarwal-2026-designing-human-ai-collaboration
status: reviewed

type: experimental-result

title: "Direct AI assistance added negligible value beyond selective automation in the fact-checking experiment"

locator:
  pages: [2, 4]
  section: "Abstract; Introduction / policy validation"
  figure_or_table: "Second-stage policy validation discussed in introduction"

source_statement: >
  The paper reports that the optimal policy automates cases where AI is confident and delegates uncertain cases to
  humans while disclosing the AI prediction. In the experiment, this Full Disclosure + Automation policy was
  statistically indistinguishable from a simpler policy that automated confident cases and sent the rest to humans
  without AI assistance; the authors characterize the incremental benefit of assisting humans with AI predictions
  beyond selective automation as negligible in this setting.

what_was_measured_or_examined: >
  A preregistered fact-checking experiment estimated human responses to AI probability assessments, then predicted
  and experimentally validated the performance of five human-AI allocation policies.

authors_interpretation: >
  Human-AI system design should choose automation, delegation, and disclosure policies based on the information
  structure and human behavioral response rather than assuming blanket AI assistance is optimal.

our_use: >
  Strong evidence that COLLABORATE should not be interpreted as the "advanced" or preferred mode. CHOOSE may
  rationally select routing/automation instead of sustained human-AI interaction.

scope:
  population_or_domain: "Online participants performing binary fact-checking/classification"
  task_or_setting: "AI probability predictions plus human private signals"
  model_or_tool: "Predictive AI used in the study; exact implementation should remain source-specific"
  time_context: "Working paper revised August 2026"

caveats:
  - "Binary classification setting, not open-ended generative work."
  - "Optimal policy depends on task-specific human/AI information and error structure."
  - "Negligible incremental assistance here is not a universal anti-collaboration result."

does_not_show:
  - "That humans should generally be excluded from AI-assisted work."
  - "That selective automation dominates collaboration in writing, coding, research, or creative work."

related_claims: []
tags: [CHOOSE, COLLABORATE, allocation, selective-automation, calibration]
```
