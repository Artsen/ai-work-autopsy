# EVD-0032 — LLM code review was useful but not reliable enough to approve code alone

```yaml
id: EVD-0032
source_id: cihan-2025-llm-code-review
status: reviewed

type: experimental-result

title: "GPT-4o and Gemini 2.0 Flash missed too many correctness decisions to be standalone approval gates"

locator:
  pages: [1, 2]
  section: "Abstract; Introduction"
  figure_or_table: "Detailed model/configuration results in Section IV"

source_statement: >
  On 492 AI-generated HumanEval code blocks, with problem descriptions included, GPT-4o correctly classified code
  correctness 68.50% of the time and repaired faulty code 67.83% of the time; Gemini 2.0 Flash reached 63.89% and
  54.26% respectively. Performance declined without problem descriptions and differed on 164 canonical solutions.

what_was_measured_or_examined: >
  LLM approval/rejection of code against unit-test-derived labels and whether proposed corrections subsequently pass
  the same test suite.

authors_interpretation: >
  LLM review can assist code review but is unreliable for full automation; the authors recommend a human-in-the-loop process.

our_use: >
  AI reviewers are useful detectors, not magical final gates. They can narrow the review surface, but the observed error
  rate is nowhere near "just let the second model approve it."

scope:
  population_or_domain: "HumanEval-style Python code blocks"
  task_or_setting: "Automated code approval and repair"
  model_or_tool: "GPT-4o; Gemini 2.0 Flash"
  time_context: "arXiv v1 May 2025"

caveats:
  - "Small interview-style code is not production code review."
  - "Ground truth is unit-test based and therefore inherits oracle-completeness limitations."
  - "No expert-human comparison."

does_not_show:
  - "That human review is always required on every change."
  - "That the authors' proposed human-in-the-loop process is optimal."

related_claims: []
tags: [VERIFY, code-review, reviewer-accuracy, software]
```
