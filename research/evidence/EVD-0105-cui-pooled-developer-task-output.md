# EVD-0105 — Pooled developer field experiments found higher completed-task output with AI use

```yaml
id: EVD-0105
source_id: cui-2026-high-skilled-work
status: reviewed
type: experimental-result
title: "Three developer field experiments: pooled 26.08% increase in completed tasks among AI-tool users"

locator:
  pages: []
  section: "Published abstract; SSRN abstract"
  figure_or_table: ""

source_fingerprint: ""

source_statement: >
  Across three randomized-access field experiments at Microsoft, Accenture, and an anonymous Fortune 100 company, the pooled
  analysis of 4,867 developers reports a 26.08% increase (standard error 10.3%) in completed tasks among developers using the
  AI coding assistant. The authors also state that individual experiments were noisy and results varied across experiments.

what_was_measured_or_examined: >
  Completed-task output in company-run randomized field experiments where a random subset of software developers received
  access to an AI-based coding assistant suggesting code completions.

authors_interpretation: >
  Generative-AI coding assistance can materially increase measured developer task output in workplace settings, while effects
  remain heterogeneous across firms and workers.

our_use: >
  This is a strong counterweight to generalizing the METR slowdown result into a claim that AI coding tools usually slow
  experienced software work. It also demonstrates why task/population/tool differences matter: positive field evidence and
  negative maintainer evidence can coexist without one invalidating the other.

scope:
  population_or_domain: "4,867 software developers across Microsoft, Accenture, and an anonymous Fortune 100 company"
  task_or_setting: "Ordinary company software-development work measured through completed tasks"
  model_or_tool: "AI-based coding assistant / code-completion tool"
  time_context: "Experiments conducted before final 2026 publication; article published online February 2026"

caveats:
  - "The 26.08% headline is pooled across three experiments whose separate estimates are noisy and vary."
  - "The abstract describes the estimate among developers using the AI tool; access was randomized but adoption was incomplete, so this record does not relabel the number as a simple intent-to-treat effect."
  - "Completed tasks do not directly measure code quality, defects, maintainability, review burden, or downstream product value."
  - "The study evaluates coding assistants from its study period, not all later agentic software-development systems."

does_not_show:
  - "That AI coding tools universally increase developer productivity by 26%."
  - "That every firm or experiment independently showed the same positive effect."
  - "That more completed tasks means higher long-run software quality."
  - "That the result directly contradicts studies with different developers, repositories, task allocation, or AI tools."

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
    criteria: "Pooled-versus-experiment-specific scope, adoption wording, outcome definition, and cross-study generalization boundary."
    result: pass
    reviewed_at: "2026-09-06"

related_claims: []
tags: [software-development, productivity, field-experiment, coding-assistant, heterogeneity]
```
