# EVD-0038: PROV-AGENT extends W3C PROV for agentic workflow interactions

```yaml
id: EVD-0038
source_id: dr-0002-prov-agent
status: reviewed
intake_status: accepted
adjudication_status: reviewed
type: framework
title: PROV-AGENT extends W3C PROV for agentic workflow interactions
locator:
  pages:
  - 1
  section: ''
  figure_or_table: ''
  anchor_quote: extends W3C PROV and leverages the Model Context Protocol
  anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup removal;
    case-insensitive matching
  source_url: https://arxiv.org/pdf/2508.02866v3
  artifact_sha256: b419104ece1b4abc2ad3060dc5554cd7ce4a24fa58506899ba3f0d7ba3404a44
source_fingerprint: b419104ece1b4abc2ad3060dc5554cd7ce4a24fa58506899ba3f0d7ba3404a44
source_statement: PROV-AGENT extends W3C PROV to integrate agent interactions with end-to-end workflow
  provenance using MCP concepts and data observability.
what_was_measured_or_examined: Proposed provenance model and runtime system for scientific agentic workflows.
authors_interpretation: Not separately imported as an established conclusion. The source-statement field
  identifies reported observations or proposed rules; see source for broader interpretation.
our_use: Evaluate an export mapping for model invocations and downstream artifacts without treating lineage
  as evidence support.
scope:
  population_or_domain: provenance/lineage
  task_or_setting: Proposed provenance model and runtime system for scientific agentic workflows.
  model_or_tool: 'PROV-AGENT: Unified Provenance for Tracking AI Agent Interactions in Agentic Workflows'
  time_context: 2508.02866v3
caveats:
- The described evaluation is cross-facility workflow-oriented; it does not establish factual correctness
  of generated research claims.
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
  source_fingerprint: b419104ece1b4abc2ad3060dc5554cd7ce4a24fa58506899ba3f0d7ba3404a44
  extracted_at: '2026-09-06'
reviews:
- actor: model
  model: GPT-5.6 Sol
  run_id: REV-0010
  blind_to_prior_reasoning: false
  source_fingerprint: b419104ece1b4abc2ad3060dc5554cd7ce4a24fa58506899ba3f0d7ba3404a44
  criteria: source-bounded evidence adjudication against extracted DR-0002 primary-source corpus
  result: pass
  reviewed_at: '2026-09-06'
related_claims: []
tags:
- DR-0002
- reviewed-evidence
- provenance/lineage
```
