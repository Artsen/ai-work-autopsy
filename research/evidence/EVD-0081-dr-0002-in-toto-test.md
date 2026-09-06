# EVD-0081: in-toto Test Result v0.1 models one test-suite invocation and can include results for multiple individual tests

```yaml
id: EVD-0081
source_id: dr-0002-in-toto-test
status: reviewed
intake_status: accepted
adjudication_status: reviewed
type: framework
title: in-toto Test Result v0.1 models one test-suite invocation and can include results for multiple
  individual tests
locator:
  pages: []
  section: Use Cases
  figure_or_table: ''
  anchor_quote: each attestation corresponds to one invocation of a test suite
  anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup removal;
    case-insensitive matching
  source_url: https://raw.githubusercontent.com/in-toto/attestation/2dcd055e9f72e746687c306e35f4e59720ff45be/spec/predicates/test-result.md
  observed_heading: Use Cases
  artifact_sha256: 69908e4283311276f240e8209949a455aebb9ba0622eb0fee190a433682efbd6
source_fingerprint: 69908e4283311276f240e8209949a455aebb9ba0622eb0fee190a433682efbd6
source_statement: in-toto Test Result v0.1 models one test-suite invocation and can include results for
  multiple individual tests.
what_was_measured_or_examined: Targeted reading of the acquired specification/documentation passage; no
  implementation conformance or empirical test.
authors_interpretation: Not separately imported as an established conclusion. The source-statement field
  identifies reported observations or proposed rules; see source for broader interpretation.
our_use: Bind checker results and configuration to the exact tested artifact.
scope:
  population_or_domain: evaluation/verification
  task_or_setting: Targeted reading of the acquired specification/documentation passage; no implementation
    conformance or empirical test.
  model_or_tool: 'in-toto Predicate type: Test Result'
  time_context: Test Result v0.1.0 at 2dcd055e9f72e746687c306e35f4e59720ff45be
caveats:
- Passed tests establish only the checks actually specified; the format does not define research truth.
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
  source_fingerprint: 69908e4283311276f240e8209949a455aebb9ba0622eb0fee190a433682efbd6
  extracted_at: '2026-09-06'
reviews:
- actor: model
  model: GPT-5.6 Sol
  run_id: REV-0010
  blind_to_prior_reasoning: false
  source_fingerprint: 69908e4283311276f240e8209949a455aebb9ba0622eb0fee190a433682efbd6
  criteria: source-bounded evidence adjudication against extracted DR-0002 primary-source corpus
  result: pass
  reviewed_at: '2026-09-06'
related_claims: []
tags:
- DR-0002
- reviewed-evidence
- evaluation/verification
```
