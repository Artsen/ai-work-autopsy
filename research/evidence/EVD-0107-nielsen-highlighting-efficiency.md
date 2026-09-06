# EVD-0107 — AI highlighting sped legal task completion without detected quality loss

```yaml
id: EVD-0107
source_id: nielsen-2024-building-better-lawyer
status: reviewed
type: experimental-result
title: "Law students: AI-generated highlighting reduced completion time by about 30% without measured quality decline"

locator:
  pages: []
  section: "Abstract; main experimental results"
  figure_or_table: ""

source_fingerprint: ""

source_statement: >
  In an experiment with 206 law students, AI-generated highlighting within legal complaints reduced task completion time by
  about 30% compared with no AI assistance, with no detected reduction in the study's measured quality indicators.

what_was_measured_or_examined: >
  Completion time and quality indicators for bounded private-law complaint-analysis tasks under experimentally assigned
  AI-assistance conditions.

authors_interpretation: >
  Specific AI assistance can substantially improve legal-work efficiency when the interface surfaces useful source material
  rather than merely adding generated text.

our_use: >
  This is direct evidence that assistance design matters. The useful intervention was not generic AI access but a particular
  representation of source text that helped users focus attention while preserving the underlying document.

scope:
  population_or_domain: "206 law students"
  task_or_setting: "Private-law complaint analysis"
  model_or_tool: "AI-generated text highlighting"
  time_context: "Journal publication 2024"

caveats:
  - "Law students are not practicing attorneys, and the task is narrower than real legal practice."
  - "The study's quality measures cannot establish that every legally relevant downstream risk was unchanged."
  - "The intervention is a specific highlighting output, not unrestricted conversational LLM assistance."

does_not_show:
  - "That AI highlighting is optimal for every legal or knowledge-work task."
  - "That all AI interfaces preserve quality while improving speed."
  - "That a 30% time reduction translates directly into 30% higher professional productivity or client value."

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
    criteria: "Experimental comparison, speed-versus-quality distinction, participant/task scope, and interface-specificity check."
    result: pass
    reviewed_at: "2026-09-06"

related_claims: []
tags: [legal-work, interface, highlighting, efficiency, experimental]
```
