# EVD-0077: MLflow Tracking organizes execution metadata and output artifacts around runs

```yaml
id: EVD-0077
source_id: dr-0002-mlflow-tracking
status: reviewed
intake_status: accepted
adjudication_status: reviewed
type: framework
title: MLflow Tracking organizes execution metadata and output artifacts around runs
locator:
  pages: []
  section: Runs
  figure_or_table: ''
  anchor_quote: Each run records metadata
  anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup removal;
    case-insensitive matching
  source_url: https://mlflow.org/docs/latest/ml/tracking/
  observed_heading: Runs[​](#runs)
  artifact_sha256: e313b97a929d80917da964c5dec2465e18c8cea41a6dd741e02f77a65baee1e3
source_fingerprint: e313b97a929d80917da964c5dec2465e18c8cea41a6dd741e02f77a65baee1e3
source_statement: MLflow Tracking organizes execution metadata and output artifacts around runs.
what_was_measured_or_examined: Targeted reading of the acquired specification/documentation passage; no
  implementation conformance or empirical test.
authors_interpretation: Not separately imported as an established conclusion. The source-statement field
  identifies reported observations or proposed rules; see source for broader interpretation.
our_use: Compare invocation-level parameters, metrics and artifacts with existing experiment manifests.
scope:
  population_or_domain: execution tracing
  task_or_setting: Targeted reading of the acquired specification/documentation passage; no implementation
    conformance or empirical test.
  model_or_tool: ML Experiment Tracking | MLflow AI Platform
  time_context: latest documentation snapshot; exact release not identified
caveats:
- Acquired mutable documentation does not identify an exact software release or establish evidence support.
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
  source_fingerprint: e313b97a929d80917da964c5dec2465e18c8cea41a6dd741e02f77a65baee1e3
  extracted_at: '2026-09-06'
reviews:
- actor: model
  model: GPT-5.6 Sol
  run_id: REV-0010
  blind_to_prior_reasoning: false
  source_fingerprint: e313b97a929d80917da964c5dec2465e18c8cea41a6dd741e02f77a65baee1e3
  criteria: source-bounded evidence adjudication against extracted DR-0002 primary-source corpus
  result: pass
  reviewed_at: '2026-09-06'
related_claims: []
tags:
- DR-0002
- reviewed-evidence
- execution tracing
```
