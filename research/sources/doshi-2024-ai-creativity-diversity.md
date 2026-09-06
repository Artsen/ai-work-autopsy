# Source — Generative AI enhances individual creativity but reduces collective diversity

```yaml
id: doshi-2024-ai-creativity-diversity
title: "Generative AI enhances individual creativity but reduces the collective diversity of novel content"
authors:
  - Anil R. Doshi
  - Oliver P. Hauser
published: "2024"
type: empirical-study
status: candidate

provenance:
  canonical_url: "https://doi.org/10.1126/sciadv.adn5290"
  doi: "10.1126/sciadv.adn5290"
  retrieved_at: "2026-09-06"
  local_archive: "No controlled local byte archive recorded in this intake. Reviewed against the open-access Science Advances version of record and matching PMC/UCL records."
  sha256: ""
  source_version: "Science Advances 10(28), eadn5290, published 2024-07-12"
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
      criteria: "Randomized writer design, evaluator design, individual creativity outcomes, cross-story similarity outcome, baseline-creativity heterogeneity, and generalization boundary."
      result: pass
      reviewed_at: "2026-09-06"

summary: >
  Preregistered two-phase online experiment. In phase one, 293 writers were randomized to write a short story with no AI,
  access to one GPT-4-generated idea, or access to up to five GPT-4-generated ideas. In phase two, 600 separate evaluators
  rated the 293 stories without initially knowing the AI condition. AI idea access increased evaluated novelty/usefulness and
  other quality judgments on average, with larger gains among writers who scored lower on a baseline creativity measure.
  At the same time, AI-assisted stories were more similar to one another than human-only stories, creating a distinction
  between individual output improvement and collective diversity.

method:
  sample: "293 writers and 600 independent evaluators producing 3,519 story evaluations"
  design: "Preregistered randomized online experiment with Human-only, one-GenAI-idea, and up-to-five-GenAI-ideas writer conditions, followed by blinded third-party evaluation."
  measures: "Story novelty/usefulness and quality ratings, baseline writer creativity, and pairwise/aggregate similarity across stories."
  important_limitations:
    - "The task was one short-form creative-writing exercise, not general organizational innovation or knowledge work."
    - "The collective-diversity result concerns similarity among produced stories, not market-level welfare or long-run cultural homogenization."
    - "The study supplied GPT-4 story ideas rather than a full drafting copilot, so the intervention is narrower than unrestricted end-to-end AI writing."
    - "Individual creativity ratings and collective similarity are different outcome levels and should not be collapsed into one net creativity score."
    - "Larger gains among lower-baseline-creativity writers do not establish a universal skill moderator across other domains."

claims_supported: []
claims_weakened: []
useful_quotes: []

what_it_establishes:
  - "Random access to GPT-4-generated ideas increased third-party ratings of story novelty/usefulness on average, with the clearest gains in the five-idea condition."
  - "Lower-baseline-creativity writers received larger individual benefits in this task."
  - "AI-assisted stories were more similar to one another than human-only stories, despite the individual quality gains."
what_it_does_not_establish:
  - "That generative AI generally reduces societal creativity."
  - "That better individual outputs imply better collective outcomes."
  - "That less-skilled or less-creative workers universally benefit more from AI."
  - "That AI-generated ideas are inherently homogenizing under every prompting or interface design."
  - "That the observed story-similarity effect persists in long-run creative markets."

used_in: []
candidate_evidence:
  - EVD-0113
  - EVD-0114
notes:
  - "EXP-0009 surfaced this study as omitted from the reviewed EVD corpus; Issue #24 owns downstream intake."
  - "The study is useful because individual gain and collective diversity move in opposite directions within the same randomized setting."
```
