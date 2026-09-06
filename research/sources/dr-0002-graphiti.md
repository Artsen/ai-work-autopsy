# dr-0002-graphiti: Graphiti: temporal context graphs

```yaml
id: dr-0002-graphiti
title: 'Graphiti: temporal context graphs'
authors:
- getzep repository contributors
published: ''
type: framework
status: candidate
provenance:
  canonical_url: https://github.com/getzep/graphiti
  doi: []
  retrieved_at: '2026-09-06T00:17:45.877335+00:00'
  local_archive: External acquired corpus retained locally; resolve via artifact fingerprints, not a public
    repository path.
  sha256: 79d628cb9e12f1d02d624ca5b575bfc6d98850f963a3df7acc5745cfd70c50d6
  source_version: 547422865cca9fb5a82915c074d899428c145ff4
  artifact_status: archived
  license: Apache-2.0
bibliographic_identity:
  acquisition_id: graphiti
  original_dr_name: Graphiti
  original_dr_url: https://github.com/getzep/graphiti
  acquisition_reported_title: null
  acquisition_reported_authors: null
  identifiers: {}
  repository: getzep/graphiti
  organization_or_author_credit:
  - getzep repository contributors
reviewed_object:
  version: 547422865cca9fb5a82915c074d899428c145ff4
  immutable_repository_commit: 547422865cca9fb5a82915c074d899428c145ff4
  specification_commit: null
  acquisition_primary_sha256: 79d628cb9e12f1d02d624ca5b575bfc6d98850f963a3df7acc5745cfd70c50d6
  reviewed_representation_sha256:
  - 2825300b20d7b951209835a4a331f29e24725a39d65168e4b831df53aa372650
  - ce1628c02b3c6fd5b59e3e48dc61c958f07824033b4d0b989bb8d433932b6b3f
  - 0151d72ebfb057033c6d52a163e22f252f67b915722e14315b685c7831b3b1c6
  repository_file_fingerprints:
  - sha256: 2825300b20d7b951209835a4a331f29e24725a39d65168e4b831df53aa372650
    file: LICENSE
    commit: 547422865cca9fb5a82915c074d899428c145ff4
    line_count: 201
  - sha256: ce1628c02b3c6fd5b59e3e48dc61c958f07824033b4d0b989bb8d433932b6b3f
    file: README.md
    commit: 547422865cca9fb5a82915c074d899428c145ff4
    line_count: 711
  - sha256: 0151d72ebfb057033c6d52a163e22f252f67b915722e14315b685c7831b3b1c6
    file: graphiti_core/edges.py
    commit: 547422865cca9fb5a82915c074d899428c145ff4
    line_count: 1046
  historical_dr_exact_artifact_match: 'unresolved: DR reviewed bytes/version not supplied'
  intended_work_match: conceptual identity consistent with acquisition metadata and inspected primary
    surface
artifact_manifest:
- filename: github-metadata-05aa744b6fca12bc.json
  sha256: 05aa744b6fca12bca9a758f17b7e9263e8fc8cf9c9a83e1be3103f2bfc2b5e5a
  byte_size: 6094
  role: metadata
  retrieved_at_utc: '2026-09-06T00:17:42.680687+00:00'
  final_url: https://api.github.com/repos/getzep/graphiti
  mime_type: application/json
- filename: 547422865cca9fb5a82915c074d899428c145ff4.tar
  sha256: 79d628cb9e12f1d02d624ca5b575bfc6d98850f963a3df7acc5745cfd70c50d6
  byte_size: 22845440
  role: primary
  retrieved_at_utc: '2026-09-06T00:17:45.877335+00:00'
  mime_type: application/x-tar
- filename: latest-release-bca33c6dfc06504f.json
  sha256: bca33c6dfc06504ff1b944b22551016b074316df912d1923150c5f4167019063
  byte_size: 3107
  role: metadata
  retrieved_at_utc: '2026-09-06T00:17:47.046975+00:00'
  final_url: https://api.github.com/repos/getzep/graphiti/releases/latest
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
    commit: 547422865cca9fb5a82915c074d899428c145ff4
    sha256: 2825300b20d7b951209835a4a331f29e24725a39d65168e4b831df53aa372650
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
    - graphiti_core/edges.py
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
  checked_against_fingerprint: 79d628cb9e12f1d02d624ca5b575bfc6d98850f963a3df7acc5745cfd70c50d6
  reviews: []
summary: Graphiti EntityEdge stores source episode references alongside validity and invalidation timestamps.
method:
  sample: See linked candidate-specific scope; no local replication performed.
  design: targeted primary-material intake, not exhaustive review
  measures: No new empirical measurement beyond local artifact integrity and locator checks.
  important_limitations:
  - The code labels extracted content a fact; that label must not be imported as adjudicated truth.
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
- EVD-0095
notes:
- DR-0002 was a discovery pointer, not evidence authority. Historical DR-reviewed bytes were not supplied;
  identity resolution is not proof of exact version correspondence.
```
