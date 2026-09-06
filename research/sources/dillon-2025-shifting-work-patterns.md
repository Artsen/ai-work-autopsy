# Source — Shifting Work Patterns with Generative AI

```yaml
id: dillon-2025-shifting-work-patterns
title: "Shifting Work Patterns with Generative AI"
authors:
  - Eleanor W. Dillon
  - Sonia Jaffe
  - Nicole Immorlica
  - Christopher T. Stanton
published: "2025"
type: empirical-study
status: candidate

provenance:
  canonical_url: "https://www.nber.org/papers/w33795"
  doi: "10.3386/w33795"
  retrieved_at: "2026-09-06"
  local_archive: "No controlled local byte archive recorded in this intake. Reviewed against the NBER working-paper record/revision metadata and NBER/Microsoft author publication surfaces."
  sha256: ""
  source_version: "NBER Working Paper 33795, revision dated November 2025"
  artifact_status: externally-available
  license: "NBER working-paper copyright/terms apply; metadata and original paraphrase only."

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
      criteria: "NBER identity/revision check, randomized-design scope, user-versus-ITT wording, organizational-outcome boundary, and conflict-of-interest disclosure."
      result: pass
      reviewed_at: "2026-09-06"

summary: >
  Reports a six-month randomized field experiment across 66 firms and 7,137 knowledge workers testing access to an
  integrated generative-AI workplace tool. The revised NBER record reports meaningful individual time-use changes among
  treated users, especially less time on email and outside regular work hours, while detecting no broader change in the
  quantity or composition of workers' tasks from individual-level AI provision.

method:
  sample: "7,137 knowledge workers across 66 firms"
  design: "Cross-industry randomized field experiment; workers randomly selected to receive access to an integrated generative-AI tool for email, meetings, and writing over six months."
  measures: "Application/work-pattern telemetry including email time, work outside regular hours, meetings/documents, and task quantity/composition."
  important_limitations:
    - "The latest headline email result is stated for the roughly 80% of treated workers who used the tool, so it should not be silently treated as the pure randomized intent-to-treat effect."
    - "Administrative/application telemetry does not directly measure every dimension of output quality, value creation, informal work, or how saved time was redeployed."
    - "The experiment concerns individual-level provision of M365 Copilot-like assistance; firm-level redesign, management changes, and coordinated workflow transformation were not the treatment."
    - "Some authors were employed by Microsoft, the maker of M365 Copilot, at the time of the study. NBER records that Microsoft reviewed for privacy concerns while authors retained discretion over results and estimates."
    - "Earlier May 2025 versions reported somewhat different magnitudes/usage thresholds; EVDs below use the November 2025 NBER landing-page wording for current headline results."

claims_supported: []
claims_weakened: []
useful_quotes: []

what_it_establishes:
  - "Individual AI access can shift some independently changeable work behaviors and save time without necessarily reorganizing the broader task mix."
  - "In the latter half of this experiment, treated users spent roughly two fewer hours per week on email and reduced work outside regular hours."
  - "The study did not detect broader changes in task quantity or composition from individual-level AI provision."
what_it_does_not_establish:
  - "That two hours of email time saved equals two hours of added productive output."
  - "That M365 Copilot produced no business value beyond the measured task-composition outcomes."
  - "That organization-wide AI transformation cannot occur with coordinated process, management, or structural changes."
  - "That the user-level estimate is identical to the randomized intent-to-treat effect."

used_in: []
candidate_evidence:
  - EVD-0103
  - EVD-0104
notes:
  - "EXP-0009 surfaced this work as omitted from the reviewed EVD corpus; Issue #24 owns downstream intake."
  - "This source is especially relevant to the distinction between local/individual efficiency and broader organizational transformation."
```
