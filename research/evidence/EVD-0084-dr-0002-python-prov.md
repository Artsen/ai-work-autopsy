# EVD-0084: The Python PROV library documents import/export support for PROV-O, PROV-XML, PROV-JSON and PROV-JSONLD

```yaml
id: EVD-0084
source_id: dr-0002-python-prov
status: reviewed
intake_status: accepted
adjudication_status: reviewed
type: framework
title: The Python PROV library documents import/export support for PROV-O, PROV-XML, PROV-JSON and PROV-JSONLD
locator:
  pages: []
  section: README.md
  figure_or_table: ''
  anchor_quote: Serialization and deserialization support
  anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup removal;
    case-insensitive matching
  repository_file: README.md
  line_range:
  - 10
  - 30
  commit: d276e16d64a21393158689f10313cc6979e97abb
  source_url: https://github.com/trungdong/prov/blob/d276e16d64a21393158689f10313cc6979e97abb/README.md#L10-L30
  artifact_sha256: 031b4868aa0e67b0b0487c3633ee71c974c1db41f6859068e23ab27ba7400fd0
source_fingerprint: 031b4868aa0e67b0b0487c3633ee71c974c1db41f6859068e23ab27ba7400fd0
source_statement: The Python PROV library documents import/export support for PROV-O, PROV-XML, PROV-JSON
  and PROV-JSONLD.
what_was_measured_or_examined: Static targeted reading at the acquired immutable commit; not runtime verification
  or a whole-repository audit.
authors_interpretation: Not separately imported as an established conclusion. The source-statement field
  identifies reported observations or proposed rules; see source for broader interpretation.
our_use: Evaluate borrowing serialization for an optional lineage export.
scope:
  population_or_domain: provenance/lineage
  task_or_setting: Static targeted reading at the acquired immutable commit; not runtime verification
    or a whole-repository audit.
  model_or_tool: PROV Python library
  time_context: d276e16d64a21393158689f10313cc6979e97abb
caveats:
- Feature documentation is not a conformance test; package dependencies and round-trip behavior need a
  later bounded test.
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
  source_fingerprint: 031b4868aa0e67b0b0487c3633ee71c974c1db41f6859068e23ab27ba7400fd0
  extracted_at: '2026-09-06'
reviews:
- actor: model
  model: GPT-5.6 Sol
  run_id: REV-0010
  blind_to_prior_reasoning: false
  source_fingerprint: 031b4868aa0e67b0b0487c3633ee71c974c1db41f6859068e23ab27ba7400fd0
  criteria: source-bounded evidence adjudication against extracted DR-0002 primary-source corpus
  result: pass
  reviewed_at: '2026-09-06'
related_claims: []
tags:
- DR-0002
- reviewed-evidence
- provenance/lineage
```
