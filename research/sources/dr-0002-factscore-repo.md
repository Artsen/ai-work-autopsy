# dr-0002-factscore-repo: FActScore: official implementation

```yaml
id: dr-0002-factscore-repo
title: 'FActScore: official implementation'
authors:
- shmsw25 repository contributors
published: ''
type: framework
status: candidate
provenance:
  canonical_url: https://github.com/shmsw25/FActScore
  doi: []
  retrieved_at: '2026-09-06T00:17:32.585574+00:00'
  local_archive: External acquired corpus retained locally; resolve via artifact fingerprints, not a public
    repository path.
  sha256: dd4951e2e10bd28d93cd285c727906b13f8f3e91bba1dd55de86df6933273ea7
  source_version: f28272deffcf33efc1f1117d5479c10bb75221a9
  artifact_status: archived
  license: MIT
bibliographic_identity:
  acquisition_id: factscore-repo
  original_dr_name: FActScore
  original_dr_url: https://github.com/shmsw25/FActScore
  acquisition_reported_title: null
  acquisition_reported_authors: null
  identifiers: {}
  repository: shmsw25/FActScore
  organization_or_author_credit:
  - shmsw25 repository contributors
reviewed_object:
  version: f28272deffcf33efc1f1117d5479c10bb75221a9
  immutable_repository_commit: f28272deffcf33efc1f1117d5479c10bb75221a9
  specification_commit: null
  acquisition_primary_sha256: dd4951e2e10bd28d93cd285c727906b13f8f3e91bba1dd55de86df6933273ea7
  reviewed_representation_sha256:
  - fd147c8f9043573a6bc6be2261a7ee2fac513b8f2996c9088b01ba52f81d35a9
  - 0def3ea1e5779551cb48301e8dc834dd7cb6e10886ae2795630554175d4ff68f
  - d6f61090ad3e2d0cdb84c46c48d27278c2be3c2ae5f3fec2268771a8413e4cdb
  repository_file_fingerprints:
  - sha256: fd147c8f9043573a6bc6be2261a7ee2fac513b8f2996c9088b01ba52f81d35a9
    file: LICENSE
    commit: f28272deffcf33efc1f1117d5479c10bb75221a9
    line_count: 21
  - sha256: 0def3ea1e5779551cb48301e8dc834dd7cb6e10886ae2795630554175d4ff68f
    file: README.md
    commit: f28272deffcf33efc1f1117d5479c10bb75221a9
    line_count: 180
  - sha256: d6f61090ad3e2d0cdb84c46c48d27278c2be3c2ae5f3fec2268771a8413e4cdb
    file: factscore/factscorer.py
    commit: f28272deffcf33efc1f1117d5479c10bb75221a9
    line_count: 366
  historical_dr_exact_artifact_match: 'unresolved: DR reviewed bytes/version not supplied'
  intended_work_match: conceptual identity consistent with acquisition metadata and inspected primary
    surface
artifact_manifest:
- filename: github-metadata-ae5bed2469f93e92.json
  sha256: ae5bed2469f93e92ce63d23c5b97494471bcbe679d0a14156ed5148dd1b64307
  byte_size: 5384
  role: metadata
  retrieved_at_utc: '2026-09-06T00:17:31.469481+00:00'
  final_url: https://api.github.com/repos/shmsw25/FActScore
  mime_type: application/json
- filename: f28272deffcf33efc1f1117d5479c10bb75221a9.tar
  sha256: dd4951e2e10bd28d93cd285c727906b13f8f3e91bba1dd55de86df6933273ea7
  byte_size: 112640
  role: primary
  retrieved_at_utc: '2026-09-06T00:17:32.585574+00:00'
  mime_type: application/x-tar
- filename: latest-release-0fb38f461c4cd065.json
  sha256: 0fb38f461c4cd06591ddfd8f8472215fb19388dc9d7cf4020485e4d79a91a0b0
  byte_size: 2256
  role: metadata
  retrieved_at_utc: '2026-09-06T00:17:33.491050+00:00'
  final_url: https://api.github.com/repos/shmsw25/FActScore/releases/latest
  mime_type: application/json
redistribution:
  classification: redistribution_confirmed
  license: MIT
  scope: First-party selected repository surfaces only; not blanket clearance for bundled third-party
    data.
  conditions: MIT requires preservation of copyright/permission notice.
  terms_urls: []
  license_files:
  - file: LICENSE
    commit: f28272deffcf33efc1f1117d5479c10bb75221a9
    sha256: fd147c8f9043573a6bc6be2261a7ee2fac513b8f2996c9088b01ba52f81d35a9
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
    - factscore/factscorer.py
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
  checked_against_fingerprint: dd4951e2e10bd28d93cd285c727906b13f8f3e91bba1dd55de86df6933273ea7
  reviews: []
summary: FActScore implementation applies a gamma-dependent fact-count penalty to supported-fact precision
  when gamma is enabled.
method:
  sample: See linked candidate-specific scope; no local replication performed.
  design: targeted primary-material intake, not exhaustive review
  measures: No new empirical measurement beyond local artifact integrity and locator checks.
  important_limitations:
  - Static code observation; no scorer was run and no resulting accuracy is claimed.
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
- EVD-0090
notes:
- DR-0002 was a discovery pointer, not evidence authority. Historical DR-reviewed bytes were not supplied;
  identity resolution is not proof of exact version correspondence.
```
