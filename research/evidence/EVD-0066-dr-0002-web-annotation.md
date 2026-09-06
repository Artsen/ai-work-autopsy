# EVD-0066: Web Annotation TextQuoteSelector identifies selected text using a required normalized exact quote and optional surrounding context

```yaml
id: EVD-0066
source_id: dr-0002-web-annotation
status: reviewed
intake_status: accepted
adjudication_status: reviewed
type: framework
title: Web Annotation TextQuoteSelector identifies selected text using a required normalized exact quote
  and optional surrounding context
locator:
  pages: []
  section: 4.2.4 Text Quote Selector
  figure_or_table: ''
  anchor_quote: A copy of the text which is being selected, after normalization
  anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup removal;
    case-insensitive matching
  source_url: https://www.w3.org/TR/2017/REC-annotation-model-20170223/
  observed_heading: Model
  artifact_sha256: a7513e022f56c0a6f4e99ac11aec03f3451d1ff1ce14054780b3ccfb38fa7980
source_fingerprint: a7513e022f56c0a6f4e99ac11aec03f3451d1ff1ce14054780b3ccfb38fa7980
source_statement: Web Annotation TextQuoteSelector identifies selected text using a required normalized
  exact quote and optional surrounding context.
what_was_measured_or_examined: Targeted reading of the acquired specification/documentation passage; no
  implementation conformance or empirical test.
authors_interpretation: Not separately imported as an established conclusion. The source-statement field
  identifies reported observations or proposed rules; see source for broader interpretation.
our_use: Borrow quote-plus-context locators bound to an artifact fingerprint.
scope:
  population_or_domain: evidence semantics
  task_or_setting: Targeted reading of the acquired specification/documentation passage; no implementation
    conformance or empirical test.
  model_or_tool: Web Annotation Data Model
  time_context: W3C Recommendation 2017-02-23
caveats:
- Matching text identifies a passage but does not show it supports the candidate proposition.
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
  source_fingerprint: a7513e022f56c0a6f4e99ac11aec03f3451d1ff1ce14054780b3ccfb38fa7980
  extracted_at: '2026-09-06'
reviews:
- actor: model
  model: GPT-5.6 Sol
  run_id: REV-0010
  blind_to_prior_reasoning: false
  source_fingerprint: a7513e022f56c0a6f4e99ac11aec03f3451d1ff1ce14054780b3ccfb38fa7980
  criteria: source-bounded evidence adjudication against extracted DR-0002 primary-source corpus
  result: pass
  reviewed_at: '2026-09-06'
related_claims: []
tags:
- DR-0002
- reviewed-evidence
- evidence semantics
```
