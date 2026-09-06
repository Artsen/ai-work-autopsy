# EVD-0095: Graphiti EntityEdge stores source episode references alongside validity and invalidation timestamps

```yaml
id: EVD-0095
source_id: dr-0002-graphiti
status: reviewed
intake_status: accepted
adjudication_status: reviewed
type: framework
title: Graphiti EntityEdge stores source episode references alongside validity and invalidation timestamps
locator:
  pages: []
  section: graphiti_core/edges.py
  figure_or_table: ''
  anchor_quote: 'class EntityEdge(Edge):'
  anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup removal;
    case-insensitive matching
  repository_file: graphiti_core/edges.py
  line_range:
  - 235
  - 291
  commit: 547422865cca9fb5a82915c074d899428c145ff4
  source_url: https://github.com/getzep/graphiti/blob/547422865cca9fb5a82915c074d899428c145ff4/graphiti_core/edges.py#L235-L291
  artifact_sha256: 0151d72ebfb057033c6d52a163e22f252f67b915722e14315b685c7831b3b1c6
source_fingerprint: 0151d72ebfb057033c6d52a163e22f252f67b915722e14315b685c7831b3b1c6
source_statement: Graphiti EntityEdge stores source episode references alongside validity and invalidation
  timestamps.
what_was_measured_or_examined: Static targeted reading at the acquired immutable commit; not runtime verification
  or a whole-repository audit.
authors_interpretation: Not separately imported as an established conclusion. The source-statement field
  identifies reported observations or proposed rules; see source for broader interpretation.
our_use: Compare temporal applicability with record creation and source provenance.
scope:
  population_or_domain: memory/state provenance
  task_or_setting: Static targeted reading at the acquired immutable commit; not runtime verification
    or a whole-repository audit.
  model_or_tool: 'Graphiti: temporal context graphs'
  time_context: 547422865cca9fb5a82915c074d899428c145ff4
caveats:
- The code labels extracted content a fact; that label must not be imported as adjudicated truth.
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
  source_fingerprint: 0151d72ebfb057033c6d52a163e22f252f67b915722e14315b685c7831b3b1c6
  extracted_at: '2026-09-06'
reviews:
- actor: model
  model: GPT-5.6 Sol
  run_id: REV-0010
  blind_to_prior_reasoning: false
  source_fingerprint: 0151d72ebfb057033c6d52a163e22f252f67b915722e14315b685c7831b3b1c6
  criteria: source-bounded evidence adjudication against extracted DR-0002 primary-source corpus
  result: pass
  reviewed_at: '2026-09-06'
related_claims: []
tags:
- DR-0002
- reviewed-evidence
- memory/state provenance
```
