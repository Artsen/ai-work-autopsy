# EVD-0075: SWHID core identifiers bind software objects to cryptographic hashes with object-type-specific construction rules

```yaml
id: EVD-0075
source_id: dr-0002-swhid
status: reviewed
intake_status: accepted
adjudication_status: reviewed
type: framework
title: SWHID core identifiers bind software objects to cryptographic hashes with object-type-specific
  construction rules
locator:
  pages: []
  section: 'Clause 5: Core Identifiers'
  figure_or_table: ''
  anchor_quote: hash value computed from the content and relevant metadata
  anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup removal;
    case-insensitive matching
  source_url: https://www.swhid.org/swhid-specification/v1.2/5.Core_identifiers/
  observed_heading: 5.1 General[¶](#51-general)
  artifact_sha256: 3f26a214812902a40280dbd2cc140debe82ee2f685eff37e052af12f03f64f6d
source_fingerprint: 3f26a214812902a40280dbd2cc140debe82ee2f685eff37e052af12f03f64f6d
source_statement: SWHID core identifiers bind software objects to cryptographic hashes with object-type-specific
  construction rules.
what_was_measured_or_examined: Targeted reading of the acquired specification/documentation passage; no
  implementation conformance or empirical test.
authors_interpretation: Not separately imported as an established conclusion. The source-statement field
  identifies reported observations or proposed rules; see source for broader interpretation.
our_use: Keep software revision/content identity distinct from project SHA-256 artifact identity.
scope:
  population_or_domain: integrity/attestation
  task_or_setting: Targeted reading of the acquired specification/documentation passage; no implementation
    conformance or empirical test.
  model_or_tool: 'SWHID: Software Heritage identifiers, specification 1.2'
  time_context: SWHID specification 1.2 plus acquired landing page; not ISO full text
caveats:
- A SWHID content identifier uses the specified object encoding, not an interchangeable plain-file SHA-256.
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
  source_fingerprint: 3f26a214812902a40280dbd2cc140debe82ee2f685eff37e052af12f03f64f6d
  extracted_at: '2026-09-06'
reviews:
- actor: model
  model: GPT-5.6 Sol
  run_id: REV-0010
  blind_to_prior_reasoning: false
  source_fingerprint: 3f26a214812902a40280dbd2cc140debe82ee2f685eff37e052af12f03f64f6d
  criteria: source-bounded evidence adjudication against extracted DR-0002 primary-source corpus
  result: pass
  reviewed_at: '2026-09-06'
related_claims: []
tags:
- DR-0002
- reviewed-evidence
- integrity/attestation
```
