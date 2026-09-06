# EVD-0093: RAGChecker exposes separate claim-extractor and checker configuration and selects an NLI, AlignScore or LLM checker in its constructor

```yaml
id: EVD-0093
source_id: dr-0002-ragchecker-repo
status: reviewed
intake_status: accepted
adjudication_status: reviewed
type: framework
title: RAGChecker exposes separate claim-extractor and checker configuration and selects an NLI, AlignScore
  or LLM checker in its constructor
locator:
  pages: []
  section: ragchecker/evaluator.py
  figure_or_table: ''
  anchor_quote: 'if checker_name == "nli":'
  anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup removal;
    case-insensitive matching
  repository_file: ragchecker/evaluator.py
  line_range:
  - 56
  - 100
  commit: 6091f08c00e676e87a970f2aeb4a23a484746348
  source_url: https://github.com/amazon-science/RAGChecker/blob/6091f08c00e676e87a970f2aeb4a23a484746348/ragchecker/evaluator.py#L56-L100
  artifact_sha256: ffe74c4e8551bdeb52a505d85f2edc6571c84ec56c6ed5e2fd7108ae0c52a016
source_fingerprint: ffe74c4e8551bdeb52a505d85f2edc6571c84ec56c6ed5e2fd7108ae0c52a016
source_statement: RAGChecker exposes separate claim-extractor and checker configuration and selects an
  NLI, AlignScore or LLM checker in its constructor.
what_was_measured_or_examined: Static targeted reading at the acquired immutable commit; not runtime verification
  or a whole-repository audit.
authors_interpretation: Not separately imported as an established conclusion. The source-statement field
  identifies reported observations or proposed rules; see source for broader interpretation.
our_use: Record the extraction and checking implementations separately in a later evaluation comparison.
scope:
  population_or_domain: evaluation/verification
  task_or_setting: Static targeted reading at the acquired immutable commit; not runtime verification
    or a whole-repository audit.
  model_or_tool: 'RAGChecker: official implementation'
  time_context: 6091f08c00e676e87a970f2aeb4a23a484746348
caveats:
- Static configuration branching does not establish equivalent validity across checker backends.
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
  source_fingerprint: ffe74c4e8551bdeb52a505d85f2edc6571c84ec56c6ed5e2fd7108ae0c52a016
  extracted_at: '2026-09-06'
reviews:
- actor: model
  model: GPT-5.6 Sol
  run_id: REV-0010
  blind_to_prior_reasoning: false
  source_fingerprint: ffe74c4e8551bdeb52a505d85f2edc6571c84ec56c6ed5e2fd7108ae0c52a016
  criteria: source-bounded evidence adjudication against extracted DR-0002 primary-source corpus
  result: pass
  reviewed_at: '2026-09-06'
related_claims: []
tags:
- DR-0002
- reviewed-evidence
- evaluation/verification
```
