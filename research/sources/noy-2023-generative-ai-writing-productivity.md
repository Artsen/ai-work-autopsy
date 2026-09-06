# Source — Experimental evidence on generative-AI productivity

```yaml
id: noy-2023-generative-ai-writing-productivity
title: "Experimental Evidence on the Productivity Effects of Generative Artificial Intelligence"
authors:
  - Shakked Noy
  - Whitney Zhang
published: "2023"
type: empirical-study
status: candidate

provenance:
  canonical_url: "https://doi.org/10.1126/science.adh2586"
  doi: "10.1126/science.adh2586"
  retrieved_at: "2026-09-06"
  local_archive: "No controlled local byte archive recorded in this intake. Reviewed against the Science publication identity plus MIT's author/department materials and public working-paper version."
  sha256: ""
  source_version: "Science 381(6654), 187-192, published 2023-07-14"
  artifact_status: externally-available
  license: "Published Science article rights apply; repository stores metadata and original paraphrase only. Public author working-paper copy is separately available."

review_provenance:
  registered_by:
    actor: model
    model: "GPT-5.6 Sol"
    run_id: "issue-24-chatgpt-source-intake-20260906"
    registered_at: "2026-09-06"
  primary_source_checked: true
  checked_against_fingerprint: ""
  reviews:
    - actor: model
      model: "GPT-5.6 Sol"
      run_id: "issue-24-chatgpt-source-intake-20260906"
      blind_to_prior_reasoning: false
      criteria: "Final-publication identity, randomized writing-task design, time/quality outcome separation, baseline-performance heterogeneity, task realism limitations, and working-paper/final sample distinction."
      result: pass
      reviewed_at: "2026-09-06"

summary: >
  Preregistered online experiment assigning college-educated professionals occupation-specific writing tasks, with ChatGPT
  access randomized for the second task. The final-publication reporting uses 453 participants. ChatGPT access reduced task
  completion time by about 40% and increased independent evaluator-rated output quality by about 18%. Lower initial performers
  experienced larger quality gains, compressing the performance distribution. The tasks were intentionally bounded and did
  not require substantial proprietary context or rigorous fact verification.

method:
  sample: "453 college-educated professionals in the final-publication reporting"
  design: "Preregistered online randomized experiment using occupation-specific incentivized professional-writing tasks."
  measures: "Completion time, independent evaluator-rated output quality, performance-distribution heterogeneity, and follow-up use/self-reports."
  important_limitations:
    - "The public March 2023 working paper reports 444 participants; the final Science/MIT reporting uses 453, so version-specific sample counts should not be silently mixed."
    - "Tasks were short and self-contained and did not require substantial organization-specific context."
    - "The experiment did not require rigorous fact-checking of generated content, an important boundary for real knowledge work."
    - "The main outcomes are immediate task time and evaluator-rated quality, not durable unaided skill or organization-level productivity."
    - "Larger gains for lower initial performers are task-specific and do not establish a universal worker-skill moderator."

claims_supported: []
claims_weakened: []
useful_quotes: []

what_it_establishes:
  - "Randomized ChatGPT access substantially reduced completion time and improved evaluator-rated quality on the studied professional-writing tasks."
  - "The final-publication headline estimates are about 40% less time and 18% higher quality."
  - "Lower initial performers received larger quality gains in this setting, narrowing the observed performance distribution."
what_it_does_not_establish:
  - "A universal productivity gain for professional knowledge work."
  - "That the same gains survive tasks requiring proprietary context, difficult factual verification, or long-horizon integration."
  - "That lower-skilled workers universally benefit more from AI."
  - "That immediate assisted output gains create durable unaided capability or organization-level productivity."

used_in: []
candidate_evidence:
  - EVD-0120
  - EVD-0121
notes:
  - "EXP-0009 surfaced this as a secondary bounded positive benchmark absent from the reviewed EVD corpus."
  - "The positive result is intentionally kept alongside negative/null/heterogeneous studies rather than treated as a general baseline for AI work."
```
