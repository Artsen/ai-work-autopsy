# EVD-0054: MemIR leaves cross-claim reasoning dependent on the downstream model

```yaml
id: EVD-0054
source_id: dr-0002-memir
status: reviewed
intake_status: accepted
adjudication_status: reviewed
type: limitation
title: MemIR leaves cross-claim reasoning dependent on the downstream model
locator:
  pages:
  - 9
  section: ''
  figure_or_table: ''
  anchor_quote: complex cross-claim reasoning heavily dependent on the downstream generation model
  anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup removal;
    case-insensitive matching
  source_url: https://arxiv.org/pdf/2605.25869v1
  artifact_sha256: e0979d9544258f264e1ba897bef0e82b43859eb3ecf9e83fe2b54b053811f986
source_fingerprint: e0979d9544258f264e1ba897bef0e82b43859eb3ecf9e83fe2b54b053811f986
source_statement: MemIR's limitations section says complex cross-claim reasoning remains heavily dependent
  on the downstream generation model.
what_was_measured_or_examined: Authors' stated limitation of the proposed representation.
authors_interpretation: Not separately imported as an established conclusion. The source-statement field
  identifies reported observations or proposed rules; see source for broader interpretation.
our_use: Do not infer semantic reasoning guarantees from typed memory alone.
scope:
  population_or_domain: memory/state provenance
  task_or_setting: Authors' stated limitation of the proposed representation.
  model_or_tool: Mitigating Provenance-Role Collapse in Long-Term Agents via Typed Memory Representation
  time_context: 2605.25869v1
caveats:
- No cost magnitude or failure rate is inferred from this qualitative limitation.
does_not_show:
- Adoption suitability, independent replication, or semantic truth merely from structural validity or
  artifact identity.
source_stated_limitations:
- statement: MemIR's limitations section says complex cross-claim reasoning remains heavily dependent
    on the downstream generation model.
  locator:
    pages:
    - 9
    section: ''
    figure_or_table: ''
    anchor_quote: complex cross-claim reasoning heavily dependent on the downstream generation model
    anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup
      removal; case-insensitive matching
    source_url: https://arxiv.org/pdf/2605.25869v1
    artifact_sha256: e0979d9544258f264e1ba897bef0e82b43859eb3ecf9e83fe2b54b053811f986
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
  source_fingerprint: e0979d9544258f264e1ba897bef0e82b43859eb3ecf9e83fe2b54b053811f986
  extracted_at: '2026-09-06'
reviews:
- actor: model
  model: GPT-5.6 Sol
  run_id: REV-0010
  blind_to_prior_reasoning: false
  source_fingerprint: e0979d9544258f264e1ba897bef0e82b43859eb3ecf9e83fe2b54b053811f986
  criteria: source-bounded evidence adjudication against extracted DR-0002 primary-source corpus
  result: pass
  reviewed_at: '2026-09-06'
related_claims: []
tags:
- DR-0002
- reviewed-evidence
- memory/state provenance
```
