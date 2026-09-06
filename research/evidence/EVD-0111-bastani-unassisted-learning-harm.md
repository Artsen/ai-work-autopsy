# EVD-0111 — Unrestricted GPT access improved practice but reduced later unaided exam performance

```yaml
id: EVD-0111
source_id: bastani-2025-genai-guardrails-learning
status: reviewed
type: experimental-result
title: "High-school mathematics: GPT Base students scored 17% worse after AI was removed"

locator:
  pages: []
  section: "Abstract; preregistered main exam result"
  figure_or_table: ""

source_fingerprint: ""

source_statement: >
  On the subsequent unassisted exam, students previously assigned to GPT Base scored 17% worse than control students, a
  statistically significant negative effect, despite their higher performance during AI-assisted practice.

what_was_measured_or_examined: >
  Mathematics exam performance after students no longer had access to AI or other practice resources, following randomized
  exposure to the standard ChatGPT-like GPT Base condition during practice.

authors_interpretation: >
  Unfettered GPT-4 access can improve immediate task performance while inhibiting learning when students rely on the system
  rather than developing the underlying skill.

our_use: >
  This is direct evidence that assisted output and durable human capability are different outcome variables. A workflow can
  look better while the AI is present and leave the human less capable when the assistance disappears.

scope:
  population_or_domain: "High-school mathematics students"
  task_or_setting: "Practice with GPT Base followed by a closed, unassisted mathematics exam"
  model_or_tool: "GPT-4-based standard ChatGPT-like GPT Base"
  time_context: "PNAS field experiment published 2025"

caveats:
  - "The causal result is specific to this educational intervention and exam, not a universal effect of unrestricted AI use."
  - "Learning is measured through subsequent exam performance, not every form of mathematical understanding or long-run retention."
  - "The study's interaction analysis suggests a crutch mechanism, but the exam effect itself does not prove that copying solutions is the sole mediator."
  - "The result should not be translated directly into adult workplace deskilling without additional evidence."

does_not_show:
  - "That all ChatGPT use harms learning."
  - "That assisted productivity gains are generally fake."
  - "That the 17% effect will persist indefinitely."
  - "That every task requiring AI supervision suffers the same capability loss."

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
    criteria: "Randomized exam effect, assisted-versus-unaided distinction, educational scope, and deskilling-generalization boundary."
    result: pass
    reviewed_at: "2026-09-06"

related_claims: []
tags: [learning, unaided-capability, deskilling, education, experimental]
```
