# EVD-0051: RAGChecker diagnoses retrieval and generation separately

```yaml
id: EVD-0051
source_id: dr-0002-ragchecker-paper
status: reviewed
intake_status: accepted
adjudication_status: reviewed
type: framework
title: RAGChecker diagnoses retrieval and generation separately
locator:
  pages:
  - 1
  section: ''
  figure_or_table: ''
  anchor_quote: diagnostic metrics for both the retrieval and generation modules
  anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup removal;
    case-insensitive matching
  source_url: https://arxiv.org/pdf/2408.08067v2
  artifact_sha256: 1034bf8f0b909895540e093f2d42d6d81f1dfae51711fcf1b0379dc834c084c2
source_fingerprint: 1034bf8f0b909895540e093f2d42d6d81f1dfae51711fcf1b0379dc834c084c2
source_statement: RAGChecker proposes a suite of fine-grained metrics intended to diagnose both retrieval
  and generation modules rather than only whole-response quality.
what_was_measured_or_examined: RAG evaluation framework and meta-evaluation; this candidate records the
  design, not a reproduced ranking.
authors_interpretation: Not separately imported as an established conclusion. The source-statement field
  identifies reported observations or proposed rules; see source for broader interpretation.
our_use: Keep component failure attribution distinct from a single aggregate reviewer score.
scope:
  population_or_domain: evaluation/verification
  task_or_setting: RAG evaluation framework and meta-evaluation; this candidate records the design, not
    a reproduced ranking.
  model_or_tool: 'RAGChecker: A Fine-grained Framework for Diagnosing Retrieval-Augmented Generation'
  time_context: 2408.08067v2
caveats:
- Benchmark correlations do not establish accuracy on this project's research claims.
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
  source_fingerprint: 1034bf8f0b909895540e093f2d42d6d81f1dfae51711fcf1b0379dc834c084c2
  extracted_at: '2026-09-06'
reviews:
- actor: model
  model: GPT-5.6 Sol
  run_id: REV-0010
  blind_to_prior_reasoning: false
  source_fingerprint: 1034bf8f0b909895540e093f2d42d6d81f1dfae51711fcf1b0379dc834c084c2
  criteria: source-bounded evidence adjudication against extracted DR-0002 primary-source corpus
  result: pass
  reviewed_at: '2026-09-06'
related_claims: []
tags:
- DR-0002
- reviewed-evidence
- evaluation/verification
```
