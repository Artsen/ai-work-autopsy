# EVD-0058: VeriGraph distinguishes structural reachability from semantic support

```yaml
id: EVD-0058
source_id: dr-0002-verigraph
status: reviewed
intake_status: accepted
adjudication_status: reviewed
type: framework
title: VeriGraph distinguishes structural reachability from semantic support
locator:
  pages:
  - 1
  section: ''
  figure_or_table: ''
  anchor_quote: semantic support is measured by claim-level evidence evaluation
  anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup removal;
    case-insensitive matching
  source_url: https://arxiv.org/pdf/2606.16603v1
  artifact_sha256: 4633a830729d91b58afd3f9b5f713d064099aa34cb6ed3247fd9080612d08ece
source_fingerprint: 4633a830729d91b58afd3f9b5f713d064099aa34cb6ed3247fd9080612d08ece
source_statement: VeriGraph defines structural traceability through graph reachability from raw sources
  to terminal claims, while assessing semantic support separately through claim-level evidence evaluation.
what_was_measured_or_examined: Framework's explicit separation of graph connectivity and semantic assessment.
authors_interpretation: Not separately imported as an established conclusion. The source-statement field
  identifies reported observations or proposed rules; see source for broader interpretation.
our_use: Preserve the boundary between deterministic graph validation and proposition-level support judgments.
scope:
  population_or_domain: evidence semantics
  task_or_setting: Framework's explicit separation of graph connectivity and semantic assessment.
  model_or_tool: 'VeriGraph: Towards Verifiable Data-Analytic Agents'
  time_context: 2606.16603v1
caveats:
- A reachable claim is not necessarily supported; the semantic evaluator remains an additional measurement
  procedure.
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
  source_fingerprint: 4633a830729d91b58afd3f9b5f713d064099aa34cb6ed3247fd9080612d08ece
  extracted_at: '2026-09-06'
reviews:
- actor: model
  model: GPT-5.6 Sol
  run_id: REV-0010
  blind_to_prior_reasoning: false
  source_fingerprint: 4633a830729d91b58afd3f9b5f713d064099aa34cb6ed3247fd9080612d08ece
  criteria: source-bounded evidence adjudication against extracted DR-0002 primary-source corpus
  result: pass
  reviewed_at: '2026-09-06'
related_claims: []
tags:
- DR-0002
- reviewed-evidence
- evidence semantics
```
