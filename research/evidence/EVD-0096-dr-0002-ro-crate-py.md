# EVD-0096: The acquired ro-crate-py implementation defaults metadata to RO-Crate 1.2 and enumerates supported 1.0, 1.1 and 1.2 variants

```yaml
id: EVD-0096
source_id: dr-0002-ro-crate-py
status: reviewed
intake_status: accepted
adjudication_status: reviewed
type: framework
title: The acquired ro-crate-py implementation defaults metadata to RO-Crate 1.2 and enumerates supported
  1.0, 1.1 and 1.2 variants
locator:
  pages: []
  section: rocrate/model/metadata.py
  figure_or_table: ''
  anchor_quote: DEFAULT_VERSION = "1.2"
  anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup removal;
    case-insensitive matching
  repository_file: rocrate/model/metadata.py
  line_range:
  - 31
  - 51
  commit: 05effe591443934e48e3fe59c53d7bc01a3334e0
  source_url: https://github.com/ResearchObject/ro-crate-py/blob/05effe591443934e48e3fe59c53d7bc01a3334e0/rocrate/model/metadata.py#L31-L51
  artifact_sha256: 91c5ae78e88f8db1556b8baa079cb6499ff58af83133a75a8e3ed083f6cb0fe3
source_fingerprint: 91c5ae78e88f8db1556b8baa079cb6499ff58af83133a75a8e3ed083f6cb0fe3
source_statement: The acquired ro-crate-py implementation defaults metadata to RO-Crate 1.2 and enumerates
  supported 1.0, 1.1 and 1.2 variants.
what_was_measured_or_examined: Static targeted reading at the acquired immutable commit; not runtime verification
  or a whole-repository audit.
authors_interpretation: Not separately imported as an established conclusion. The source-statement field
  identifies reported observations or proposed rules; see source for broader interpretation.
our_use: Assess version-pinned export tooling rather than implementing crate serialization from scratch.
scope:
  population_or_domain: research-compendium practice
  task_or_setting: Static targeted reading at the acquired immutable commit; not runtime verification
    or a whole-repository audit.
  model_or_tool: 'ro-crate-py: Research Object Crate library'
  time_context: 05effe591443934e48e3fe59c53d7bc01a3334e0
caveats:
- Static version declarations are not a conformance or round-trip interoperability test.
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
  source_fingerprint: 91c5ae78e88f8db1556b8baa079cb6499ff58af83133a75a8e3ed083f6cb0fe3
  extracted_at: '2026-09-06'
reviews:
- actor: model
  model: GPT-5.6 Sol
  run_id: REV-0010
  blind_to_prior_reasoning: false
  source_fingerprint: 91c5ae78e88f8db1556b8baa079cb6499ff58af83133a75a8e3ed083f6cb0fe3
  criteria: source-bounded evidence adjudication against extracted DR-0002 primary-source corpus
  result: pass
  reviewed_at: '2026-09-06'
related_claims: []
tags:
- DR-0002
- reviewed-evidence
- research-compendium practice
```
