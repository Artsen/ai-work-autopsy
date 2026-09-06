# EVD-0060: YesWorkflow extracts workflow structure from script annotations without an engine

```yaml
id: EVD-0060
source_id: dr-0002-yesworkflow
status: reviewed
intake_status: accepted
adjudication_status: reviewed
type: framework
title: YesWorkflow extracts workflow structure from script annotations without an engine
locator:
  pages:
  - 1
  section: ''
  figure_or_table: ''
  anchor_quote: annotate existing scripts with special comments
  anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup removal;
    case-insensitive matching
  source_url: https://arxiv.org/pdf/1502.02403v1
  artifact_sha256: 63988efd2b912e64135303ebd6ab521136b87ca775cc132261fe0bfb23487708
source_fingerprint: 63988efd2b912e64135303ebd6ab521136b87ca775cc132261fe0bfb23487708
source_statement: YesWorkflow recovers workflow-like module and dataflow structure from specially annotated
  script comments without requiring execution inside a workflow engine.
what_was_measured_or_examined: Prospective workflow-information extraction from author-supplied annotations.
authors_interpretation: Not separately imported as an established conclusion. The source-statement field
  identifies reported observations or proposed rules; see source for broader interpretation.
our_use: Consider lightweight readable compendium annotations before adopting a runtime workflow system.
scope:
  population_or_domain: research-compendium practice
  task_or_setting: Prospective workflow-information extraction from author-supplied annotations.
  model_or_tool: 'YesWorkflow: A User-Oriented, Language-Independent Tool for Recovering Workflow Information
    from Scripts'
  time_context: 1502.02403v1
caveats:
- Annotations describe intended structure, not necessarily an observed execution or verified semantic
  result.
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
  source_fingerprint: 63988efd2b912e64135303ebd6ab521136b87ca775cc132261fe0bfb23487708
  extracted_at: '2026-09-06'
reviews:
- actor: model
  model: GPT-5.6 Sol
  run_id: REV-0010
  blind_to_prior_reasoning: false
  source_fingerprint: 63988efd2b912e64135303ebd6ab521136b87ca775cc132261fe0bfb23487708
  criteria: source-bounded evidence adjudication against extracted DR-0002 primary-source corpus
  result: pass
  reviewed_at: '2026-09-06'
related_claims: []
tags:
- DR-0002
- reviewed-evidence
- research-compendium practice
```
