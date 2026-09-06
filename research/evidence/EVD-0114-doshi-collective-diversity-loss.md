# EVD-0114 — AI-assisted stories became more similar to one another

```yaml
id: EVD-0114
source_id: doshi-2024-ai-creativity-diversity
status: reviewed
type: experimental-result
title: "Individual creative gains coincided with reduced cross-story diversity"

locator:
  pages: []
  section: "Results; Discussion"
  figure_or_table: ""

source_fingerprint: ""

source_statement: >
  Although access to GPT-4-generated ideas improved average individual story ratings, stories produced with generative-AI
  idea access were more similar to one another than stories written in the human-only condition. The authors therefore
  distinguish improved individual creative output from reduced collective novelty across the set of outputs.

what_was_measured_or_examined: >
  Similarity among the 293 submitted short stories across randomized human-only and AI-idea conditions, alongside the
  individual creativity/quality evaluations from separate raters.

authors_interpretation: >
  Generative AI can create a social-dilemma-like tradeoff in this setting: individual writers may benefit from using AI ideas
  while widespread use narrows the collective variety of produced content.

our_use: >
  Directly supports separating local or individual improvement from collective/system-level outcomes. A workflow can make
  each participating person look better on an immediate metric while making the population of outputs more homogeneous.

scope:
  population_or_domain: "Online adult participants producing short creative stories"
  task_or_setting: "Creative-writing experiment with human-only versus GPT-4 idea assistance"
  model_or_tool: "GPT-4-generated story ideas"
  time_context: "Science Advances experiment published 2024"

caveats:
  - "The collective outcome is similarity among short stories, not a direct measure of societal welfare, market innovation, or organizational diversity."
  - "The experiment does not show that homogenization is inevitable under all prompting, model, or interface designs."
  - "The study used one creative task and one model generation."
  - "The social-dilemma framing is the authors' interpretation of the observed individual/collective divergence, not a separate long-run equilibrium experiment."

does_not_show:
  - "That generative AI generally reduces creativity."
  - "That AI-assisted outputs are less novel individually."
  - "That collective homogenization persists indefinitely or across every domain."
  - "That organizations should avoid AI-assisted ideation rather than redesigning how ideas are generated or diversified."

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
    criteria: "Cross-output similarity result, individual-versus-collective outcome separation, causal-scope boundary, and social-dilemma overreach check."
    result: pass
    reviewed_at: "2026-09-06"

related_claims: []
tags: [creativity, diversity, system-level-outcome, homogenization, experimental]
```
