# EVD-0042: PaperTrail's reported trust reduction did not translate into changed reliance

```yaml
id: EVD-0042
source_id: dr-0002-papertrail
status: reviewed
intake_status: accepted
adjudication_status: reviewed
type: experimental-result
title: PaperTrail's reported trust reduction did not translate into changed reliance
locator:
  pages:
  - 1
  section: ''
  figure_or_table: ''
  anchor_quote: this increased caution did not translate to behavioral changes
  anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup removal;
    case-insensitive matching
  source_url: https://arxiv.org/pdf/2602.21045v1
  artifact_sha256: 6e62d875f7c1c0f554eaecc773171fe8f1bbef54019eccc32076c77e762d2882
source_fingerprint: 6e62d875f7c1c0f554eaecc773171fe8f1bbef54019eccc32076c77e762d2882
source_statement: In a within-subjects study with 26 researchers doing two scholarly editing tasks, the
  authors report lower trust with PaperTrail than a baseline but no corresponding behavioral change in
  continued reliance on generated edits.
what_was_measured_or_examined: Within-subjects user study; trust and reliance are distinct reported outcomes.
authors_interpretation: Not separately imported as an established conclusion. The source-statement field
  identifies reported observations or proposed rules; see source for broader interpretation.
our_use: Treat better provenance display and improved verification behavior as different outcomes requiring
  measurement.
scope:
  population_or_domain: evaluation/verification
  task_or_setting: Within-subjects user study; trust and reliance are distinct reported outcomes.
  model_or_tool: 'PaperTrail: A Claim-Evidence Interface for Grounding Provenance in LLM-based Scholarly
    Q&A'
  time_context: 2602.21045v1
caveats:
- Bounded researcher/task sample; no claim that all provenance interfaces fail or that all forms of trust
  decreased equally.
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
  source_fingerprint: 6e62d875f7c1c0f554eaecc773171fe8f1bbef54019eccc32076c77e762d2882
  extracted_at: '2026-09-06'
reviews:
- actor: model
  model: GPT-5.6 Sol
  run_id: REV-0010
  blind_to_prior_reasoning: false
  source_fingerprint: 6e62d875f7c1c0f554eaecc773171fe8f1bbef54019eccc32076c77e762d2882
  criteria: source-bounded evidence adjudication against extracted DR-0002 primary-source corpus
  result: pass
  reviewed_at: '2026-09-06'
related_claims: []
tags:
- DR-0002
- reviewed-evidence
- evaluation/verification
```
