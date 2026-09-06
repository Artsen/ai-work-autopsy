# Source — Human-AI collaboration enables more empathic conversations

```yaml
id: sharma-2023-hailey-empathy
title: "Human–AI collaboration enables more empathic conversations in text-based peer-to-peer mental health support"
authors:
  - Ashish Sharma
  - Inna W. Lin
  - Adam S. Miner
  - David C. Atkins
  - Tim Althoff
published: "2023"
type: empirical-study
status: candidate

provenance:
  canonical_url: "https://doi.org/10.1038/s42256-022-00593-2"
  doi: "10.1038/s42256-022-00593-2"
  retrieved_at: "2026-09-06"
  local_archive: "No controlled local byte archive recorded in this intake. Reviewed against the Nature Machine Intelligence version-of-record surface and matching arXiv preprint 2203.15144."
  sha256: ""
  source_version: "Nature Machine Intelligence 5, 46-57; version of record published 2023-01-23"
  artifact_status: externally-available
  license: "Publisher version not treated as redistributable here; repository stores metadata and original paraphrase only. Public arXiv preprint is separately available."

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
      criteria: "Randomized-trial identity, empathy outcome, subgroup effect, feedback-form specificity, self-efficacy/reliance interpretation, and mental-health scope."
      result: pass
      reviewed_at: "2026-09-06"

summary: >
  Non-clinical randomized controlled trial with 300 real-world peer supporters on TalkLife evaluating HAILEY, an
  AI-in-the-loop system that gives just-in-time feedback while a supporter drafts a response. AI feedback increased measured
  conversational empathy by 19.6% overall and by 38.9% among supporters who self-identified as having difficulty providing
  support. Interaction analyses found both direct and indirect use of feedback, without evidence in the study's measures of
  excessive reliance, and participants reported higher self-efficacy after feedback.

method:
  sample: "300 real-world peer supporters on the TalkLife peer-to-peer support platform"
  design: "Non-clinical randomized controlled trial of an AI-in-the-loop just-in-time feedback system during text support conversations."
  measures: "Conversational empathy, subgroup effects among supporters reporting difficulty, collaboration patterns, and post-feedback self-efficacy/reliance indicators."
  important_limitations:
    - "The setting is peer-to-peer mental-health support, not professional clinical treatment."
    - "The intervention is feedback on a human-authored draft, not unrestricted AI generation or replacement of the supporter."
    - "The 38.9% subgroup effect applies to a self-identified difficulty subgroup and should not be generalized as a universal novice/low-skill effect."
    - "Reported self-efficacy and observed collaboration patterns do not establish long-term skill retention after the tool is removed."
    - "The experiment evaluates conversational empathy, not downstream clinical outcomes."

claims_supported: []
claims_weakened: []
useful_quotes: []

what_it_establishes:
  - "Just-in-time AI feedback increased conversational empathy by 19.6% overall in the randomized trial."
  - "The measured increase was larger, 38.9%, among supporters who self-identified as having difficulty providing support."
  - "A feedback-driven design can improve an open-ended social writing outcome without having the AI simply author the entire response."
what_it_does_not_establish:
  - "That AI improves mental-health outcomes or should replace human supporters."
  - "That just-in-time feedback is the best interface for every writing or knowledge-work task."
  - "That lower-skill users universally benefit more from AI."
  - "That the empathy gain persists after tool removal or creates durable unaided skill gains."

used_in: []
candidate_evidence:
  - EVD-0115
  - EVD-0116
notes:
  - "EXP-0009 surfaced this study as omitted from the reviewed EVD corpus; Issue #24 owns downstream intake."
  - "This is a useful counterexample to treating assistance as full answer generation: the intervention operates as feedback around a human draft."
```
