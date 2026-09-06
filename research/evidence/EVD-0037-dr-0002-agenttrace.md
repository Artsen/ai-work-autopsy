# EVD-0037: AgentTrace operational and cognitive records use JSONL with OTel export

```yaml
id: EVD-0037
source_id: dr-0002-agenttrace
status: extracted
intake_status: candidate
adjudication_status: unadjudicated
type: framework
title: AgentTrace operational and cognitive records use JSONL with OTel export
locator:
  pages:
  - 4
  section: ''
  figure_or_table: ''
  anchor_quote: Operational and cognitive events are persisted to JSONL
  anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup removal;
    case-insensitive matching
  source_url: https://arxiv.org/pdf/2602.10133v1
  artifact_sha256: ac15fc5be0bfcf073df687ef6a951ff5cebc89591b54c59f78c451e4bbc51583
source_fingerprint: ac15fc5be0bfcf073df687ef6a951ff5cebc89591b54c59f78c451e4bbc51583
source_statement: The implementation describes JSONL persistence for operational and cognitive events
  and primarily OpenTelemetry export for contextual events, with optional local mirroring.
what_was_measured_or_examined: Implementation description under Log Schema and Local Sinks.
authors_interpretation: Not separately imported as an established conclusion. The source-statement field
  identifies reported observations or proposed rules; see source for broader interpretation.
our_use: Compare interoperability through event export with replacing canonical research records.
scope:
  population_or_domain: execution tracing
  task_or_setting: Implementation description under Log Schema and Local Sinks.
  model_or_tool: 'AgentTrace: A Structured Logging Framework for Agent System Observability'
  time_context: 2602.10133v1
caveats:
- The paper's diagram places privacy/redaction in future work; logging content must not be assumed credential-safe.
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
  source_fingerprint: ac15fc5be0bfcf073df687ef6a951ff5cebc89591b54c59f78c451e4bbc51583
  extracted_at: '2026-09-06'
reviews: []
related_claims: []
tags:
- DR-0002
- candidate-intake
- execution tracing
```
