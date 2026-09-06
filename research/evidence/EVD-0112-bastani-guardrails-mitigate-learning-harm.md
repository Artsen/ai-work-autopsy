# EVD-0112 — Guardrailed tutoring kept practice gains without the same unaided exam penalty

```yaml
id: EVD-0112
source_id: bastani-2025-genai-guardrails-learning
status: reviewed
type: experimental-result
title: "Teacher-designed GPT Tutor safeguards largely removed the later exam penalty"

locator:
  pages: []
  section: "Abstract; main practice and exam results"
  figure_or_table: "Table 1"

source_fingerprint: ""

source_statement: >
  Students assigned to the teacher-designed GPT Tutor condition performed 127% better than control on assisted practice,
  but on the subsequent unassisted exam their performance was statistically indistinguishable from control. The negative
  exam effect seen in the standard GPT Base condition was therefore essentially eliminated, although GPT Tutor did not
  produce a positive unassisted-exam effect.

what_was_measured_or_examined: >
  Randomized assignment to a GPT-4-based tutoring interface with teacher-designed safeguards during mathematics practice,
  followed by an exam completed without AI or other practice resources.

authors_interpretation: >
  Tool design can preserve much of the immediate performance benefit of generative AI while mitigating the learning harm
  observed under unrestricted access; the authors emphasize safeguards that encourage engagement rather than simply giving
  away answers.

our_use: >
  Supports treating interface and assistance design as an experimental variable rather than treating generic model access as
  the intervention. It also prevents an over-simple conclusion that the only choice is either unrestricted AI or no AI.

scope:
  population_or_domain: "High-school mathematics students"
  task_or_setting: "AI-assisted mathematics practice followed by a closed, unassisted mathematics exam"
  model_or_tool: "GPT-4-based GPT Tutor using teacher-designed hints and safeguards"
  time_context: "PNAS field experiment published 2025"

caveats:
  - "The tutor condition did not produce a statistically positive effect on the later unassisted exam; it mainly removed the harm observed under GPT Base."
  - "The intervention included teacher-designed educational structure and should not be reduced to a generic prompt-engineering effect."
  - "The study does not isolate which individual safeguard caused the mitigation."
  - "The educational setting does not directly establish the same design effect in adult workplace knowledge work."

does_not_show:
  - "That guardrails always improve learning."
  - "That a constrained AI assistant is always better than unrestricted AI."
  - "That immediate assisted performance gains translate into durable skill gains."
  - "That the same tutor design generalizes across subjects, populations, or workplace tasks."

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
    criteria: "Randomized guardrail comparison, assisted-versus-unaided outcome separation, mitigation-versus-positive-learning distinction, and cross-domain generalization boundary."
    result: pass
    reviewed_at: "2026-09-06"

related_claims: []
tags: [learning, guardrails, interface-design, unaided-capability, education, experimental]
```
