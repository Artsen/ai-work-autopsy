# EVD-0122 — Copilot-exposed OSS projects showed higher development activity and more PR rework

```yaml
id: EVD-0122
source_id: xu-2026-copilot-maintenance-burden
status: candidate-review
intake_status: screened
adjudication_status: pending-canonical-intake
type: quasi-experimental-result
title: "Copilot-language exposure: higher development activity with about 2.4% more PR rework conditional on PR volume"

locator:
  pages: [3, 4, 18]
  section: "Data and Methods; project-level results / PR rework"
  figure_or_table: "Figure 4 and project-level DiD results"
  artifact_sha256: "446bd9154be2f77e77b2a316f0681573433515876aef58cdd491a9ec0f81594e"

source_fingerprint: "446bd9154be2f77e77b2a316f0681573433515876aef58cdd491a9ec0f81594e"

source_statement: >
  In a difference-in-differences design using Microsoft-owned OSS repositories, projects whose primary programming language
  was endorsed during GitHub Copilot's 2021 technical preview showed higher development activity. Conditional on the number
  of PRs submitted, treatment repositories experienced approximately 2.4% more PR rework, operationalized as additional
  commits/amendments after initial PR submission.

what_was_measured_or_examined: >
  Monthly repository-level lines added, commits, PR submissions, and PR rework from July 2020 through July 2022 for 2,755
  Microsoft-owned repositories. Treatment/control status was based on whether the repository's primary programming language
  was endorsed by Copilot during the technical preview.

authors_interpretation: >
  The authors interpret increased PR rework as realized remediation effort and an indicator of greater technical-debt pressure
  accompanying higher code-development activity after Copilot exposure.

our_use: >
  Candidate additional support for CLM-0007's narrow aggregation/outcome-level rule: a favorable development-output signal
  can coexist with increased maintenance/rework burden, so output volume alone does not establish a favorable higher-level
  project outcome.

scope:
  population_or_domain: "2,755 Microsoft-owned OSS repositories; 1,660 endorsed-language treatment and 1,095 control"
  task_or_setting: "Open-source software contribution and PR integration during the 2021 GitHub Copilot technical-preview regime"
  model_or_tool: "GitHub Copilot technical preview; exposure proxied by programming-language endorsement"
  time_context: "July 2020–July 2022 monthly panel; arXiv v3 dated 2026-01-28"

caveats:
  - "Individual Copilot use was not observed; programming-language endorsement is an exposure proxy."
  - "This is a quasi-experimental DiD design, not individual random assignment to Copilot use."
  - "The 2.4% result is PR rework conditional on PR volume, not a direct measure of architectural debt, defect rates, reliability, or lifecycle cost."
  - "The treatment and control groups differ by programming language; the design relies on DiD identification and parallel-trends/robustness evidence rather than randomized tool assignment."
  - "Higher development activity and higher rework are different outcomes; the study does not provide one common net project-welfare score."

does_not_show:
  - "That GitHub Copilot universally creates technical debt."
  - "That every AI-generated contribution requires more rework."
  - "That the observed rework implies worse long-run software quality in every treated repository."
  - "That current autonomous coding agents have the same effect."
  - "That development-output gains are unreal or irrelevant."

extraction:
  actor: model
  model: "GPT-5.6 Sol"
  run_id: "REV-0020-Astra-followup-Xu-screening-20260907"
  source_fingerprint: "446bd9154be2f77e77b2a316f0681573433515876aef58cdd491a9ec0f81594e"
  extracted_at: "2026-09-07"

reviews:
  - actor: model
    model: "GPT-5.6 Sol"
    run_id: "REV-0020-Astra-followup-Xu-screening-20260907"
    blind_to_prior_reasoning: false
    source_fingerprint: "446bd9154be2f77e77b2a316f0681573433515876aef58cdd491a9ec0f81594e"
    criteria: "Treatment proxy, PR-rework operationalization, 2.4% estimate scope, causal-language boundary, CLM-0007 fit."
    result: screen-pass-pending-canonical-intake
    reviewed_at: "2026-09-07"

related_claims:
  - CLM-0007
tags: [software-development, copilot, open-source, difference-in-differences, maintenance, rework, technical-debt-proxy, outcome-levels]
```

> **Screening-branch boundary:** this EVD is not canonical reviewed claim support until it is deliberately ingested/adjudicated on the canonical research line.
