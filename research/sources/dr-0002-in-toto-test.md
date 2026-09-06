# dr-0002-in-toto-test: in-toto Predicate type: Test Result

```yaml
id: dr-0002-in-toto-test
title: 'in-toto Predicate type: Test Result'
authors:
- Aditya Sirish A Yelgundhalli / in-toto attestation contributors
published: ''
type: framework
status: candidate
provenance:
  canonical_url: https://in-toto.io/attestation/test-result/
  doi: []
  retrieved_at: '2026-09-06T00:17:26.640301+00:00'
  local_archive: External acquired corpus retained locally; resolve via artifact fingerprints, not a public
    repository path.
  sha256: a96e23f24c68b409348da82dddaf458591d058f372e2a24a78ca4329c186433d
  source_version: Test Result v0.1.0 at 2dcd055e9f72e746687c306e35f4e59720ff45be
  artifact_status: archived
  license: Apache-2.0
bibliographic_identity:
  acquisition_id: in-toto-test
  original_dr_name: in-toto Test Result Attestation
  original_dr_url: https://in-toto.io/attestation/test-result/
  acquisition_reported_title: attestation/spec/predicates/test-result.md at main · in-toto/attestation
    · GitHub
  acquisition_reported_authors: null
  identifiers: {}
  repository: null
  organization_or_author_credit:
  - Aditya Sirish A Yelgundhalli / in-toto attestation contributors
reviewed_object:
  version: Test Result v0.1.0 at 2dcd055e9f72e746687c306e35f4e59720ff45be
  immutable_repository_commit: null
  specification_commit: 2dcd055e9f72e746687c306e35f4e59720ff45be
  acquisition_primary_sha256: a96e23f24c68b409348da82dddaf458591d058f372e2a24a78ca4329c186433d
  reviewed_representation_sha256:
  - 69908e4283311276f240e8209949a455aebb9ba0622eb0fee190a433682efbd6
  repository_file_fingerprints: []
  historical_dr_exact_artifact_match: 'unresolved: DR reviewed bytes/version not supplied'
  intended_work_match: conceptual identity consistent with acquisition metadata and inspected primary
    surface
artifact_manifest:
- filename: canonical-a96e23f24c68b409.html
  sha256: a96e23f24c68b409348da82dddaf458591d058f372e2a24a78ca4329c186433d
  byte_size: 297094
  role: primary
  retrieved_at_utc: '2026-09-06T00:17:26.640301+00:00'
  final_url: https://github.com/in-toto/attestation/blob/main/spec/predicates/test-result.md
  mime_type: text/html
- filename: pinned-spec-69908e4283311276.md
  sha256: 69908e4283311276f240e8209949a455aebb9ba0622eb0fee190a433682efbd6
  byte_size: 6412
  role: supporting-primary
  retrieved_at_utc: '2026-09-06T00:22:17.808162+00:00'
  final_url: https://raw.githubusercontent.com/in-toto/attestation/2dcd055e9f72e746687c306e35f4e59720ff45be/spec/predicates/test-result.md
  mime_type: text/plain
- filename: upstream-license-b3a6ac899861c2c2.txt
  sha256: b3a6ac899861c2c28a1abd5c7ea8733fefaed6938d730e099c42671386032aeb
  byte_size: 559
  role: license-evidence
  retrieved_at_utc: '2026-09-06T00:22:18.446681+00:00'
  final_url: https://raw.githubusercontent.com/in-toto/attestation/2dcd055e9f72e746687c306e35f4e59720ff45be/LICENSE
  mime_type: text/plain
redistribution:
  classification: redistribution_confirmed
  license: Apache-2.0
  scope: Pinned first-party specification markdown; not GitHub page chrome
  conditions: Retain license, copyright/NOTICE and modification notices. No full text committed.
  terms_urls:
  - https://raw.githubusercontent.com/in-toto/attestation/2dcd055e9f72e746687c306e35f4e59720ff45be/LICENSE
  license_artifacts:
  - filename: upstream-license-b3a6ac899861c2c2.txt
    sha256: b3a6ac899861c2c28a1abd5c7ea8733fefaed6938d730e099c42671386032aeb
    byte_size: 559
    role: license-evidence
    retrieved_at_utc: '2026-09-06T00:22:18.446681+00:00'
    final_url: https://raw.githubusercontent.com/in-toto/attestation/2dcd055e9f72e746687c306e35f4e59720ff45be/LICENSE
    mime_type: text/plain
citation_correction: null
intake:
  identity: resolved at work level; version limits preserved
  artifact: all inventoried hash/size checks passed
  content:
    mode: targeted primary-material intake, not exhaustive review
    candidate_pages: []
    selected_repository_files: []
    candidate_anchors_checked: 2
    independent_review: false
    empirical_results_reproduced: false
  evidence: candidate only; no adjudication
  extraction_completeness: selected_text_extracted
  ocr_used: false
  full_text_committed: false
review_provenance:
  registered_by:
    actor: model
    model: unknown (Codex session; exact backend identity not independently recorded)
    run_id: dr-0002-local-intake-20260906
    registered_at: '2026-09-06'
  primary_source_checked: true
  checked_against_fingerprint: a96e23f24c68b409348da82dddaf458591d058f372e2a24a78ca4329c186433d
  reviews: []
summary: in-toto Test Result v0.1 models one test-suite invocation and can include results for multiple
  individual tests. in-toto Test Result requires both the run result and the configuration used for the
  test invocation.
method:
  sample: See linked candidate-specific scope; no local replication performed.
  design: targeted primary-material intake, not exhaustive review
  measures: No new empirical measurement beyond local artifact integrity and locator checks.
  important_limitations:
  - Passed tests establish only the checks actually specified; the format does not define research truth.
  - Producer and consumer still need shared test semantics and an adequate policy.
claims_supported: []
claims_weakened: []
useful_quotes: []
what_it_establishes:
- Candidate source statements are indexed for later adjudication; intake itself establishes local artifact
  identity only.
what_it_does_not_establish:
- Independent source validation, accepted claim support, or a decision to adopt the external system.
used_in: []
candidate_evidence:
- EVD-0081
- EVD-0082
notes:
- DR-0002 was a discovery pointer, not evidence authority. Historical DR-reviewed bytes were not supplied;
  identity resolution is not proof of exact version correspondence.
```
