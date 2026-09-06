# EVD-0045: FActScore measures supported atomic-fact precision

```yaml
id: EVD-0045
source_id: dr-0002-factscore-paper
status: reviewed
intake_status: accepted
adjudication_status: reviewed
type: framework
title: FActScore measures supported atomic-fact precision
locator:
  pages:
  - 1
  section: ''
  figure_or_table: ''
  anchor_quote: percentage of atomic facts supported by a reliable knowledge source
  anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup removal;
    case-insensitive matching
  source_url: https://arxiv.org/pdf/2305.14251v2
  artifact_sha256: 88f7542131228f320829a67678f5dec2b069a72acf3852b3e563f0c1d03fc8ff
source_fingerprint: 88f7542131228f320829a67678f5dec2b069a72acf3852b3e563f0c1d03fc8ff
source_statement: FActScore decomposes generated text into atomic facts and computes the fraction supported
  by a designated knowledge source.
what_was_measured_or_examined: Proposed evaluation metric with human and automated implementations.
authors_interpretation: Not separately imported as an established conclusion. The source-statement field
  identifies reported observations or proposed rules; see source for broader interpretation.
our_use: Borrow proposition-level support checking while keeping coverage and evidence quality separate
  from precision.
scope:
  population_or_domain: evaluation/verification
  task_or_setting: Proposed evaluation metric with human and automated implementations.
  model_or_tool: 'FActScore: Fine-grained Atomic Evaluation of Factual Precision in Long Form Text Generation'
  time_context: 2305.14251v2
caveats:
- The main experiments concern biographies and Wikipedia; precision is not recall or universal truth.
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
  source_fingerprint: 88f7542131228f320829a67678f5dec2b069a72acf3852b3e563f0c1d03fc8ff
  extracted_at: '2026-09-06'
reviews:
- actor: model
  model: GPT-5.6 Sol
  run_id: REV-0010
  blind_to_prior_reasoning: false
  source_fingerprint: 88f7542131228f320829a67678f5dec2b069a72acf3852b3e563f0c1d03fc8ff
  criteria: source-bounded evidence adjudication against extracted DR-0002 primary-source corpus
  result: pass
  reviewed_at: '2026-09-06'
related_claims: []
tags:
- DR-0002
- reviewed-evidence
- evaluation/verification
```
