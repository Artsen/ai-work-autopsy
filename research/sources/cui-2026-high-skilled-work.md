# Source — The Effects of Generative AI on High-Skilled Work

```yaml
id: cui-2026-high-skilled-work
title: "The Effects of Generative AI on High-Skilled Work: Evidence from Three Field Experiments with Software Developers"
authors:
  - Kevin Zheyuan Cui
  - Mert Demirer
  - Sonia Jaffe
  - Leon Musolff
  - Sida Peng
  - Tobias Salz
published: "2026"
type: empirical-study
status: candidate

provenance:
  canonical_url: "https://doi.org/10.1287/mnsc.2025.00535"
  doi: "10.1287/mnsc.2025.00535"
  retrieved_at: "2026-09-06"
  local_archive: "No controlled local byte archive recorded in this intake. Final Management Science article is paywalled; public SSRN manuscript 4945566 (revised 2025-08-21) and Microsoft Research author surface were reviewed."
  sha256: ""
  source_version: "Management Science publication online 2026-02-27; public SSRN manuscript revised 2025-08-21"
  artifact_status: externally-available
  license: "Final INFORMS article copyrighted; SSRN manuscript is all-rights-reserved. Metadata and original paraphrase only."

review_provenance:
  registered_by:
    actor: model
    model: "GPT-5.6 Sol"
    run_id: "issue-24-chatgpt-source-intake-20260906"
    registered_at: "2026-09-05"
  primary_source_checked: true
  checked_against_fingerprint: ""
  reviews:
    - actor: model
      model: "GPT-5.6 Sol"
      run_id: "issue-24-chatgpt-source-intake-20260906"
      blind_to_prior_reasoning: false
      criteria: "Published/author-source identity, pooled-estimate scope, cross-experiment heterogeneity, experience/adoption wording, and outcome-boundary check."
      result: pass
      reviewed_at: "2026-09-06"

summary: >
  Reports three randomized field experiments at Microsoft, Accenture, and an anonymous Fortune 100 company testing access
  to an AI coding assistant. The final publication reports a pooled sample of 4,867 developers and a 26.08% increase
  (SE 10.3%) in completed tasks among developers using the AI tool, while emphasizing that individual experiments were noisy
  and varied. Less-experienced developers had higher adoption rates and greater productivity gains.

method:
  sample: "4,867 software developers across three company field experiments"
  design: "Company-run randomized controlled field experiments; the final article notes postregistration as AEARCTR-0014530."
  measures: "Completed tasks, adoption, and productivity heterogeneity across Microsoft, Accenture, and an anonymous Fortune 100 company."
  important_limitations:
    - "The primary headline outcome is completed tasks, not long-run code quality, defects, maintenance cost, or product value."
    - "Individual experiments are noisy and results vary across companies; the headline estimate is pooled across settings."
    - "The abstract describes the 26.08% estimate as an increase among developers using the tool; access was randomized but adoption was incomplete, so do not silently relabel the headline as a simple intent-to-treat effect."
    - "Less experience is associated with higher adoption and larger gains in these trials, but this does not establish a universal novice-benefit law."
    - "The interventions reflect coding assistants used in the study period, not current autonomous coding agents or all modern AI-development workflows."

claims_supported: []
claims_weakened: []
useful_quotes: []

what_it_establishes:
  - "Across the pooled three-company analysis, AI-tool use was associated with a 26.08% increase (SE 10.3%) in completed tasks under randomized-access experiments."
  - "The three experiments did not all produce the same result; the authors explicitly report noisy and varying experiment-level effects."
  - "Less-experienced developers had higher adoption rates and greater measured productivity gains in this study."
what_it_does_not_establish:
  - "A universal 26% developer productivity gain."
  - "That every randomized company experiment individually showed a statistically precise positive effect."
  - "That coding assistants improve long-run code quality or reduce total engineering cost or maintenance burden."
  - "That novices generally benefit more from AI across all tasks, tools, and environments."
  - "That this result contradicts the METR experienced-maintainer slowdown rather than describing a materially different population/task/tool regime."

used_in: []
candidate_evidence:
  - EVD-0105
  - EVD-0106
notes:
  - "EXP-0009 did not newly discover this work: the source record already existed, but it had not progressed into reviewed EVDs. Issue #24 treats this as a progression/selection miss."
  - "Important counterweight to treating the METR experienced-OSS slowdown as the general coding result."
```
