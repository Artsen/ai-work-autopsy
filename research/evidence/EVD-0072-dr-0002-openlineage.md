# EVD-0072: OpenLineage distinguishes runtime RunEvents from design-time JobEvents and DatasetEvents that are not associated with a Run

```yaml
id: EVD-0072
source_id: dr-0002-openlineage
status: reviewed
intake_status: accepted
adjudication_status: reviewed
type: framework
title: OpenLineage distinguishes runtime RunEvents from design-time JobEvents and DatasetEvents that are
  not associated with a Run
locator:
  pages: []
  section: Object Model
  figure_or_table: ''
  anchor_quote: Design lineage events
  anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup removal;
    case-insensitive matching
  source_url: https://openlineage.io/docs/spec/object-model/
  observed_heading: Object Model
  artifact_sha256: fd342db98e8867289ca9c596c3143c38aadf3b9e0f72bf488c7fa46c83d67eeb
source_fingerprint: fd342db98e8867289ca9c596c3143c38aadf3b9e0f72bf488c7fa46c83d67eeb
source_statement: OpenLineage distinguishes runtime RunEvents from design-time JobEvents and DatasetEvents
  that are not associated with a Run.
what_was_measured_or_examined: Targeted reading of the acquired specification/documentation passage; no
  implementation conformance or empirical test.
authors_interpretation: Not separately imported as an established conclusion. The source-statement field
  identifies reported observations or proposed rules; see source for broader interpretation.
our_use: Keep planned artifact relationships separate from observations of actual execution.
scope:
  population_or_domain: provenance/lineage
  task_or_setting: Targeted reading of the acquired specification/documentation passage; no implementation
    conformance or empirical test.
  model_or_tool: Object Model | OpenLineage
  time_context: Object Model documentation; page displays 1.53.0; acquired HTML fingerprint
caveats:
- The acquired object-model page is not the complete versioned schema corpus.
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
  source_fingerprint: fd342db98e8867289ca9c596c3143c38aadf3b9e0f72bf488c7fa46c83d67eeb
  extracted_at: '2026-09-06'
reviews:
- actor: model
  model: GPT-5.6 Sol
  run_id: REV-0010
  blind_to_prior_reasoning: false
  source_fingerprint: fd342db98e8867289ca9c596c3143c38aadf3b9e0f72bf488c7fa46c83d67eeb
  criteria: source-bounded evidence adjudication against extracted DR-0002 primary-source corpus
  result: pass
  reviewed_at: '2026-09-06'
related_claims: []
tags:
- DR-0002
- reviewed-evidence
- provenance/lineage
```
