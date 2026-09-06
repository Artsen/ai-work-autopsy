# EVD-0113 — GPT-4 story ideas improved evaluated individual creative output

```yaml
id: EVD-0113
source_id: doshi-2024-ai-creativity-diversity
status: reviewed
type: experimental-result
title: "AI idea access raised evaluated story creativity, especially for lower-baseline writers"

locator:
  pages: []
  section: "Results; Fig. 2; Discussion"
  figure_or_table: "Figure 2"

source_fingerprint: ""

source_statement: >
  In the randomized short-story experiment, writers given access to GPT-4-generated story ideas produced stories that
  third-party evaluators rated as more novel/useful and better written or more enjoyable on average than stories from the
  human-only condition. The largest preregistered creativity gains appeared in the up-to-five-idea condition; the published
  article reports an 8.1% increase in novelty for that condition. Gains were larger among writers with lower baseline
  creativity scores.

what_was_measured_or_examined: >
  293 writers randomized to human-only, one-AI-idea, or up-to-five-AI-ideas conditions, with resulting stories evaluated by
  a separate group of 600 participants on creativity and quality dimensions.

authors_interpretation: >
  Generative AI ideas can raise individual creative performance and may act as a leveler for writers who begin with lower
  measured creative ability.

our_use: >
  Provides a bounded positive benchmark showing that AI assistance can improve an individual's immediate output while still
  leaving open what happens at collective or system level. It also adds another setting in which baseline ability moderates
  gains, without supporting a universal skill-gradient rule.

scope:
  population_or_domain: "Online adult participants writing short creative stories"
  task_or_setting: "Eight-sentence creative-writing task with optional GPT-4-generated story ideas"
  model_or_tool: "GPT-4-generated three-sentence story ideas"
  time_context: "Science Advances experiment published 2024"

caveats:
  - "The outcome is evaluator-rated short-story creativity/quality, not workplace productivity or long-run creative skill."
  - "The intervention supplied ideas rather than full AI drafting."
  - "Larger gains among lower-baseline-creativity writers are specific to this task and measure."
  - "Individual gains should not be treated as the complete outcome because the same study found reduced cross-story diversity."

does_not_show:
  - "That generative AI generally makes people more creative."
  - "That lower-skilled workers universally benefit more from AI."
  - "That the individual gains persist after AI access is removed."
  - "That higher individual ratings imply better collective creative outcomes."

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
    criteria: "Randomized writer design, third-party outcome ratings, baseline-creativity heterogeneity, intervention scope, and individual-versus-system outcome boundary."
    result: pass
    reviewed_at: "2026-09-06"

related_claims: []
tags: [creativity, individual-performance, heterogeneity, writing, experimental]
```
