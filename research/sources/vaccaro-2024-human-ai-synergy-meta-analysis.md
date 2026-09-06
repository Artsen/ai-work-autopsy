# Source — When combinations of humans and AI are useful

```yaml
id: vaccaro-2024-human-ai-synergy-meta-analysis
title: "When combinations of humans and AI are useful: A systematic review and meta-analysis"
authors:
  - Michelle Vaccaro
  - Abdullah Almaatouq
  - Thomas Malone
published: "2024"
type: review
status: candidate

provenance:
  canonical_url: "https://doi.org/10.1038/s41562-024-02024-1"
  doi: "10.1038/s41562-024-02024-1"
  retrieved_at: "2026-09-06"
  local_archive: "No controlled local byte archive recorded in this intake. Reviewed against the open-access Nature Human Behaviour version of record."
  sha256: ""
  source_version: "Nature Human Behaviour 8, 2293-2303; version of record published 2024-10-28"
  artifact_status: externally-available
  license: "CC BY 4.0 on the published article; repository intake stores metadata and original paraphrase."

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
      criteria: "Preregistered review inclusion criteria, synergy-versus-augmentation definitions, pooled effects, moderators, heterogeneity, publication-bias/design limitations, and generative-AI scope boundary."
      result: pass
      reviewed_at: "2026-09-06"

summary: >
  Preregistered systematic review and three-level meta-analysis of 106 human-participant experiments reporting 370 effect
  sizes from studies published between January 2020 and June 2023. Included experiments had to report human-alone, AI-alone,
  and human-AI performance. The authors distinguish human augmentation (combination beats human alone) from stronger synergy
  (combination beats whichever of human or AI alone performs better). On average, human-AI systems augmented humans but did
  not achieve synergy: pooled augmentation was positive (g=0.64), while pooled synergy was negative (g=-0.23). Task type and
  relative human-versus-AI standalone performance materially moderated outcomes, with very high residual heterogeneity.

method:
  sample: "106 unique experiments from 74 papers; 370 effect sizes"
  design: "Preregistered systematic review and three-level meta-analysis of human-participant experiments published 2020 through June 2023."
  measures: "Human-AI synergy versus the better standalone performer; human augmentation versus human alone; task type, relative standalone performance, AI type, year, explanations/confidence and other moderators."
  important_limitations:
    - "The literature window ends June 2023, before much of the current generative-AI workplace literature."
    - "The corpus combines different AI systems, tasks, populations, outcomes, and experimental designs; heterogeneity was extremely high."
    - "The authors note possible publication bias and variation in study designs."
    - "Only experiments reporting human-alone, AI-alone, and combined performance qualified, which is appropriate for synergy but excludes many augmentation-only workplace studies."
    - "Creation-task synergy was positive on average but not itself significantly above zero; the statistically supported result is the difference from decision-task outcomes."

claims_supported: []
claims_weakened: []
useful_quotes: []

what_it_establishes:
  - "Across the included literature, human-AI combinations performed better than humans alone on average but worse than the best of human or AI alone on average."
  - "Task type significantly moderated synergy, with pooled losses on decision tasks and comparatively greater gains on creation tasks."
  - "Relative standalone capability strongly moderated the combination: synergy appeared when humans alone outperformed AI, while combinations lost relative to AI when AI alone was stronger."
  - "Explanation and confidence information were not significant moderators in this meta-analysis."
what_it_does_not_establish:
  - "That human-AI collaboration is generally harmful or useless."
  - "That AI-only operation is always preferable to human-AI work."
  - "That creation tasks reliably produce synergy in every setting."
  - "That the same pooled effects describe current frontier generative-AI systems after the study window."
  - "That one division-of-labour policy is universally optimal."

used_in: []
candidate_evidence:
  - EVD-0117
  - EVD-0118
  - EVD-0119
notes:
  - "EXP-0009 surfaced this review as omitted from the reviewed EVD corpus; Issue #24 owns downstream intake."
  - "The human-augmentation versus human-AI-synergy distinction is directly relevant to CLM-0002's allocation boundary."
```
