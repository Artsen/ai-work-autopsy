# EVD-0053: MemIR types raw evidence, retrieval cues and truth-bearing claims separately

```yaml
id: EVD-0053
source_id: dr-0002-memir
status: reviewed
intake_status: accepted
adjudication_status: reviewed
type: framework
title: MemIR types raw evidence, retrieval cues and truth-bearing claims separately
locator:
  pages:
  - 1
  section: ''
  figure_or_table: ''
  anchor_quote: separate raw evidence, retrieval cues, and truth-bearing claims
  anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup removal;
    case-insensitive matching
  source_url: https://arxiv.org/pdf/2605.25869v1
  artifact_sha256: e0979d9544258f264e1ba897bef0e82b43859eb3ecf9e83fe2b54b053811f986
source_fingerprint: e0979d9544258f264e1ba897bef0e82b43859eb3ecf9e83fe2b54b053811f986
source_statement: MemIR represents memory using distinct grounded-atom roles for raw evidence, retrieval
  cues and claims, with factual authorization restricted to supported claim atoms.
what_was_measured_or_examined: Typed memory representation proposed for long-term agents.
authors_interpretation: Not separately imported as an established conclusion. The source-statement field
  identifies reported observations or proposed rules; see source for broader interpretation.
our_use: Consider explicit source and epistemic roles for retained state instead of treating all retrieved
  text as equally authoritative.
scope:
  population_or_domain: memory/state provenance
  task_or_setting: Typed memory representation proposed for long-term agents.
  model_or_tool: Mitigating Provenance-Role Collapse in Long-Term Agents via Typed Memory Representation
  time_context: 2605.25869v1
caveats:
- A representation rule does not guarantee the correctness of atom extraction or support assignment.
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
