# EVD-0052: RAGChecker does not distinguish neutral from contradiction checking results

```yaml
id: EVD-0052
source_id: dr-0002-ragchecker-paper
status: reviewed
intake_status: accepted
adjudication_status: reviewed
type: limitation
title: RAGChecker does not distinguish neutral from contradiction checking results
locator:
  pages:
  - 22
  section: ''
  figure_or_table: ''
  anchor_quote: do not differentiate between Neutral and Contradiction checking results
  anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup removal;
    case-insensitive matching
  source_url: https://arxiv.org/pdf/2408.08067v2
  artifact_sha256: 1034bf8f0b909895540e093f2d42d6d81f1dfae51711fcf1b0379dc834c084c2
source_fingerprint: 1034bf8f0b909895540e093f2d42d6d81f1dfae51711fcf1b0379dc834c084c2
source_statement: The limitations section states that its metrics do not distinguish RefChecker's Neutral
  and Contradiction outcomes when evaluating generated responses.
what_was_measured_or_examined: Explicit limitation in Appendix H.
authors_interpretation: Not separately imported as an established conclusion. The source-statement field
  identifies reported observations or proposed rules; see source for broader interpretation.
our_use: Retain contradiction versus unsupported distinctions if adapting these metrics to evidence records.
scope:
  population_or_domain: evidence semantics
  task_or_setting: Explicit limitation in Appendix H.
  model_or_tool: 'RAGChecker: A Fine-grained Framework for Diagnosing Retrieval-Augmented Generation'
  time_context: 2408.08067v2
caveats:
- This is a limitation of the described metric design, not proof that all RAG evaluation frameworks conflate
  those states.
does_not_show:
- Adoption suitability, independent replication, or semantic truth merely from structural validity or
  artifact identity.
source_stated_limitations:
- statement: The limitations section states that its metrics do not distinguish RefChecker's Neutral and
    Contradiction outcomes when evaluating generated responses.
  locator:
    pages:
    - 22
    section: ''
    figure_or_table: ''
    anchor_quote: do not differentiate between Neutral and Contradiction checking results
    anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup
      removal; case-insensitive matching
    source_url: https://arxiv.org/pdf/2408.08067v2
    artifact_sha256: 1034bf8f0b909895540e093f2d42d6d81f1dfae51711fcf1b0379dc834c084c2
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
- evidence semantics
```
