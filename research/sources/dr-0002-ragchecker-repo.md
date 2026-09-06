# dr-0002-ragchecker-repo: RAGChecker: official implementation

```yaml
id: dr-0002-ragchecker-repo
title: 'RAGChecker: official implementation'
authors:
- amazon-science repository contributors
published: ''
type: framework
status: candidate
provenance:
  canonical_url: https://github.com/amazon-science/RAGChecker
  doi: []
  retrieved_at: '2026-09-06T00:17:44.113252+00:00'
  local_archive: External acquired corpus retained locally; resolve via artifact fingerprints, not a public
    repository path.
  sha256: 4b648c36ced5bd3f9ca6f521f16bd64a812a8d380483df9c426f66a304aef511
  source_version: 6091f08c00e676e87a970f2aeb4a23a484746348
  artifact_status: archived
  license: Apache-2.0
bibliographic_identity:
  acquisition_id: ragchecker-repo
  original_dr_name: RAGChecker
  original_dr_url: https://github.com/amazon-science/RAGChecker
  acquisition_reported_title: null
  acquisition_reported_authors: null
  identifiers: {}
  repository: amazon-science/RAGChecker
  organization_or_author_credit:
  - amazon-science repository contributors
reviewed_object:
  version: 6091f08c00e676e87a970f2aeb4a23a484746348
  immutable_repository_commit: 6091f08c00e676e87a970f2aeb4a23a484746348
  specification_commit: null
  acquisition_primary_sha256: 4b648c36ced5bd3f9ca6f521f16bd64a812a8d380483df9c426f66a304aef511
  reviewed_representation_sha256:
  - 09e8a9bcec8067104652c168685ab0931e7868f9c8284b66f5ae6edae5f1130b
  - d4290ed64c2edd0fce1d84e3f9dfb2881240fe534def76b8cd29ed6af683e287
  - 405ed94cb649be390ccab4d2a3c923d8f0930e536ea239d7ca19eafe5faad11e
  - ffe74c4e8551bdeb52a505d85f2edc6571c84ec56c6ed5e2fd7108ae0c52a016
  repository_file_fingerprints:
  - sha256: 09e8a9bcec8067104652c168685ab0931e7868f9c8284b66f5ae6edae5f1130b
    file: LICENSE
    commit: 6091f08c00e676e87a970f2aeb4a23a484746348
    line_count: 175
  - sha256: d4290ed64c2edd0fce1d84e3f9dfb2881240fe534def76b8cd29ed6af683e287
    file: NOTICE
    commit: 6091f08c00e676e87a970f2aeb4a23a484746348
    line_count: 1
  - sha256: 405ed94cb649be390ccab4d2a3c923d8f0930e536ea239d7ca19eafe5faad11e
    file: README.md
    commit: 6091f08c00e676e87a970f2aeb4a23a484746348
    line_count: 194
  - sha256: ffe74c4e8551bdeb52a505d85f2edc6571c84ec56c6ed5e2fd7108ae0c52a016
    file: ragchecker/evaluator.py
    commit: 6091f08c00e676e87a970f2aeb4a23a484746348
    line_count: 253
  historical_dr_exact_artifact_match: 'unresolved: DR reviewed bytes/version not supplied'
  intended_work_match: conceptual identity consistent with acquisition metadata and inspected primary
    surface
artifact_manifest:
- filename: github-metadata-f916792e359a3dd8.json
  sha256: f916792e359a3dd89856391a90493800882782553ac862f767bb8baea62d21c7
  byte_size: 12971
  role: metadata
  retrieved_at_utc: '2026-09-06T00:17:35.240982+00:00'
  final_url: https://api.github.com/repos/amazon-science/RAGChecker
  mime_type: application/json
- filename: 6091f08c00e676e87a970f2aeb4a23a484746348.tar
  sha256: 4b648c36ced5bd3f9ca6f521f16bd64a812a8d380483df9c426f66a304aef511
  byte_size: 121047040
  role: primary
  retrieved_at_utc: '2026-09-06T00:17:44.113252+00:00'
  mime_type: application/x-tar
- filename: latest-release-345113135b719faa.json
  sha256: 345113135b719faa655986370831cdd604717935cdb91cf7d92fd5f3e53e9d6f
  byte_size: 1852
  role: metadata
  retrieved_at_utc: '2026-09-06T00:17:45.172739+00:00'
  final_url: https://api.github.com/repos/amazon-science/RAGChecker/releases/latest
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
    commit: 6091f08c00e676e87a970f2aeb4a23a484746348
    sha256: 09e8a9bcec8067104652c168685ab0931e7868f9c8284b66f5ae6edae5f1130b
  - file: NOTICE
    commit: 6091f08c00e676e87a970f2aeb4a23a484746348
    sha256: d4290ed64c2edd0fce1d84e3f9dfb2881240fe534def76b8cd29ed6af683e287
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
    - ragchecker/evaluator.py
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
  checked_against_fingerprint: 4b648c36ced5bd3f9ca6f521f16bd64a812a8d380483df9c426f66a304aef511
  reviews: []
summary: RAGChecker exposes separate claim-extractor and checker configuration and selects an NLI, AlignScore
  or LLM checker in its constructor.
method:
  sample: See linked candidate-specific scope; no local replication performed.
  design: targeted primary-material intake, not exhaustive review
  measures: No new empirical measurement beyond local artifact integrity and locator checks.
  important_limitations:
  - Static configuration branching does not establish equivalent validity across checker backends.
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
- EVD-0093
notes:
- DR-0002 was a discovery pointer, not evidence authority. Historical DR-reviewed bytes were not supplied;
  identity resolution is not proof of exact version correspondence.
```
