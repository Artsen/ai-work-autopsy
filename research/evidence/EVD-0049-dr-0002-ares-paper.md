# EVD-0049: ARES evaluates three distinct RAG components with adapted judges

```yaml
id: EVD-0049
source_id: dr-0002-ares-paper
status: reviewed
intake_status: accepted
adjudication_status: reviewed
type: framework
title: ARES evaluates three distinct RAG components with adapted judges
locator:
  pages:
  - 1
  section: ''
  figure_or_table: ''
  anchor_quote: context relevance, answer faithfulness, and answer relevance
  anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup removal;
    case-insensitive matching
  source_url: https://aclanthology.org/2024.naacl-long.20.pdf
  artifact_sha256: 5a585d88f7b63c06439a4ecb8fd3165615d637e2061f242bff3f6ec3a209bd34
source_fingerprint: 5a585d88f7b63c06439a4ecb8fd3165615d637e2061f242bff3f6ec3a209bd34
source_statement: ARES evaluates context relevance, answer faithfulness and answer relevance using lightweight
  judges finetuned on synthetic training data.
what_was_measured_or_examined: Automated RAG evaluation method.
authors_interpretation: Not separately imported as an established conclusion. The source-statement field
  identifies reported observations or proposed rules; see source for broader interpretation.
our_use: Avoid collapsing retrieval relevance and answer support into one generic quality field.
scope:
  population_or_domain: evaluation/verification
  task_or_setting: Automated RAG evaluation method.
  model_or_tool: 'ARES: An Automated Evaluation Framework for Retrieval-Augmented Generation Systems'
  time_context: 2024.naacl-long.20
caveats:
- The paper's evaluated datasets are English; judge adaptation and compute are additional requirements.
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
  source_fingerprint: 5a585d88f7b63c06439a4ecb8fd3165615d637e2061f242bff3f6ec3a209bd34
  extracted_at: '2026-09-06'
reviews:
- actor: model
  model: GPT-5.6 Sol
  run_id: REV-0010
  blind_to_prior_reasoning: false
  source_fingerprint: 5a585d88f7b63c06439a4ecb8fd3165615d637e2061f242bff3f6ec3a209bd34
  criteria: source-bounded evidence adjudication against extracted DR-0002 primary-source corpus
  result: pass
  reviewed_at: '2026-09-06'
related_claims: []
tags:
- DR-0002
- reviewed-evidence
- evaluation/verification
```
