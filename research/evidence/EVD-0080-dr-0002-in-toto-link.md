# EVD-0080: in-toto Link v0.3 models one supply-chain step with product subjects and input materials

```yaml
id: EVD-0080
source_id: dr-0002-in-toto-link
status: reviewed
intake_status: accepted
adjudication_status: reviewed
type: framework
title: in-toto Link v0.3 models one supply-chain step with product subjects and input materials
locator:
  pages: []
  section: Model
  figure_or_table: ''
  anchor_quote: Every link attestation corresponds to the execution of one step
  anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup removal;
    case-insensitive matching
  source_url: https://raw.githubusercontent.com/in-toto/attestation/2dcd055e9f72e746687c306e35f4e59720ff45be/spec/predicates/link.md
  observed_heading: Model
  artifact_sha256: 23703e071424e2468382a90355493cdc2c0defe8b97250a93db2be24c14cfbb0
source_fingerprint: 23703e071424e2468382a90355493cdc2c0defe8b97250a93db2be24c14cfbb0
source_statement: in-toto Link v0.3 models one supply-chain step with product subjects and input materials.
what_was_measured_or_examined: Targeted reading of the acquired specification/documentation passage; no
  implementation conformance or empirical test.
authors_interpretation: Not separately imported as an established conclusion. The source-statement field
  identifies reported observations or proposed rules; see source for broader interpretation.
our_use: Compare extraction and verification step records against an existing attestation shape.
scope:
  population_or_domain: integrity/attestation
  task_or_setting: Targeted reading of the acquired specification/documentation passage; no implementation
    conformance or empirical test.
  model_or_tool: 'in-toto Predicate type: Link'
  time_context: Link v0.3 at 2dcd055e9f72e746687c306e35f4e59720ff45be
caveats:
- Supply-chain step metadata is not a general scientific-support relation.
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
  source_fingerprint: 23703e071424e2468382a90355493cdc2c0defe8b97250a93db2be24c14cfbb0
  extracted_at: '2026-09-06'
reviews:
- actor: model
  model: GPT-5.6 Sol
  run_id: REV-0010
  blind_to_prior_reasoning: false
  source_fingerprint: 23703e071424e2468382a90355493cdc2c0defe8b97250a93db2be24c14cfbb0
  criteria: source-bounded evidence adjudication against extracted DR-0002 primary-source corpus
  result: pass
  reviewed_at: '2026-09-06'
related_claims: []
tags:
- DR-0002
- reviewed-evidence
- integrity/attestation
```
