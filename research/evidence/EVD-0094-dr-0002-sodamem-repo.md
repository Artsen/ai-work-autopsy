# EVD-0094: SodaMem source-span storage includes turn identity, character offsets, text hash and alignment-method/confidence fields

```yaml
id: EVD-0094
source_id: dr-0002-sodamem-repo
status: extracted
intake_status: candidate
adjudication_status: unadjudicated
type: framework
title: SodaMem source-span storage includes turn identity, character offsets, text hash and alignment-method/confidence
  fields
locator:
  pages: []
  section: sodamem/memory/storage/schema.py
  figure_or_table: ''
  anchor_quote: CREATE TABLE IF NOT EXISTS source_spans
  anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup removal;
    case-insensitive matching
  repository_file: sodamem/memory/storage/schema.py
  line_range:
  - 61
  - 105
  commit: 5c953a105b1bd772e747a51d3cc5bb9a31e32c16
  source_url: https://github.com/SodaMem/SodaMem/blob/5c953a105b1bd772e747a51d3cc5bb9a31e32c16/sodamem/memory/storage/schema.py#L61-L105
  artifact_sha256: 5231666e24a306c8f2df7c3d77361dfe1f74f2b2a47d2bbc509249a962cb6c17
source_fingerprint: 5231666e24a306c8f2df7c3d77361dfe1f74f2b2a47d2bbc509249a962cb6c17
source_statement: SodaMem source-span storage includes turn identity, character offsets, text hash and
  alignment-method/confidence fields.
what_was_measured_or_examined: Static targeted reading at the acquired immutable commit; not runtime verification
  or a whole-repository audit.
authors_interpretation: Not separately imported as an established conclusion. The source-statement field
  identifies reported observations or proposed rules; see source for broader interpretation.
our_use: Compare exact-source locators and extraction confidence with memory fact storage.
scope:
  population_or_domain: memory/state provenance
  task_or_setting: Static targeted reading at the acquired immutable commit; not runtime verification
    or a whole-repository audit.
  model_or_tool: 'SodaMem: memory implementation'
  time_context: 5c953a105b1bd772e747a51d3cc5bb9a31e32c16
caveats:
- Stored confidence defaults and offsets are not proof that alignment or inferred facts are correct.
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
  source_fingerprint: 5231666e24a306c8f2df7c3d77361dfe1f74f2b2a47d2bbc509249a962cb6c17
  extracted_at: '2026-09-06'
reviews: []
related_claims: []
tags:
- DR-0002
- candidate-intake
- memory/state provenance
```
