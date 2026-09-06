# EVD-0120 — ChatGPT reduced writing time while increasing rated quality

```yaml
id: EVD-0120
source_id: noy-2023-generative-ai-writing-productivity
status: reviewed
type: experimental-result
title: "ChatGPT cut completion time about 40% and raised rated quality about 18%"

locator:
  pages: []
  section: "Main results; final-publication summary"
  figure_or_table: ""

source_fingerprint: ""

source_statement: >
  In the randomized professional-writing experiment, participants assigned ChatGPT access completed the studied tasks about
  40% faster and their outputs received about 18% higher quality ratings from independent evaluators than the comparison group.

what_was_measured_or_examined: >
  Completion time and independent evaluator-rated quality on short occupation-specific writing tasks assigned to
  college-educated professionals.

authors_interpretation: >
  Generative AI can substantially raise productivity on bounded professional writing tasks by reducing drafting effort and
  shifting work toward idea generation and editing.

our_use: >
  A strong bounded positive benchmark for immediate assisted performance. It prevents the project from becoming a catalogue
  of failure cases while reinforcing that task characteristics and outcome level must stay explicit.

scope:
  population_or_domain: "College-educated professionals from writing-intensive occupations"
  task_or_setting: "Short incentivized occupation-specific professional-writing tasks"
  model_or_tool: "ChatGPT"
  time_context: "Science study published 2023"

caveats:
  - "Tasks were short, explicit, and did not demand extensive proprietary context or difficult fact verification."
  - "Quality was evaluator-rated task output, not downstream business value or factual reliability."
  - "The study measured immediate assisted performance, not durable unaided capability."

does_not_show:
  - "That ChatGPT improves all professional knowledge work by similar amounts."
  - "That speed and quality gains survive high-verification or context-heavy tasks."
  - "That the intervention increased organization-level productivity."
  - "That participants learned to perform better without AI."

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
    criteria: "Randomized outcome estimates, task-boundary realism, time-versus-quality distinction, and local-versus-system outcome boundary."
    result: pass
    reviewed_at: "2026-09-06"

related_claims: []
tags: [writing, productivity, quality, speed, experimental]
```
