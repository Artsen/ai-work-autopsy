# EVD-0091: Ragas SingleTurnSample represents retrieved contexts separately from reference contexts and generated response separately from reference answer

```yaml
id: EVD-0091
source_id: dr-0002-ragas
status: reviewed
intake_status: accepted
adjudication_status: reviewed
type: framework
title: Ragas SingleTurnSample represents retrieved contexts separately from reference contexts and generated
  response separately from reference answer
locator:
  pages: []
  section: src/ragas/dataset_schema.py
  figure_or_table: ''
  anchor_quote: class SingleTurnSample
  anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup removal;
    case-insensitive matching
  repository_file: src/ragas/dataset_schema.py
  line_range:
  - 9
  - 99
  commit: 298b68274234c060deacab3cf5fb52aa3a20e885
  source_url: https://github.com/vibrantlabsai/ragas/blob/298b68274234c060deacab3cf5fb52aa3a20e885/src/ragas/dataset_schema.py#L9-L99
  artifact_sha256: 823fdb1670b189ddf980ed0b5e524a346ba00cf4d128f655cb81dedb16b12847
source_fingerprint: 823fdb1670b189ddf980ed0b5e524a346ba00cf4d128f655cb81dedb16b12847
source_statement: Ragas SingleTurnSample represents retrieved contexts separately from reference contexts
  and generated response separately from reference answer.
what_was_measured_or_examined: Static targeted reading at the acquired immutable commit; not runtime verification
  or a whole-repository audit.
authors_interpretation: Not separately imported as an established conclusion. The source-statement field
  identifies reported observations or proposed rules; see source for broader interpretation.
our_use: Borrow explicit evaluation-input roles without equating retrieved context with ground truth.
scope:
  population_or_domain: evaluation/verification
  task_or_setting: Static targeted reading at the acquired immutable commit; not runtime verification
    or a whole-repository audit.
  model_or_tool: Ragas evaluation toolkit
  time_context: 298b68274234c060deacab3cf5fb52aa3a20e885
caveats:
- Schema fields are optional; their existence does not establish valid annotations or judge calibration.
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
  source_fingerprint: 823fdb1670b189ddf980ed0b5e524a346ba00cf4d128f655cb81dedb16b12847
  extracted_at: '2026-09-06'
reviews:
- actor: model
  model: GPT-5.6 Sol
  run_id: REV-0010
  blind_to_prior_reasoning: false
  source_fingerprint: 823fdb1670b189ddf980ed0b5e524a346ba00cf4d128f655cb81dedb16b12847
  criteria: source-bounded evidence adjudication against extracted DR-0002 primary-source corpus
  result: pass
  reviewed_at: '2026-09-06'
related_claims: []
tags:
- DR-0002
- reviewed-evidence
- evaluation/verification
```
