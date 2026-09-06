# EVD-0090: FActScore implementation applies a gamma-dependent fact-count penalty to supported-fact precision when gamma is enabled

```yaml
id: EVD-0090
source_id: dr-0002-factscore-repo
status: reviewed
intake_status: accepted
adjudication_status: reviewed
type: framework
title: FActScore implementation applies a gamma-dependent fact-count penalty to supported-fact precision
  when gamma is enabled
locator:
  pages: []
  section: factscore/factscorer.py
  figure_or_table: ''
  anchor_quote: penalty = 1.0 if len(facts)>gamma
  anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup removal;
    case-insensitive matching
  repository_file: factscore/factscorer.py
  line_range:
  - 179
  - 199
  commit: f28272deffcf33efc1f1117d5479c10bb75221a9
  source_url: https://github.com/shmsw25/FActScore/blob/f28272deffcf33efc1f1117d5479c10bb75221a9/factscore/factscorer.py#L179-L199
  artifact_sha256: d6f61090ad3e2d0cdb84c46c48d27278c2be3c2ae5f3fec2268771a8413e4cdb
source_fingerprint: d6f61090ad3e2d0cdb84c46c48d27278c2be3c2ae5f3fec2268771a8413e4cdb
source_statement: FActScore implementation applies a gamma-dependent fact-count penalty to supported-fact
  precision when gamma is enabled.
what_was_measured_or_examined: Static targeted reading at the acquired immutable commit; not runtime verification
  or a whole-repository audit.
authors_interpretation: Not separately imported as an established conclusion. The source-statement field
  identifies reported observations or proposed rules; see source for broader interpretation.
our_use: Pin evaluator settings and distinguish penalized score from raw atomic precision.
scope:
  population_or_domain: evaluation/verification
  task_or_setting: Static targeted reading at the acquired immutable commit; not runtime verification
    or a whole-repository audit.
  model_or_tool: 'FActScore: official implementation'
  time_context: f28272deffcf33efc1f1117d5479c10bb75221a9
caveats:
- Static code observation; no scorer was run and no resulting accuracy is claimed.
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
  source_fingerprint: d6f61090ad3e2d0cdb84c46c48d27278c2be3c2ae5f3fec2268771a8413e4cdb
  extracted_at: '2026-09-06'
reviews:
- actor: model
  model: GPT-5.6 Sol
  run_id: REV-0010
  blind_to_prior_reasoning: false
  source_fingerprint: d6f61090ad3e2d0cdb84c46c48d27278c2be3c2ae5f3fec2268771a8413e4cdb
  criteria: source-bounded evidence adjudication against extracted DR-0002 primary-source corpus
  result: pass
  reviewed_at: '2026-09-06'
related_claims: []
tags:
- DR-0002
- reviewed-evidence
- evaluation/verification
```
