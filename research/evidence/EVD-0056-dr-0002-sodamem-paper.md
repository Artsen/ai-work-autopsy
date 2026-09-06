# EVD-0056: SodaMem headline accuracy uses best-of-three self-grading

```yaml
id: EVD-0056
source_id: dr-0002-sodamem-paper
status: extracted
intake_status: candidate
adjudication_status: unadjudicated
type: experimental-result
title: SodaMem headline accuracy uses best-of-three self-grading
locator:
  pages:
  - 1
  section: ''
  figure_or_table: ''
  anchor_quote: best of N=3
  anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup removal;
    case-insensitive matching
  source_url: https://arxiv.org/pdf/2608.08055v1
  artifact_sha256: 2378d50311b16c7a86b07363d45f4a52576e495b59ab66befddaec1c0e9dd2f7
source_fingerprint: 2378d50311b16c7a86b07363d45f4a52576e495b59ab66befddaec1c0e9dd2f7
source_statement: The abstract reports 92.8% (464/500) on LongMemEval-S as best of three runs using the
  same Flash model for answering and grading.
what_was_measured_or_examined: Reported best-of-three store-of-record evaluation with self-grading, not
  an independent replicated estimate.
authors_interpretation: Not separately imported as an established conclusion. The source-statement field
  identifies reported observations or proposed rules; see source for broader interpretation.
our_use: Record selection and evaluator provenance before comparing memory-system accuracy.
scope:
  population_or_domain: evaluation/verification
  task_or_setting: Reported best-of-three store-of-record evaluation with self-grading, not an independent
    replicated estimate.
  model_or_tool: 'SodaMem: Evidence-Grounded Temporal Graph Memory for LLM Agents'
  time_context: 2608.08055v1
caveats:
- Costs exclude ingestion/judging; comparison systems were compiled estimates rather than a unified rerun.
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
  source_fingerprint: 2378d50311b16c7a86b07363d45f4a52576e495b59ab66befddaec1c0e9dd2f7
  extracted_at: '2026-09-06'
reviews: []
related_claims: []
tags:
- DR-0002
- candidate-intake
- evaluation/verification
```
