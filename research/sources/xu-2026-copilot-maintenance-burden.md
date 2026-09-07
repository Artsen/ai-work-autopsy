# Source — AI-assisted programming, PR rework, and maintenance burden

```yaml
id: xu-2026-copilot-maintenance-burden
title: "AI-Assisted Programming Decreases the Productivity of Experienced Developers by Increasing the Technical Debt and Maintenance Burden"
authors:
  - Feiyang (Amber) Xu
  - Poonacha K. Medappa
  - Murat M. Tunc
  - Martijn Vroegindeweij
  - Jan C. Fransoo
published: "2026"
type: empirical-study
status: candidate

provenance:
  canonical_url: "https://arxiv.org/abs/2510.10165"
  doi: ""
  retrieved_at: "2026-09-07"
  local_archive: "User-supplied arXiv v3 PDF inspected locally; binary is not committed to Git history."
  sha256: "446bd9154be2f77e77b2a316f0681573433515876aef58cdd491a9ec0f81594e"
  source_version: "arXiv:2510.10165v3 [econ.GN], 2026-01-28"
  artifact_status: locally-retained-review-copy
  license: "No redistribution permission inferred from the local PDF; repository stores metadata, fingerprint, locators, and original paraphrase only."

review_provenance:
  registered_by:
    actor: model
    model: "GPT-5.6 Sol"
    run_id: "REV-0020-Astra-followup-Xu-screening-20260907"
    registered_at: "2026-09-07"
  primary_source_checked: true
  checked_against_fingerprint: "446bd9154be2f77e77b2a316f0681573433515876aef58cdd491a9ec0f81594e"
  reviews:
    - actor: model
      model: "GPT-5.6 Sol"
      run_id: "REV-0020-Astra-followup-Xu-screening-20260907"
      blind_to_prior_reasoning: false
      source_fingerprint: "446bd9154be2f77e77b2a316f0681573433515876aef58cdd491a9ec0f81594e"
      criteria: "DiD treatment proxy, project/contributor samples, PR-rework operationalization, contributor-role heterogeneity, and CLM-0007 scope boundary."
      result: pass-for-bounded-intake
      reviewed_at: "2026-09-07"

summary: >
  Uses a difference-in-differences design around GitHub Copilot's June 2021 technical preview in Microsoft-owned OSS
  repositories. Exposure is proxied by Copilot-endorsed programming languages rather than observed individual Copilot use.
  Exposed projects show higher development activity and approximately 2.4% more PR rework conditional on PR volume. In
  subgroup analysis, top pre-period contributors show about 19% fewer commits and 6.5% more PR reviews, while peripheral
  contributors increase commits and PR submissions. The authors interpret the pattern as greater technical-debt/remediation
  pressure and maintenance burden on core contributors.

method:
  sample: "2,755 Microsoft-owned OSS repositories (1,660 treatment / 1,095 control) and 1,699 contributors (1,186 treatment / 513 control)"
  design: "Difference-in-differences natural-experiment design around the June 29, 2021 Copilot technical preview; July 2020–July 2022 monthly panel."
  treatment: "Primary programming language endorsed during the Copilot technical preview (Python, JavaScript, Ruby, TypeScript, Go) versus selected non-endorsed languages."
  measures: "Lines added, commits, PR submissions, PR rework, PR reviews, and subgroup activity by pre-treatment contribution volume."
  important_limitations:
    - "Individual Copilot use is not observed; programming-language endorsement/exposure is the treatment proxy."
    - "The design is quasi-experimental DiD, not individual random assignment to Copilot use."
    - "PR rework is the study's main operationalization of technical debt; it is not a direct long-run measure of architectural debt, defects, reliability, or lifecycle cost."
    - "Core/experienced status is proxied using pre-treatment contribution volume, not a direct skill measure."
    - "The setting is Microsoft-owned OSS during the 2021 Copilot technical-preview regime, not current autonomous coding agents."
    - "Project activity and maintenance burden are different outcomes; the study does not provide one common organization-level welfare metric."

claims_supported: []
claims_weakened: []
useful_quotes: []

what_it_establishes:
  - "In the study's DiD design, Copilot-endorsed-language repositories showed higher development activity and about 2.4% more PR rework conditional on PR volume."
  - "The subgroup analysis reports a redistribution of activity: top pre-period contributors had about 19% fewer commits and 6.5% more PR reviews, while peripheral contributors increased commit and PR-submission activity."
  - "The study directly separates development-output measures from rework/review maintenance measures in one OSS setting."
what_it_does_not_establish:
  - "That individual use of Copilot was randomized or directly observed."
  - "That AI universally creates technical debt."
  - "That AI generally reduces the productivity of experienced software developers."
  - "That higher PR rework is equivalent to all forms of long-run architectural or product technical debt."
  - "That peripheral contributors are less skilled in every relevant sense or that core contribution volume is a universal expertise measure."
  - "That the reported burden pattern transports to current agentic coding systems, private-company workflows, or all OSS communities."

used_in: []
candidate_evidence:
  - EVD-0122
  - EVD-0123
notes:
  - "Surfaced by the user-supplied GPT-6 Astra Max review of manuscript V2; screened as a targeted follow-up rather than a new broad discovery run."
  - "Potential third source family for CLM-0007's aggregation-level non-equivalence rule."
```
