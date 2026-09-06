# dr-0002-in-toto-statement: in-toto Statement layer specification

```yaml
id: dr-0002-in-toto-statement
title: in-toto Statement layer specification
authors:
- in-toto attestation contributors
published: ''
type: framework
status: candidate
provenance:
  canonical_url: https://in-toto.io/Statement/v1
  doi: []
  retrieved_at: '2026-09-06T00:17:25.123273+00:00'
  local_archive: External acquired corpus retained locally; resolve via artifact fingerprints, not a public
    repository path.
  sha256: 73a63bf0208250f1ba7d8d0165994efd16f2dd55ab4100c2bbd5e5292e5d4a0b
  source_version: Statement v1 at 2dcd055e9f72e746687c306e35f4e59720ff45be
  artifact_status: archived
  license: Apache-2.0
bibliographic_identity:
  acquisition_id: in-toto-statement
  original_dr_name: in-toto Statement v1
  original_dr_url: https://in-toto.io/Statement/v1
  acquisition_reported_title: attestation/spec/v1/statement.md at main · in-toto/attestation · GitHub
  acquisition_reported_authors: null
  identifiers: {}
  repository: null
  organization_or_author_credit:
  - in-toto attestation contributors
reviewed_object:
  version: Statement v1 at 2dcd055e9f72e746687c306e35f4e59720ff45be
  immutable_repository_commit: null
  specification_commit: 2dcd055e9f72e746687c306e35f4e59720ff45be
  acquisition_primary_sha256: 73a63bf0208250f1ba7d8d0165994efd16f2dd55ab4100c2bbd5e5292e5d4a0b
  reviewed_representation_sha256:
  - cbe684a18b812b8b613d9202eb43b2ea24477f91a2ad6ca5be935185a455ebea
  repository_file_fingerprints: []
  historical_dr_exact_artifact_match: 'unresolved: DR reviewed bytes/version not supplied'
  intended_work_match: conceptual identity consistent with acquisition metadata and inspected primary
    surface
artifact_manifest:
- filename: canonical-73a63bf0208250f1.html
  sha256: 73a63bf0208250f1ba7d8d0165994efd16f2dd55ab4100c2bbd5e5292e5d4a0b
  byte_size: 251118
  role: primary
  retrieved_at_utc: '2026-09-06T00:17:25.123273+00:00'
  final_url: https://github.com/in-toto/attestation/blob/main/spec/v1/statement.md
  mime_type: text/html
- filename: pinned-spec-cbe684a18b812b8b.md
  sha256: cbe684a18b812b8b613d9202eb43b2ea24477f91a2ad6ca5be935185a455ebea
  byte_size: 2492
  role: supporting-primary
  retrieved_at_utc: '2026-09-06T00:22:15.146713+00:00'
  final_url: https://raw.githubusercontent.com/in-toto/attestation/2dcd055e9f72e746687c306e35f4e59720ff45be/spec/v1/statement.md
  mime_type: text/plain
- filename: upstream-license-b3a6ac899861c2c2.txt
  sha256: b3a6ac899861c2c28a1abd5c7ea8733fefaed6938d730e099c42671386032aeb
  byte_size: 559
  role: license-evidence
  retrieved_at_utc: '2026-09-06T00:22:15.792707+00:00'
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
    retrieved_at_utc: '2026-09-06T00:22:15.792707+00:00'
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
    candidate_anchors_checked: 1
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
  checked_against_fingerprint: 73a63bf0208250f1ba7d8d0165994efd16f2dd55ab4100c2bbd5e5292e5d4a0b
  reviews: []
summary: in-toto Statement v1 binds attestations to subject artifacts matched by digest and identifies
  the predicate type.
method:
  sample: See linked candidate-specific scope; no local replication performed.
  design: targeted primary-material intake, not exhaustive review
  measures: No new empirical measurement beyond local artifact integrity and locator checks.
  important_limitations:
  - The binding does not verify the predicate claim or replace trust in an attesting party.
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
- EVD-0079
notes:
- DR-0002 was a discovery pointer, not evidence authority. Historical DR-reviewed bytes were not supplied;
  identity resolution is not proof of exact version correspondence.
```
