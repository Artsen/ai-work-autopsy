# EVD-0039: Agent-Sentry combines provenance classification, argument allowlists and residual judging

```yaml
id: EVD-0039
source_id: dr-0002-agent-sentry
status: reviewed
intake_status: accepted
adjudication_status: reviewed
type: framework
title: Agent-Sentry combines provenance classification, argument allowlists and residual judging
locator:
  pages:
  - 1
  section: ''
  figure_or_table: ''
  anchor_quote: a deterministic allowlist check over sensitive argument values
  anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup removal;
    case-insensitive matching
  source_url: https://arxiv.org/pdf/2603.22868v2
  artifact_sha256: 4c613eecfb4b01b435b676cade77e8c5f311431dee3bcf2d81804e22d893d514
source_fingerprint: 4c613eecfb4b01b435b676cade77e8c5f311431dee3bcf2d81804e22d893d514
source_statement: 'Agent-Sentry describes a three-layer runtime defense: provenance/structure classification,
  sensitive-argument allowlist checks, and an LLM judge for residual ambiguous actions.'
what_was_measured_or_examined: Runtime enforcement system learned from legitimate executions and tested
  on agent attack benchmarks.
authors_interpretation: Not separately imported as an established conclusion. The source-statement field
  identifies reported observations or proposed rules; see source for broader interpretation.
our_use: Keep authorization/policy enforcement separate from structural lineage capture and semantic research
  evidence.
scope:
  population_or_domain: integrity/attestation
  task_or_setting: Runtime enforcement system learned from legitimate executions and tested on agent attack
    benchmarks.
  model_or_tool: 'Agent-Sentry: Bounding LLM Agents via Execution Provenance'
  time_context: 2603.22868v2
caveats:
- Prior legitimate execution coverage and runtime task setting constrain transfer; this is not a claim-support
  checker.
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
  source_fingerprint: 4c613eecfb4b01b435b676cade77e8c5f311431dee3bcf2d81804e22d893d514
  extracted_at: '2026-09-06'
reviews:
- actor: model
  model: GPT-5.6 Sol
  run_id: REV-0010
  blind_to_prior_reasoning: false
  source_fingerprint: 4c613eecfb4b01b435b676cade77e8c5f311431dee3bcf2d81804e22d893d514
  criteria: source-bounded evidence adjudication against extracted DR-0002 primary-source corpus
  result: pass
  reviewed_at: '2026-09-06'
related_claims: []
tags:
- DR-0002
- reviewed-evidence
- integrity/attestation
```
