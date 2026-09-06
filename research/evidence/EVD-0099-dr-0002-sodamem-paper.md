# EVD-0099: SodaMem evaluates its store-of-record answers with the same Flash model used as reader

```yaml
id: EVD-0099
source_id: dr-0002-sodamem-paper
status: reviewed
intake_status: accepted
adjudication_status: reviewed
type: experimental-result
title: SodaMem evaluates its store-of-record answers with the same Flash model used as reader
locator:
  pages:
  - 5
  section: Experiments / Setup and Cost Protocol / SodaMem run
  figure_or_table: ''
  anchor_quote: Planner, reader, and judge are deepseek-v4-flash
  anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup removal;
    case-insensitive matching
  source_url: https://arxiv.org/pdf/2608.08055v1
  artifact_sha256: 2378d50311b16c7a86b07363d45f4a52576e495b59ab66befddaec1c0e9dd2f7
  additional_locators:
  - pages:
    - 5
    section: Experiments / Setup and Cost Protocol / SodaMem run
    figure_or_table: ''
    anchor_quote: absolute accuracy may shift under an independent GPT-4o judge
    anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup
      removal; case-insensitive matching
    source_url: https://arxiv.org/pdf/2608.08055v1
    artifact_sha256: 2378d50311b16c7a86b07363d45f4a52576e495b59ab66befddaec1c0e9dd2f7
source_fingerprint: 2378d50311b16c7a86b07363d45f4a52576e495b59ab66befddaec1c0e9dd2f7
source_statement: The SodaMem store-of-record setup uses deepseek-v4-flash for planner, reader, and judge;
  the paper explicitly describes the evaluation as self-grading and notes that absolute accuracy may shift
  under an independent GPT-4o judge.
what_was_measured_or_examined: Reported store-of-record planner, reader and judge identities and the paper's
  self-grading disclosure; no independent re-grading performed by this operator.
authors_interpretation: Not separately imported as an established conclusion. The source-statement field
  identifies reported observations or proposed rules; see source for broader interpretation.
our_use: Preserve evaluator identity and dependence when interpreting model-graded benchmark results;
  same-model answer generation and judging is not an independent evaluation channel.
scope:
  population_or_domain: evaluation/verification
  task_or_setting: Reported store-of-record planner, reader and judge identities and the paper's self-grading
    disclosure; no independent re-grading performed by this operator.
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
reviews:
- actor: model
  model: GPT-5.6 Sol
  run_id: REV-0010
  blind_to_prior_reasoning: false
  source_fingerprint: 2378d50311b16c7a86b07363d45f4a52576e495b59ab66befddaec1c0e9dd2f7
  criteria: source-bounded evidence adjudication against extracted DR-0002 primary-source corpus
  result: pass
  reviewed_at: '2026-09-06'
related_claims: []
tags:
- DR-0002
- reviewed-evidence
- evaluation/verification
derivation:
  split_from: EVD-0056
  authority: REV-0010
  applied_at: '2026-09-06'
  note: Proposition originated in the DR-0002 intake/source-review process. Original extraction provenance
    retained; REV-0010 supplies adjudication and split wording, not original extraction.
```
