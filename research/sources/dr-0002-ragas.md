# dr-0002-ragas: Ragas evaluation toolkit

```yaml
id: dr-0002-ragas
title: Ragas evaluation toolkit
authors:
- explodinggradients repository contributors
published: ''
type: framework
status: candidate
provenance:
  canonical_url: https://github.com/vibrantlabsai/ragas
  doi: []
  retrieved_at: '2026-09-06T00:17:39.971507+00:00'
  local_archive: External acquired corpus retained locally; resolve via artifact fingerprints, not a public
    repository path.
  sha256: 12576a5decfc377d0bc221e8536648dc129c50f3538c575b87f8435f46392d9e
  source_version: 298b68274234c060deacab3cf5fb52aa3a20e885
  artifact_status: archived
  license: Apache-2.0
bibliographic_identity:
  acquisition_id: ragas
  original_dr_name: RAGAS
  original_dr_url: https://github.com/explodinggradients/ragas
  acquisition_reported_title: null
  acquisition_reported_authors: null
  identifiers: {}
  repository: explodinggradients/ragas
  organization_or_author_credit:
  - explodinggradients repository contributors
reviewed_object:
  version: 298b68274234c060deacab3cf5fb52aa3a20e885
  immutable_repository_commit: 298b68274234c060deacab3cf5fb52aa3a20e885
  specification_commit: null
  acquisition_primary_sha256: 12576a5decfc377d0bc221e8536648dc129c50f3538c575b87f8435f46392d9e
  reviewed_representation_sha256:
  - 664b930830f291c2936ab30bcd6ef9ca6c9c7384cc475ae0c526156a27d5a6c6
  - af20b2258507b12bf930e897b63ee5bb87aac4a4696da078ea5a3c29addb6db7
  - 823fdb1670b189ddf980ed0b5e524a346ba00cf4d128f655cb81dedb16b12847
  - 79fdbacf1229e5cf1d0d17963ce00b7dd90f6f7e4692a683bc7b3845e2dd88f4
  repository_file_fingerprints:
  - sha256: 664b930830f291c2936ab30bcd6ef9ca6c9c7384cc475ae0c526156a27d5a6c6
    file: LICENSE
    commit: 298b68274234c060deacab3cf5fb52aa3a20e885
    line_count: 201
  - sha256: af20b2258507b12bf930e897b63ee5bb87aac4a4696da078ea5a3c29addb6db7
    file: README.md
    commit: 298b68274234c060deacab3cf5fb52aa3a20e885
    line_count: 194
  - sha256: 823fdb1670b189ddf980ed0b5e524a346ba00cf4d128f655cb81dedb16b12847
    file: src/ragas/dataset_schema.py
    commit: 298b68274234c060deacab3cf5fb52aa3a20e885
    line_count: 837
  - sha256: 79fdbacf1229e5cf1d0d17963ce00b7dd90f6f7e4692a683bc7b3845e2dd88f4
    file: src/ragas/evaluation.py
    commit: 298b68274234c060deacab3cf5fb52aa3a20e885
    line_count: 484
  historical_dr_exact_artifact_match: 'unresolved: DR reviewed bytes/version not supplied'
  intended_work_match: conceptual identity consistent with acquisition metadata and inspected primary
    surface
artifact_manifest:
- filename: github-metadata-37c05df92c6b8f04.json
  sha256: 37c05df92c6b8f04847480349cdc1adef462e136084113bb1e91c2adf58b9f31
  byte_size: 6420
  role: metadata
  retrieved_at_utc: '2026-09-06T00:17:33.194010+00:00'
  final_url: https://api.github.com/repositories/637924634
  mime_type: application/json
- filename: 298b68274234c060deacab3cf5fb52aa3a20e885.tar
  sha256: 12576a5decfc377d0bc221e8536648dc129c50f3538c575b87f8435f46392d9e
  byte_size: 49489920
  role: primary
  retrieved_at_utc: '2026-09-06T00:17:39.971507+00:00'
  mime_type: application/x-tar
- filename: latest-release-9812b3df5e28b1b2.json
  sha256: 9812b3df5e28b1b2078c25eb34f6e783903d7fe24bf386060a6f84831d9ca7cb
  byte_size: 3482
  role: metadata
  retrieved_at_utc: '2026-09-06T00:17:41.179643+00:00'
  final_url: https://api.github.com/repositories/637924634/releases/latest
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
    commit: 298b68274234c060deacab3cf5fb52aa3a20e885
    sha256: 664b930830f291c2936ab30bcd6ef9ca6c9c7384cc475ae0c526156a27d5a6c6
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
    - src/ragas/dataset_schema.py
    - src/ragas/evaluation.py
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
  checked_against_fingerprint: 12576a5decfc377d0bc221e8536648dc129c50f3538c575b87f8435f46392d9e
  reviews: []
summary: Ragas SingleTurnSample represents retrieved contexts separately from reference contexts and generated
  response separately from reference answer.
method:
  sample: See linked candidate-specific scope; no local replication performed.
  design: targeted primary-material intake, not exhaustive review
  measures: No new empirical measurement beyond local artifact integrity and locator checks.
  important_limitations:
  - Schema fields are optional; their existence does not establish valid annotations or judge calibration.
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
- EVD-0091
notes:
- Acquisition followed the original explodinggradients/ragas citation to canonical vibrantlabsai/ragas.
  Preserve original URL and acquired commit; no version correspondence to DR is implied.
- DR-0002 was a discovery pointer, not evidence authority. Historical DR-reviewed bytes were not supplied;
  identity resolution is not proof of exact version correspondence.
```
