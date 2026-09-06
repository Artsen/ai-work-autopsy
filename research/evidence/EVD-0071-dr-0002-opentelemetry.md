# EVD-0071: The OpenTelemetry overview describes correlating traces, metrics and logs through shared context

```yaml
id: EVD-0071
source_id: dr-0002-opentelemetry
status: reviewed
intake_status: accepted
adjudication_status: reviewed
type: framework
title: The OpenTelemetry overview describes correlating traces, metrics and logs through shared context
locator:
  pages: []
  section: Unified observability signals
  figure_or_table: ''
  anchor_quote: Correlate traces, metrics, and logs
  anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup removal;
    case-insensitive matching
  source_url: https://opentelemetry.io/
  observed_heading: Unified observability signals
  artifact_sha256: 274e69f9af984c294e83fb244471d92c6238b7b89327e505e4cf2a4a5a5c0fd0
source_fingerprint: 274e69f9af984c294e83fb244471d92c6238b7b89327e505e4cf2a4a5a5c0fd0
source_statement: The OpenTelemetry overview describes correlating traces, metrics and logs through shared
  context.
what_was_measured_or_examined: Targeted reading of the acquired specification/documentation passage; no
  implementation conformance or empirical test.
authors_interpretation: Not separately imported as an established conclusion. The source-statement field
  identifies reported observations or proposed rules; see source for broader interpretation.
our_use: Assess operational correlation separately from canonical evidence records.
scope:
  population_or_domain: execution tracing
  task_or_setting: Targeted reading of the acquired specification/documentation passage; no implementation
    conformance or empirical test.
  model_or_tool: OpenTelemetry
  time_context: acquired overview HTML; no immutable release identified
caveats:
- Overview capability description, not a normative conformance test or independent performance result.
does_not_show:
- Adoption suitability, independent replication, or semantic truth merely from structural validity or
  artifact identity.
source_stated_limitations: []
source_limitation_review: Explicit limitation candidates are linked separately in this source packet;
  empty list means none separately extracted for this proposition, not that the source has no limitations.
candidate_basis: background/context only
extraction_confidence:
  locator: 'high: local anchor checked'
  scope: 'medium: targeted model extraction pending human/source adjudication'
extraction:
  actor: model
  model: unknown (Codex session; exact backend identity not independently recorded)
  run_id: dr-0002-local-intake-20260906
  source_fingerprint: 274e69f9af984c294e83fb244471d92c6238b7b89327e505e4cf2a4a5a5c0fd0
  extracted_at: '2026-09-06'
reviews:
- actor: model
  model: GPT-5.6 Sol
  run_id: REV-0010
  blind_to_prior_reasoning: false
  source_fingerprint: 274e69f9af984c294e83fb244471d92c6238b7b89327e505e4cf2a4a5a5c0fd0
  criteria: source-bounded evidence adjudication against extracted DR-0002 primary-source corpus
  result: pass
  reviewed_at: '2026-09-06'
related_claims: []
tags:
- DR-0002
- reviewed-evidence
- execution tracing
```
