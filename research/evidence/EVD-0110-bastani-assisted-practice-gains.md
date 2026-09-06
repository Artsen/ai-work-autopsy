# EVD-0110 — Both GPT conditions sharply improved performance while assistance was available

```yaml
id: EVD-0110
source_id: bastani-2025-genai-guardrails-learning
status: reviewed
type: experimental-result
title: "High-school mathematics: GPT Base +48% and GPT Tutor +127% on assisted practice"

locator:
  pages: []
  section: "Abstract; main results"
  figure_or_table: ""

source_fingerprint: ""

source_statement: >
  During AI-assisted practice, students assigned to GPT Base scored 48% better and students assigned to GPT Tutor scored
  127% better than control students on the practice problems.

what_was_measured_or_examined: >
  Mathematics problem performance while students had access to either a standard ChatGPT-like GPT-4 interface, a
  teacher-designed guardrailed GPT-4 tutor, or no generative-AI tutor.

authors_interpretation: >
  Generative-AI access can substantially increase task performance while the tool is available, and assistance design can
  materially change the size of that immediate gain.

our_use: >
  This is intentionally kept separate from the later unassisted-exam result. It shows why evaluating AI only while assistance
  is present can produce a very favorable picture that says nothing by itself about whether the human learned the underlying skill.

scope:
  population_or_domain: "Nearly 1,000 high-school mathematics students"
  task_or_setting: "Mathematics practice problems with AI access"
  model_or_tool: "GPT-4-based GPT Base and guardrailed GPT Tutor"
  time_context: "PNAS field experiment published 2025"

caveats:
  - "Practice grades measure assisted task performance, not durable unaided learning."
  - "The GPT Tutor condition included teacher-designed safeguards and domain context, so the 127% result is not a generic GPT-4 effect."
  - "The setting is high-school mathematics and should not be generalized directly to workplace productivity."

does_not_show:
  - "That students learned 48% or 127% more mathematics."
  - "That the assisted-performance gains persist when AI is removed."
  - "That stronger immediate AI assistance necessarily produces better long-term capability."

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
    criteria: "Assisted-outcome scope, condition separation, and anti-learning-overclaim check."
    result: pass
    reviewed_at: "2026-09-06"

related_claims: []
tags: [learning, education, assisted-performance, guardrails, experimental]
```
