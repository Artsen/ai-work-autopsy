# EVD-0115 — Just-in-time AI feedback increased conversational empathy

```yaml
id: EVD-0115
source_id: sharma-2023-hailey-empathy
status: reviewed
type: experimental-result
title: "HAILEY increased measured conversational empathy by 19.6% overall"

locator:
  pages: []
  section: "Abstract; randomized controlled trial results"
  figure_or_table: "Figure 2"

source_fingerprint: ""

source_statement: >
  In a randomized controlled trial with 300 real-world TalkLife peer supporters, access to HAILEY's just-in-time AI feedback
  increased measured conversational empathy by 19.6% overall relative to the comparison condition.

what_was_measured_or_examined: >
  Empathy in text responses produced by peer supporters with or without an AI-in-the-loop feedback system that assisted the
  supporter while composing a response.

authors_interpretation: >
  Feedback-driven human-AI collaboration can improve empathy in open-ended supportive conversations while keeping the human
  supporter in the response-generation loop.

our_use: >
  Supports treating the form of assistance as part of the intervention. It is a positive example in which AI gives targeted
  feedback around human authorship rather than replacing the human with a generated answer.

scope:
  population_or_domain: "Peer supporters on a non-clinical mental-health support platform"
  task_or_setting: "Text-based supportive conversations"
  model_or_tool: "HAILEY AI-in-the-loop just-in-time feedback system"
  time_context: "Nature Machine Intelligence study published 2023"

caveats:
  - "The outcome is conversational empathy, not downstream mental-health or clinical effectiveness."
  - "The intervention is targeted feedback rather than unrestricted generative assistance."
  - "The trial does not establish long-term unaided capability after tool removal."

does_not_show:
  - "That generative AI generally improves empathic communication."
  - "That AI should replace human peer supporters."
  - "That the same feedback design generalizes to unrelated knowledge-work tasks."
  - "That higher conversational empathy caused improved mental-health outcomes."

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
    criteria: "Randomized empathy outcome, intervention-form specificity, clinical-outcome boundary, and durable-capability boundary."
    result: pass
    reviewed_at: "2026-09-06"

related_claims: []
tags: [feedback, interface-design, empathy, human-authorship, experimental]
```
