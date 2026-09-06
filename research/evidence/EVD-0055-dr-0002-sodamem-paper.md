# EVD-0055: SodaMem preserves source spans and multiple temporal axes

```yaml
id: EVD-0055
source_id: dr-0002-sodamem-paper
status: reviewed
intake_status: accepted
adjudication_status: reviewed
type: framework
title: SodaMem preserves source spans and multiple temporal axes
locator:
  pages:
  - 1
  section: ''
  figure_or_table: ''
  anchor_quote: mention time, occurrence time, and validity
  anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup removal;
    case-insensitive matching
  source_url: https://arxiv.org/pdf/2608.08055v1
  artifact_sha256: 2378d50311b16c7a86b07363d45f4a52576e495b59ab66befddaec1c0e9dd2f7
source_fingerprint: 2378d50311b16c7a86b07363d45f4a52576e495b59ab66befddaec1c0e9dd2f7
source_statement: SodaMem's FactEvents retain provenance spans, mention time, occurrence time and validity,
  with supersedes/contradicts/updates relations.
what_was_measured_or_examined: Evidence-grounded temporal memory design.
authors_interpretation: Not separately imported as an established conclusion. The source-statement field
  identifies reported observations or proposed rules; see source for broader interpretation.
our_use: Separate when information was recorded from when it applies and how it replaces prior state.
scope:
  population_or_domain: memory/state provenance
  task_or_setting: Evidence-grounded temporal memory design.
  model_or_tool: 'SodaMem: Evidence-Grounded Temporal Graph Memory for LLM Agents'
  time_context: 2608.08055v1
caveats:
- Automatically extracted relations are not thereby adjudicated source evidence.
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
- memory/state provenance
```
