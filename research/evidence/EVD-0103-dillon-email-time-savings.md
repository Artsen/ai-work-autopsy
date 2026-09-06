# EVD-0103 — Integrated workplace AI reduced email time for treated users

```yaml
id: EVD-0103
source_id: dillon-2025-shifting-work-patterns
status: reviewed
type: experimental-result
title: "Cross-firm field experiment: treated users spent about two fewer hours per week on email"

locator:
  pages: []
  section: "NBER abstract / revised headline results"
  figure_or_table: ""

source_fingerprint: ""

source_statement: >
  In the second half of the six-month experiment, the roughly 80% of treated workers who used the integrated generative-AI
  tool spent about two fewer hours on email each week and reduced time working outside regular hours.

what_was_measured_or_examined: >
  Work-pattern telemetry for knowledge workers across 66 firms randomly selected to receive access to a generative-AI tool
  integrated into email, meeting, and writing applications.

authors_interpretation: >
  Generative AI can produce meaningful individual time savings in behaviors workers can change on their own.

our_use: >
  This is evidence that local workflow efficiency can be real even when broader organizational transformation is absent.
  It also warns against equating saved application time with an equal amount of added output or firm productivity.

scope:
  population_or_domain: "7,137 knowledge workers across 66 firms; headline two-hour estimate reported for treated users"
  task_or_setting: "Email, meetings, and writing in ordinary workplace applications"
  model_or_tool: "Integrated generative-AI workplace assistant / Microsoft 365 Copilot"
  time_context: "Six-month field experiment; NBER revision November 2025"

caveats:
  - "The two-hour headline is reported for treated workers who used the tool, not as the pure randomized intent-to-treat estimate."
  - "Time saved on email does not reveal how all saved time was redeployed or whether total output quality increased."
  - "Application telemetry captures observable work patterns, not every form of productive or unproductive activity."
  - "Some authors were Microsoft employees during the study; the NBER disclosure says authors retained discretion over results and estimates."

does_not_show:
  - "That AI increased firm productivity by two hours per worker per week."
  - "That every treated worker saved two hours."
  - "That similar savings occur for all AI tools or occupations."
  - "That reducing email time necessarily improves work quality."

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
    criteria: "Randomization-versus-user-estimate distinction, telemetry scope, vendor disclosure, and anti-productivity-overclaim check."
    result: pass
    reviewed_at: "2026-09-06"

related_claims: []
tags: [workplace, time-use, email, field-experiment, productivity, copilot]
```
