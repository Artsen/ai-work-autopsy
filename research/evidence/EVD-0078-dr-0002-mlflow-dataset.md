# EVD-0078: MLflow dataset documentation distinguishes dataset name, digest, source, schema and profile metadata

```yaml
id: EVD-0078
source_id: dr-0002-mlflow-dataset
status: reviewed
intake_status: accepted
adjudication_status: reviewed
type: framework
title: MLflow dataset documentation distinguishes dataset name, digest, source, schema and profile metadata
locator:
  pages: []
  section: Dataset[​](#dataset)
  figure_or_table: ''
  anchor_quote: 'Digest: Unique hash/fingerprint for dataset identification'
  anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup removal;
    case-insensitive matching
  source_url: https://mlflow.org/docs/latest/ml/dataset/
  observed_heading: Dataset[​](#dataset)
  artifact_sha256: 8878e3232820724604161e21517ebc9baedf50037a90243a68a8a3b81f704766
source_fingerprint: 8878e3232820724604161e21517ebc9baedf50037a90243a68a8a3b81f704766
source_statement: MLflow dataset documentation distinguishes dataset name, digest, source, schema and
  profile metadata.
what_was_measured_or_examined: Targeted reading of the acquired specification/documentation passage; no
  implementation conformance or empirical test.
authors_interpretation: Not separately imported as an established conclusion. The source-statement field
  identifies reported observations or proposed rules; see source for broader interpretation.
our_use: Keep dataset origin, content fingerprint and descriptive metadata separate in any future export.
scope:
  population_or_domain: provenance/lineage
  task_or_setting: Targeted reading of the acquired specification/documentation passage; no implementation
    conformance or empirical test.
  model_or_tool: ML Dataset Tracking | MLflow AI Platform
  time_context: latest documentation snapshot; exact release not identified
caveats:
- Do not assume its dataset digest is the project artifact SHA-256 or that source metadata captures every
  transformation.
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
  source_fingerprint: 8878e3232820724604161e21517ebc9baedf50037a90243a68a8a3b81f704766
  extracted_at: '2026-09-06'
reviews:
- actor: model
  model: GPT-5.6 Sol
  run_id: REV-0010
  blind_to_prior_reasoning: false
  source_fingerprint: 8878e3232820724604161e21517ebc9baedf50037a90243a68a8a3b81f704766
  criteria: source-bounded evidence adjudication against extracted DR-0002 primary-source corpus
  result: pass
  reviewed_at: '2026-09-06'
related_claims: []
tags:
- DR-0002
- reviewed-evidence
- provenance/lineage
```
