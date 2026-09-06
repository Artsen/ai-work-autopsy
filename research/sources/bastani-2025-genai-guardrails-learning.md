# Source — Generative AI without guardrails can harm learning

```yaml
id: bastani-2025-genai-guardrails-learning
title: "Generative AI without guardrails can harm learning: Evidence from high school mathematics"
authors:
  - Hamsa Bastani
  - Osbert Bastani
  - Alp Sungu
  - Haosen Ge
  - Özge Kabakcı
  - Rei Mariman
published: "2025"
type: empirical-study
status: candidate

provenance:
  canonical_url: "https://doi.org/10.1073/pnas.2422633122"
  doi: "10.1073/pnas.2422633122"
  retrieved_at: "2026-09-06"
  local_archive: "No controlled local byte archive recorded in this intake. Reviewed against the PNAS version-of-record/full-text surface and author manuscript."
  sha256: ""
  source_version: "PNAS 122(26), published 2025-06-25; online article incorporates the 2025-08-20 production correction to an author affiliation"
  artifact_status: externally-available
  license: "CC BY-NC-ND 4.0 on the PNAS/PMC article; this repository stores metadata and original paraphrase only."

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
      criteria: "Version-of-record identity, assisted-versus-unassisted outcome separation, guardrail comparison, learning-effect scope, and mechanism-overreach check."
      result: pass
      reviewed_at: "2026-09-06"

summary: >
  Field experiment with nearly 1,000 high-school mathematics students comparing no AI, a standard ChatGPT-like GPT-4
  interface (GPT Base), and a teacher-designed guardrailed tutor (GPT Tutor). Both AI conditions substantially improved
  performance while assistance was available. On a subsequent unassisted exam, however, GPT Base students performed 17%
  worse than control, while the negative effect was essentially eliminated in the GPT Tutor arm but no positive exam effect
  emerged. Interaction analysis suggests unrestricted students more often asked for or copied solutions, whereas the tutor
  condition induced more substantive engagement.

method:
  sample: "Nearly 1,000 high-school mathematics students"
  design: "Randomized classroom field experiment comparing control, GPT Base, and GPT Tutor during practice followed by an unassisted exam."
  measures: "Assisted practice grades, subsequent closed/unassisted exam grades, and student interaction patterns with the two GPT-4-based tutors."
  important_limitations:
    - "This is an educational mathematics setting, not a direct workplace productivity study."
    - "Practice performance and later unassisted exam performance are distinct outcomes; the study's importance depends on not collapsing them into one productivity measure."
    - "GPT Tutor's safeguards largely removed the negative learning effect but did not produce a statistically positive unassisted-exam effect."
    - "The guardrailed tutor incorporated teacher-designed hints/context and is a more structured intervention than simply changing a system prompt."
    - "Interaction-pattern evidence supports a plausible crutch mechanism but is not a separately randomized mediation experiment."
    - "A 2025 production correction changed an author affiliation, not the reported scientific results."

claims_supported: []
claims_weakened: []
useful_quotes: []

what_it_establishes:
  - "While AI access was available, GPT Base improved practice grades by 48% and GPT Tutor by 127% relative to control."
  - "After AI access was removed, GPT Base students scored 17% worse than control on the unassisted exam."
  - "The GPT Tutor safeguards essentially eliminated the negative exam effect, but the study did not find a positive unassisted-exam effect for that condition."
  - "Observed interaction patterns differed: GPT Base users more often asked for/copied solutions, while GPT Tutor users engaged more substantively."
what_it_does_not_establish:
  - "That generative AI generally harms learning."
  - "That guardrails always preserve learning or produce durable skill gains."
  - "That immediate assisted performance is a valid proxy for later unaided capability."
  - "That copying solutions is the sole causal mechanism behind the exam result."
  - "That the same magnitudes apply to adult workplace knowledge work."

used_in: []
candidate_evidence:
  - EVD-0110
  - EVD-0111
  - EVD-0112
notes:
  - "EXP-0009 surfaced this study as omitted from the reviewed EVD corpus; Issue #24 owns downstream intake."
  - "This is currently the cleanest direct evidence in the intake for separating assisted task performance from durable unaided capability."
```
