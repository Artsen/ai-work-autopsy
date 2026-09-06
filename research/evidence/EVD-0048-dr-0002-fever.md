# EVD-0048: FEVER's baseline accuracy differs when correct evidence is required

```yaml
id: EVD-0048
source_id: dr-0002-fever
status: extracted
intake_status: candidate
adjudication_status: unadjudicated
type: experimental-result
title: FEVER's baseline accuracy differs when correct evidence is required
locator:
  pages:
  - 1
  section: ''
  figure_or_table: ''
  anchor_quote: correct evidence is 31.87%
  anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup removal;
    case-insensitive matching
  source_url: https://aclanthology.org/N18-1074.pdf
  artifact_sha256: 5d328bad901f488c4cff1dd073b55e30653b29c9c21c48700b926421cb84c9f7
source_fingerprint: 5d328bad901f488c4cff1dd073b55e30653b29c9c21c48700b926421cb84c9f7
source_statement: The paper reports best baseline accuracy of 31.87% when claim labeling must include
  correct evidence, compared with 50.91% when evidence is ignored.
what_was_measured_or_examined: Reported baseline pipeline evaluation, not current-system performance.
authors_interpretation: Not separately imported as an established conclusion. The source-statement field
  identifies reported observations or proposed rules; see source for broader interpretation.
our_use: Keep answer/label correctness and evidential justification as separate evaluation requirements.
scope:
  population_or_domain: evaluation/verification
  task_or_setting: Reported baseline pipeline evaluation, not current-system performance.
  model_or_tool: 'FEVER: a Large-scale Dataset for Fact Extraction and VERification'
  time_context: N18-1074
caveats:
- 2018 task, dataset and baseline; percentages must not be generalized to current reviewers.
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
  source_fingerprint: 5d328bad901f488c4cff1dd073b55e30653b29c9c21c48700b926421cb84c9f7
  extracted_at: '2026-09-06'
reviews: []
related_claims: []
tags:
- DR-0002
- candidate-intake
- evaluation/verification
```
