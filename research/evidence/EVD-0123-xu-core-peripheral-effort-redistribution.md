# EVD-0123 — Copilot exposure coincided with opposite development/maintenance shifts across contributor strata

```yaml
id: EVD-0123
source_id: xu-2026-copilot-maintenance-burden
status: candidate-review
intake_status: screened
adjudication_status: pending-canonical-intake
type: quasi-experimental-result
title: "Copilot exposure: core contributors' commits down about 19% and PR reviews up 6.5%, while peripheral activity increased"

locator:
  pages: [4, 20, 21]
  section: "Individual-level heterogeneous analyses / subgroup analysis"
  figure_or_table: "Figure 5 and subgroup DiD results"
  artifact_sha256: "446bd9154be2f77e77b2a316f0681573433515876aef58cdd491a9ec0f81594e"

source_fingerprint: "446bd9154be2f77e77b2a316f0681573433515876aef58cdd491a9ec0f81594e"

source_statement: >
  In subgroup difference-in-differences analyses based on pre-treatment contribution volume, the top contributor group showed
  an approximately 19% decrease in commits and a 6.5% increase in PR reviews after Copilot exposure. Peripheral contributors,
  particularly the bottom groups, increased commit activity by about 43.5% and PR submissions by about 17.7%.

what_was_measured_or_examined: >
  Monthly contributor-level commits, PR submissions, PR reviews, and repositories reviewed for 1,699 contributors to
  Microsoft-owned OSS projects. Contributor subgroups were defined by percentile of pre-treatment commit contribution volume,
  which the paper uses as a proxy for core/peripheral role and experience/project embeddedness.

authors_interpretation: >
  The authors interpret the pattern as a redistribution of work: AI lowers contribution barriers for peripheral contributors
  while increasing maintenance/review burden for core contributors, potentially crowding out their own development activity.

our_use: >
  Candidate additional support for CLM-0007 and Section 10's downstream-burden question. It provides a concrete case where an
  aggregate contribution/productivity story can hide a different burden distribution across roles and task types.

scope:
  population_or_domain: "1,699 contributors to Microsoft-owned OSS repositories; subgrouped by pre-treatment contribution volume"
  task_or_setting: "Open-source development and PR review during the GitHub Copilot technical-preview period"
  model_or_tool: "GitHub Copilot technical preview; individual usage not observed"
  time_context: "July 2020–July 2022 monthly panel; arXiv v3 dated 2026-01-28"

caveats:
  - "Core/experienced is operationalized using pre-treatment contribution volume; it is not a direct skill or seniority measure."
  - "Individual Copilot usage is not observed; exposure is inferred through the language/treatment design."
  - "The subgroup estimates are from one OSS context and should not be generalized into a universal novice-versus-expert effect."
  - "Fewer commits by core contributors are compatible with role reallocation and maintenance load; they are not a complete measure of expert productivity or value."
  - "More PR reviews measure maintenance activity, not whether every review was caused by low-quality AI-generated code."

does_not_show:
  - "That AI generally makes experienced developers 19% less productive."
  - "That less-experienced developers universally benefit more from AI."
  - "That all additional review work was caused by AI errors rather than increased contribution volume or other integration demands."
  - "That a redistribution of effort is necessarily negative for total project welfare."
  - "That the same burden distribution applies to closed-source organizations or current coding agents."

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
    criteria: "Contributor-role proxy, subgroup estimates, workload-redistribution interpretation, and non-universal experience boundary."
    result: screen-pass-pending-canonical-intake
    reviewed_at: "2026-09-07"

related_claims:
  - CLM-0007
  - CLM-0005
tags: [software-development, copilot, open-source, difference-in-differences, maintenance, contributor-roles, heterogeneity, workload-redistribution]
```

> **Screening-branch boundary:** this EVD is not canonical reviewed claim support until it is deliberately ingested/adjudicated on the canonical research line.
