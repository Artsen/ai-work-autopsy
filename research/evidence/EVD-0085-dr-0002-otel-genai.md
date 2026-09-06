# EVD-0085: The acquired GenAI span convention recommends covering a logical operation including all automatic retries within one span

```yaml
id: EVD-0085
source_id: dr-0002-otel-genai
status: reviewed
intake_status: accepted
adjudication_status: reviewed
type: framework
title: The acquired GenAI span convention recommends covering a logical operation including all automatic
  retries within one span
locator:
  pages: []
  section: docs/gen-ai/gen-ai-spans.md
  figure_or_table: ''
  anchor_quote: logical operation with all
  anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup removal;
    case-insensitive matching
  repository_file: docs/gen-ai/gen-ai-spans.md
  line_range:
  - 24
  - 44
  commit: 94f432d7126f5884d30a2cdde6f4e89908ebb6fd
  source_url: https://github.com/open-telemetry/semantic-conventions-genai/blob/94f432d7126f5884d30a2cdde6f4e89908ebb6fd/docs/gen-ai/gen-ai-spans.md#L24-L44
  artifact_sha256: a5e437839341470fa0110574903ab1198b0240ea144ece045e3f28e57659a287
source_fingerprint: a5e437839341470fa0110574903ab1198b0240ea144ece045e3f28e57659a287
source_statement: The acquired GenAI span convention recommends covering a logical operation including
  all automatic retries within one span.
what_was_measured_or_examined: Static targeted reading at the acquired immutable commit; not runtime verification
  or a whole-repository audit.
authors_interpretation: Not separately imported as an established conclusion. The source-statement field
  identifies reported observations or proposed rules; see source for broader interpretation.
our_use: Do not infer one provider execution from one exported span; retain trial-level retry policy and
  attempt identity.
scope:
  population_or_domain: execution tracing
  task_or_setting: Static targeted reading at the acquired immutable commit; not runtime verification
    or a whole-repository audit.
  model_or_tool: OpenTelemetry GenAI Semantic Conventions
  time_context: 94f432d7126f5884d30a2cdde6f4e89908ebb6fd
caveats:
- Development-status convention; this does not require enabling retries in the project experiment harness.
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
  source_fingerprint: a5e437839341470fa0110574903ab1198b0240ea144ece045e3f28e57659a287
  extracted_at: '2026-09-06'
reviews:
- actor: model
  model: GPT-5.6 Sol
  run_id: REV-0010
  blind_to_prior_reasoning: false
  source_fingerprint: a5e437839341470fa0110574903ab1198b0240ea144ece045e3f28e57659a287
  criteria: source-bounded evidence adjudication against extracted DR-0002 primary-source corpus
  result: pass
  reviewed_at: '2026-09-06'
related_claims: []
tags:
- DR-0002
- reviewed-evidence
- execution tracing
```
