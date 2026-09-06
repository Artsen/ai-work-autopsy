# EVD-0040: Agent-Sentry reports inconsistent benign-acceptance percentages in its opening summary

```yaml
id: EVD-0040
source_id: dr-0002-agent-sentry
status: reviewed
intake_status: accepted
adjudication_status: reviewed
type: limitation
title: Agent-Sentry reports inconsistent benign-acceptance percentages in its opening summary
locator:
  pages:
  - 1
  section: ''
  figure_or_table: ''
  anchor_quote: allowing 95.1% of benign executions
  anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup removal;
    case-insensitive matching
  source_url: https://arxiv.org/pdf/2603.22868v2
  artifact_sha256: 4c613eecfb4b01b435b676cade77e8c5f311431dee3bcf2d81804e22d893d514
  additional_locators:
  - pages:
    - 2
    section: ''
    figure_or_table: ''
    anchor_quote: allowing 95.4% of benign
    anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup
      removal; case-insensitive matching
    source_url: https://arxiv.org/pdf/2603.22868v2
    artifact_sha256: 4c613eecfb4b01b435b676cade77e8c5f311431dee3bcf2d81804e22d893d514
source_fingerprint: 4c613eecfb4b01b435b676cade77e8c5f311431dee3bcf2d81804e22d893d514
source_statement: For the AgentDojo/AgentDyn summary, the abstract states 95.1% benign executions allowed,
  whereas the introduction states 95.4%; both passages report 94.3% of successful injections blocked.
what_was_measured_or_examined: Comparison of the paper's abstract and introduction, not a recomputation
  of benchmark results.
authors_interpretation: Not separately imported as an established conclusion. The source-statement field
  identifies reported observations or proposed rules; see source for broader interpretation.
our_use: Queue denominator/table reconciliation before importing a headline effectiveness number.
scope:
  population_or_domain: evaluation/verification
  task_or_setting: Comparison of the paper's abstract and introduction, not a recomputation of benchmark
    results.
  model_or_tool: 'Agent-Sentry: Bounding LLM Agents via Execution Provenance'
  time_context: 2603.22868v2
caveats:
- This detects a textual discrepancy, not which percentage is correct or whether the underlying experiment
  is invalid.
does_not_show:
- Adoption suitability, independent replication, or semantic truth merely from structural validity or
  artifact identity.
source_stated_limitations: []
source_limitation_review: Explicit limitation candidates are linked separately in this source packet;
  empty list means none separately extracted for this proposition, not that the source has no limitations.
candidate_basis: direct
extraction_confidence:
  locator: 'high: local anchor checked'
  scope: 'medium: targeted model extraction pending human/source adjudication'
extraction:
  actor: model
  model: unknown (Codex session; exact backend identity not independently recorded)
  run_id: dr-0002-local-intake-20260906
  source_fingerprint: 4c613eecfb4b01b435b676cade77e8c5f311431dee3bcf2d81804e22d893d514
  extracted_at: '2026-09-06'
reviews:
- actor: model
  model: GPT-5.6 Sol
  run_id: REV-0010
  blind_to_prior_reasoning: false
  source_fingerprint: 4c613eecfb4b01b435b676cade77e8c5f311431dee3bcf2d81804e22d893d514
  criteria: source-bounded evidence adjudication against extracted DR-0002 primary-source corpus
  result: pass
  reviewed_at: '2026-09-06'
related_claims: []
tags:
- DR-0002
- reviewed-evidence
- evaluation/verification
```
