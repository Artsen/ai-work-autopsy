# EVD-0076: SWHID line qualifiers use one-based line numbers and inclusive line ranges within a content object

```yaml
id: EVD-0076
source_id: dr-0002-swhid
status: reviewed
intake_status: accepted
adjudication_status: reviewed
type: framework
title: SWHID line qualifiers use one-based line numbers and inclusive line ranges within a content object
locator:
  pages: []
  section: 'Clause 6: Qualified Identifiers'
  figure_or_table: ''
  anchor_quote: Line numbers start from 1, and the range is inclusive
  anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup removal;
    case-insensitive matching
  source_url: https://www.swhid.org/swhid-specification/v1.2/6.Qualified_identifiers/
  observed_heading: 6.2.2 Lines qualifier[¶](#622-lines-qualifier)
  artifact_sha256: f6c2cc64541661c931d3e5b17eee7c539ae3d293314aa5e7cb87ac0667e2111a
source_fingerprint: f6c2cc64541661c931d3e5b17eee7c539ae3d293314aa5e7cb87ac0667e2111a
source_statement: SWHID line qualifiers use one-based line numbers and inclusive line ranges within a
  content object.
what_was_measured_or_examined: Targeted reading of the acquired specification/documentation passage; no
  implementation conformance or empirical test.
authors_interpretation: Not separately imported as an established conclusion. The source-statement field
  identifies reported observations or proposed rules; see source for broader interpretation.
our_use: Borrow precise source-code locators bound to immutable content or revision identity.
scope:
  population_or_domain: integrity/attestation
  task_or_setting: Targeted reading of the acquired specification/documentation passage; no implementation
    conformance or empirical test.
  model_or_tool: 'SWHID: Software Heritage identifiers, specification 1.2'
  time_context: SWHID specification 1.2 plus acquired landing page; not ISO full text
caveats:
- A qualifier supplies context; it does not establish execution or semantic correctness.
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
  source_fingerprint: f6c2cc64541661c931d3e5b17eee7c539ae3d293314aa5e7cb87ac0667e2111a
  extracted_at: '2026-09-06'
reviews:
- actor: model
  model: GPT-5.6 Sol
  run_id: REV-0010
  blind_to_prior_reasoning: false
  source_fingerprint: f6c2cc64541661c931d3e5b17eee7c539ae3d293314aa5e7cb87ac0667e2111a
  criteria: source-bounded evidence adjudication against extracted DR-0002 primary-source corpus
  result: pass
  reviewed_at: '2026-09-06'
related_claims: []
tags:
- DR-0002
- reviewed-evidence
- integrity/attestation
```
