# EVD-0036: AgentTrace uses three telemetry surfaces

```yaml
id: EVD-0036
source_id: dr-0002-agenttrace
status: reviewed
intake_status: accepted
adjudication_status: reviewed
type: framework
title: AgentTrace uses three telemetry surfaces
locator:
  pages:
  - 2
  section: ''
  figure_or_table: ''
  anchor_quote: three disjoint but composable surfaces of agent execution
  anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup removal;
    case-insensitive matching
  source_url: https://arxiv.org/pdf/2602.10133v1
  artifact_sha256: ac15fc5be0bfcf073df687ef6a951ff5cebc89591b54c59f78c451e4bbc51583
source_fingerprint: ac15fc5be0bfcf073df687ef6a951ff5cebc89591b54c59f78c451e4bbc51583
source_statement: AgentTrace describes operational, cognitive and contextual telemetry surfaces, with
  operational method events and contextual external-system interactions linked through trace context.
what_was_measured_or_examined: System/schema description in Methodology; not a measured security guarantee.
authors_interpretation: Not separately imported as an established conclusion. The source-statement field
  identifies reported observations or proposed rules; see source for broader interpretation.
our_use: Borrow distinctions between invocation metadata and observed content if tracing is later needed.
scope:
  population_or_domain: execution tracing
  task_or_setting: System/schema description in Methodology; not a measured security guarantee.
  model_or_tool: 'AgentTrace: A Structured Logging Framework for Agent System Observability'
  time_context: 2602.10133v1
caveats:
- Its cognitive surface extracts available prompts/completions or formatted reasoning; this does not establish
  access to all hidden model state.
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
reviews:
- actor: model
  model: GPT-5.6 Sol
  run_id: REV-0010
  blind_to_prior_reasoning: false
  source_fingerprint: ac15fc5be0bfcf073df687ef6a951ff5cebc89591b54c59f78c451e4bbc51583
  criteria: source-bounded evidence adjudication against extracted DR-0002 primary-source corpus
  result: pass
  reviewed_at: '2026-09-06'
related_claims: []
tags:
- DR-0002
- reviewed-evidence
- execution tracing
```
