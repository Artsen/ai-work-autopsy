# EVD-0070: The Trusty URI overview describes URIs containing a hash value for verifying the referenced resource

```yaml
id: EVD-0070
source_id: dr-0002-trustyuri
status: reviewed
intake_status: accepted
adjudication_status: reviewed
type: framework
title: The Trusty URI overview describes URIs containing a hash value for verifying the referenced resource
locator:
  pages: []
  section: Example
  figure_or_table: ''
  anchor_quote: hash value
  anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup removal;
    case-insensitive matching
  source_url: https://trustyuri.net/
  observed_heading: Example
  artifact_sha256: d4e96cb2108bf22d95b1ef795a68e74170b94d89acc57f98d4d968db91d8720d
source_fingerprint: d4e96cb2108bf22d95b1ef795a68e74170b94d89acc57f98d4d968db91d8720d
source_statement: The Trusty URI overview describes URIs containing a hash value for verifying the referenced
  resource.
what_was_measured_or_examined: Targeted reading of the acquired specification/documentation passage; no
  implementation conformance or empirical test.
authors_interpretation: Not separately imported as an established conclusion. The source-statement field
  identifies reported observations or proposed rules; see source for broader interpretation.
our_use: Consider content-bound identifiers as integrity aids for research objects.
scope:
  population_or_domain: integrity/attestation
  task_or_setting: Targeted reading of the acquired specification/documentation passage; no implementation
    conformance or empirical test.
  model_or_tool: Trusty URIs
  time_context: acquired overview/example HTML; no immutable release identified
caveats:
- Only the acquired overview/example was examined, not the full module specification; integrity is not
  factual truth.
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
  source_fingerprint: d4e96cb2108bf22d95b1ef795a68e74170b94d89acc57f98d4d968db91d8720d
  extracted_at: '2026-09-06'
reviews:
- actor: model
  model: GPT-5.6 Sol
  run_id: REV-0010
  blind_to_prior_reasoning: false
  source_fingerprint: d4e96cb2108bf22d95b1ef795a68e74170b94d89acc57f98d4d968db91d8720d
  criteria: source-bounded evidence adjudication against extracted DR-0002 primary-source corpus
  result: pass
  reviewed_at: '2026-09-06'
related_claims: []
tags:
- DR-0002
- reviewed-evidence
- integrity/attestation
```
