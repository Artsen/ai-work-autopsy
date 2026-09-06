# dr-0002-ro-crate-py: ro-crate-py: Research Object Crate library

```yaml
id: dr-0002-ro-crate-py
title: 'ro-crate-py: Research Object Crate library'
authors:
- ResearchObject repository contributors
published: ''
type: framework
status: candidate
provenance:
  canonical_url: https://github.com/ResearchObject/ro-crate-py
  doi: []
  retrieved_at: '2026-09-06T00:17:45.826651+00:00'
  local_archive: External acquired corpus retained locally; resolve via artifact fingerprints, not a public
    repository path.
  sha256: 991b5723535d2b02f8c1de9cbf4b0c196ff95a8fe47c4368785ae80e2ae71b8a
  source_version: 05effe591443934e48e3fe59c53d7bc01a3334e0
  artifact_status: archived
  license: Apache-2.0
bibliographic_identity:
  acquisition_id: ro-crate-py
  original_dr_name: ro-crate-py
  original_dr_url: https://github.com/ResearchObject/ro-crate-py
  acquisition_reported_title: null
  acquisition_reported_authors: null
  identifiers: {}
  repository: ResearchObject/ro-crate-py
  organization_or_author_credit:
  - ResearchObject repository contributors
reviewed_object:
  version: 05effe591443934e48e3fe59c53d7bc01a3334e0
  immutable_repository_commit: 05effe591443934e48e3fe59c53d7bc01a3334e0
  specification_commit: null
  acquisition_primary_sha256: 991b5723535d2b02f8c1de9cbf4b0c196ff95a8fe47c4368785ae80e2ae71b8a
  reviewed_representation_sha256:
  - cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
  - a7e39a5dd8dc241c9dd83f5055ed1cba995a701c4c1ffd666b372248b9b0c510
  - 91c5ae78e88f8db1556b8baa079cb6499ff58af83133a75a8e3ed083f6cb0fe3
  - 8d92aebe365cbcf31d8f0a2e4246bbc67b115b97da0d939573843e4514d57dc0
  repository_file_fingerprints:
  - sha256: cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
    file: LICENSE
    commit: 05effe591443934e48e3fe59c53d7bc01a3334e0
    line_count: 202
  - sha256: a7e39a5dd8dc241c9dd83f5055ed1cba995a701c4c1ffd666b372248b9b0c510
    file: README.md
    commit: 05effe591443934e48e3fe59c53d7bc01a3334e0
    line_count: 644
  - sha256: 91c5ae78e88f8db1556b8baa079cb6499ff58af83133a75a8e3ed083f6cb0fe3
    file: rocrate/model/metadata.py
    commit: 05effe591443934e48e3fe59c53d7bc01a3334e0
    line_count: 131
  - sha256: 8d92aebe365cbcf31d8f0a2e4246bbc67b115b97da0d939573843e4514d57dc0
    file: rocrate/rocrate.py
    commit: 05effe591443934e48e3fe59c53d7bc01a3334e0
    line_count: 979
  historical_dr_exact_artifact_match: 'unresolved: DR reviewed bytes/version not supplied'
  intended_work_match: conceptual identity consistent with acquisition metadata and inspected primary
    surface
artifact_manifest:
- filename: github-metadata-c9de91e5bbc6dff6.json
  sha256: c9de91e5bbc6dff6d7d0fd2ca044c1dda9759b9cfdc0e4b9b708e29ff120a87c
  byte_size: 6832
  role: metadata
  retrieved_at_utc: '2026-09-06T00:17:44.120117+00:00'
  final_url: https://api.github.com/repos/ResearchObject/ro-crate-py
  mime_type: application/json
- filename: 05effe591443934e48e3fe59c53d7bc01a3334e0.tar
  sha256: 991b5723535d2b02f8c1de9cbf4b0c196ff95a8fe47c4368785ae80e2ae71b8a
  byte_size: 2631680
  role: primary
  retrieved_at_utc: '2026-09-06T00:17:45.826651+00:00'
  mime_type: application/x-tar
- filename: latest-release-71929e25efafb375.json
  sha256: 71929e25efafb375068826ca25243ffaa638578e9a7c1911ecf1871c629c817f
  byte_size: 2383
  role: metadata
  retrieved_at_utc: '2026-09-06T00:17:47.013487+00:00'
  final_url: https://api.github.com/repos/ResearchObject/ro-crate-py/releases/latest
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
    commit: 05effe591443934e48e3fe59c53d7bc01a3334e0
    sha256: cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
citation_correction: null
intake:
  identity: resolved at work level; version limits preserved
  artifact: all inventoried hash/size checks passed
  content:
    mode: targeted primary-material intake, not exhaustive review
    candidate_pages: []
    selected_repository_files:
    - LICENSE
    - README.md
    - rocrate/model/metadata.py
    - rocrate/rocrate.py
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
  checked_against_fingerprint: 991b5723535d2b02f8c1de9cbf4b0c196ff95a8fe47c4368785ae80e2ae71b8a
  reviews: []
summary: The acquired ro-crate-py implementation defaults metadata to RO-Crate 1.2 and enumerates supported
  1.0, 1.1 and 1.2 variants.
method:
  sample: See linked candidate-specific scope; no local replication performed.
  design: targeted primary-material intake, not exhaustive review
  measures: No new empirical measurement beyond local artifact integrity and locator checks.
  important_limitations:
  - Static version declarations are not a conformance or round-trip interoperability test.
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
- EVD-0096
notes:
- DR-0002 was a discovery pointer, not evidence authority. Historical DR-reviewed bytes were not supplied;
  identity resolution is not proof of exact version correspondence.
```
