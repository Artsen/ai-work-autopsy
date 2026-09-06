# dr-0002-sodamem-repo: SodaMem: memory implementation

```yaml
id: dr-0002-sodamem-repo
title: 'SodaMem: memory implementation'
authors:
- SodaMem repository contributors
published: ''
type: framework
status: candidate
provenance:
  canonical_url: https://github.com/SodaMem/SodaMem
  doi: []
  retrieved_at: '2026-09-06T00:17:41.582026+00:00'
  local_archive: External acquired corpus retained locally; resolve via artifact fingerprints, not a public
    repository path.
  sha256: a304706efa4e457396b0604087f4998365c5048bb99126d5146af758bf8afe9e
  source_version: 5c953a105b1bd772e747a51d3cc5bb9a31e32c16
  artifact_status: archived
  license: Apache-2.0
bibliographic_identity:
  acquisition_id: sodamem-repo
  original_dr_name: SodaMem
  original_dr_url: https://github.com/SodaMem/SodaMem
  acquisition_reported_title: null
  acquisition_reported_authors: null
  identifiers: {}
  repository: SodaMem/SodaMem
  organization_or_author_credit:
  - SodaMem repository contributors
reviewed_object:
  version: 5c953a105b1bd772e747a51d3cc5bb9a31e32c16
  immutable_repository_commit: 5c953a105b1bd772e747a51d3cc5bb9a31e32c16
  specification_commit: null
  acquisition_primary_sha256: a304706efa4e457396b0604087f4998365c5048bb99126d5146af758bf8afe9e
  reviewed_representation_sha256:
  - cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
  - 506b09235a12e3a3aa0ac122405ee1da045511de80d8232e546ccdf733583a76
  - 370e633c996f6258f490010aaa3bdb22f87589cb64a465de7ffa1615abe3b301
  - 5231666e24a306c8f2df7c3d77361dfe1f74f2b2a47d2bbc509249a962cb6c17
  repository_file_fingerprints:
  - sha256: cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
    file: LICENSE
    commit: 5c953a105b1bd772e747a51d3cc5bb9a31e32c16
    line_count: 202
  - sha256: 506b09235a12e3a3aa0ac122405ee1da045511de80d8232e546ccdf733583a76
    file: NOTICE
    commit: 5c953a105b1bd772e747a51d3cc5bb9a31e32c16
    line_count: 14
  - sha256: 370e633c996f6258f490010aaa3bdb22f87589cb64a465de7ffa1615abe3b301
    file: README.md
    commit: 5c953a105b1bd772e747a51d3cc5bb9a31e32c16
    line_count: 375
  - sha256: 5231666e24a306c8f2df7c3d77361dfe1f74f2b2a47d2bbc509249a962cb6c17
    file: sodamem/memory/storage/schema.py
    commit: 5c953a105b1bd772e747a51d3cc5bb9a31e32c16
    line_count: 399
  historical_dr_exact_artifact_match: 'unresolved: DR reviewed bytes/version not supplied'
  intended_work_match: conceptual identity consistent with acquisition metadata and inspected primary
    surface
artifact_manifest:
- filename: github-metadata-3ec9f298a2c2763f.json
  sha256: 3ec9f298a2c2763fb409c98e281bba46860867e22b57eef8fe78f0c2a4cd56a0
  byte_size: 6221
  role: metadata
  retrieved_at_utc: '2026-09-06T00:17:36.069225+00:00'
  final_url: https://api.github.com/repos/SodaMem/SodaMem
  mime_type: application/json
- filename: 5c953a105b1bd772e747a51d3cc5bb9a31e32c16.tar
  sha256: a304706efa4e457396b0604087f4998365c5048bb99126d5146af758bf8afe9e
  byte_size: 17510400
  role: primary
  retrieved_at_utc: '2026-09-06T00:17:41.582026+00:00'
  mime_type: application/x-tar
- filename: latest-release-de8b8248efa3a64e.json
  sha256: de8b8248efa3a64eda7489f5af8dea0e2d1d3a5bdb0318b5375a78457cecbb6a
  byte_size: 2388
  role: metadata
  retrieved_at_utc: '2026-09-06T00:17:42.646574+00:00'
  final_url: https://api.github.com/repos/SodaMem/SodaMem/releases/latest
  mime_type: application/json
redistribution:
  classification: redistribution_confirmed
  license: Apache-2.0
  scope: First-party selected repository surfaces only; not blanket clearance for bundled third-party
    data.
  conditions: Apache-2.0 conditions include license copy, retained notices and marking modifications;
    any NOTICE and third-party exclusions also apply.
  terms_urls: []
  license_files:
  - file: LICENSE
    commit: 5c953a105b1bd772e747a51d3cc5bb9a31e32c16
    sha256: cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
  - file: NOTICE
    commit: 5c953a105b1bd772e747a51d3cc5bb9a31e32c16
    sha256: 506b09235a12e3a3aa0ac122405ee1da045511de80d8232e546ccdf733583a76
citation_correction: null
intake:
  identity: resolved at work level; version limits preserved
  artifact: all inventoried hash/size checks passed
  content:
    mode: targeted primary-material intake, not exhaustive review
    candidate_pages: []
    selected_repository_files:
    - LICENSE
    - NOTICE
    - README.md
    - sodamem/memory/storage/schema.py
    candidate_anchors_checked: 1
    independent_review: false
    empirical_results_reproduced: false
  evidence: candidate only; no adjudication
  extraction_completeness: partial_nontext_not_rendered
  ocr_used: false
  full_text_committed: false
review_provenance:
  registered_by:
    actor: model
    model: unknown (Codex session; exact backend identity not independently recorded)
    run_id: dr-0002-local-intake-20260906
    registered_at: '2026-09-06'
  primary_source_checked: true
  checked_against_fingerprint: a304706efa4e457396b0604087f4998365c5048bb99126d5146af758bf8afe9e
  reviews: []
summary: SodaMem source-span storage includes turn identity, character offsets, text hash and alignment-method/confidence
  fields.
method:
  sample: See linked candidate-specific scope; no local replication performed.
  design: targeted primary-material intake, not exhaustive review
  measures: No new empirical measurement beyond local artifact integrity and locator checks.
  important_limitations:
  - Stored confidence defaults and offsets are not proof that alignment or inferred facts are correct.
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
- EVD-0094
notes:
- DR-0002 was a discovery pointer, not evidence authority. Historical DR-reviewed bytes were not supplied;
  identity resolution is not proof of exact version correspondence.
```
