# EVD-0079: in-toto Statement v1 binds attestations to subject artifacts matched by digest and identifies the predicate type

```yaml
id: EVD-0079
source_id: dr-0002-in-toto-statement
status: reviewed
intake_status: accepted
adjudication_status: reviewed
type: framework
title: in-toto Statement v1 binds attestations to subject artifacts matched by digest and identifies the
  predicate type
locator:
  pages: []
  section: Fields / subject
  figure_or_table: ''
  anchor_quote: Subject artifacts are matched purely by digest
  anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup removal;
    case-insensitive matching
  source_url: https://raw.githubusercontent.com/in-toto/attestation/2dcd055e9f72e746687c306e35f4e59720ff45be/spec/v1/statement.md
  observed_heading: Fields
  artifact_sha256: cbe684a18b812b8b613d9202eb43b2ea24477f91a2ad6ca5be935185a455ebea
source_fingerprint: cbe684a18b812b8b613d9202eb43b2ea24477f91a2ad6ca5be935185a455ebea
source_statement: in-toto Statement v1 binds attestations to subject artifacts matched by digest and identifies
  the predicate type.
what_was_measured_or_examined: Targeted reading of the acquired specification/documentation passage; no
  implementation conformance or empirical test.
authors_interpretation: Not separately imported as an established conclusion. The source-statement field
  identifies reported observations or proposed rules; see source for broader interpretation.
our_use: Consider content-bound typed attestations for a released research package.
scope:
  population_or_domain: integrity/attestation
  task_or_setting: Targeted reading of the acquired specification/documentation passage; no implementation
    conformance or empirical test.
  model_or_tool: in-toto Statement layer specification
  time_context: Statement v1 at 2dcd055e9f72e746687c306e35f4e59720ff45be
caveats:
- The binding does not verify the predicate claim or replace trust in an attesting party.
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
  source_fingerprint: cbe684a18b812b8b613d9202eb43b2ea24477f91a2ad6ca5be935185a455ebea
  extracted_at: '2026-09-06'
reviews:
- actor: model
  model: GPT-5.6 Sol
  run_id: REV-0010
  blind_to_prior_reasoning: false
  source_fingerprint: cbe684a18b812b8b613d9202eb43b2ea24477f91a2ad6ca5be935185a455ebea
  criteria: source-bounded evidence adjudication against extracted DR-0002 primary-source corpus
  result: pass
  reviewed_at: '2026-09-06'
related_claims: []
tags:
- DR-0002
- reviewed-evidence
- integrity/attestation
```
