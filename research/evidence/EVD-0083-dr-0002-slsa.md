# EVD-0083: SLSA provenance separates buildDefinition inputs from runDetails for the particular build execution

```yaml
id: EVD-0083
source_id: dr-0002-slsa
status: reviewed
intake_status: accepted
adjudication_status: reviewed
type: framework
title: SLSA provenance separates buildDefinition inputs from runDetails for the particular build execution
locator:
  pages: []
  section: Provenance
  figure_or_table: ''
  anchor_quote: Details specific to this particular execution of the build
  anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup removal;
    case-insensitive matching
  source_url: https://slsa.dev/spec/v1.1/provenance
  observed_heading: Provenance
  artifact_sha256: d6f9509b9921880ef455475daeb0fe32903405cb702ebd471eb4d3460ee4eb44
source_fingerprint: d6f9509b9921880ef455475daeb0fe32903405cb702ebd471eb4d3460ee4eb44
source_statement: SLSA provenance separates buildDefinition inputs from runDetails for the particular
  build execution.
what_was_measured_or_examined: Targeted reading of the acquired specification/documentation passage; no
  implementation conformance or empirical test.
authors_interpretation: Not separately imported as an established conclusion. The source-statement field
  identifies reported observations or proposed rules; see source for broader interpretation.
our_use: Compare separating committed experiment configuration from observed run metadata.
scope:
  population_or_domain: integrity/attestation
  task_or_setting: Targeted reading of the acquired specification/documentation passage; no implementation
    conformance or empirical test.
  model_or_tool: 'SLSA v1.1: Provenance'
  time_context: SLSA specification v1.1 provenance page (retired); predicate https://slsa.dev/provenance/v1
caveats:
- The acquired v1.1 page is marked retired; its provenance predicate is v1, and no current-version adoption
  is implied.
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
  source_fingerprint: d6f9509b9921880ef455475daeb0fe32903405cb702ebd471eb4d3460ee4eb44
  extracted_at: '2026-09-06'
reviews:
- actor: model
  model: GPT-5.6 Sol
  run_id: REV-0010
  blind_to_prior_reasoning: false
  source_fingerprint: d6f9509b9921880ef455475daeb0fe32903405cb702ebd471eb4d3460ee4eb44
  criteria: source-bounded evidence adjudication against extracted DR-0002 primary-source corpus
  result: pass
  reviewed_at: '2026-09-06'
related_claims: []
tags:
- DR-0002
- reviewed-evidence
- integrity/attestation
```
