# dr-0002-python-prov: PROV Python library

```yaml
id: dr-0002-python-prov
title: PROV Python library
authors:
- trungdong repository contributors
published: ''
type: framework
status: candidate
provenance:
  canonical_url: https://github.com/trungdong/prov
  doi: []
  retrieved_at: '2026-09-06T00:17:28.457152+00:00'
  local_archive: External acquired corpus retained locally; resolve via artifact fingerprints, not a public
    repository path.
  sha256: 5107607f0f8850a2b94ad8dec55f5612fc8817310b8f777574ef4c98fe003789
  source_version: d276e16d64a21393158689f10313cc6979e97abb
  artifact_status: archived
  license: MIT
bibliographic_identity:
  acquisition_id: python-prov
  original_dr_name: Python prov
  original_dr_url: https://github.com/trungdong/prov
  acquisition_reported_title: null
  acquisition_reported_authors: null
  identifiers: {}
  repository: trungdong/prov
  organization_or_author_credit:
  - trungdong repository contributors
reviewed_object:
  version: d276e16d64a21393158689f10313cc6979e97abb
  immutable_repository_commit: d276e16d64a21393158689f10313cc6979e97abb
  specification_commit: null
  acquisition_primary_sha256: 5107607f0f8850a2b94ad8dec55f5612fc8817310b8f777574ef4c98fe003789
  reviewed_representation_sha256:
  - f19ff54eb1f48d8e162727d0bfdb9b50c47a57f26f693a1591c798109fd1c651
  - 031b4868aa0e67b0b0487c3633ee71c974c1db41f6859068e23ab27ba7400fd0
  - 31f9d16f57ac7e8c166881635ccf75161d9ef544070ecb31529128bfc22cc93a
  - 840aed837fd3a5930d89967405ee9bd3286e63db01015eb62d63ede465ca5be0
  repository_file_fingerprints:
  - sha256: f19ff54eb1f48d8e162727d0bfdb9b50c47a57f26f693a1591c798109fd1c651
    file: LICENSE
    commit: d276e16d64a21393158689f10313cc6979e97abb
    line_count: 22
  - sha256: 031b4868aa0e67b0b0487c3633ee71c974c1db41f6859068e23ab27ba7400fd0
    file: README.md
    commit: d276e16d64a21393158689f10313cc6979e97abb
    line_count: 46
  - sha256: 31f9d16f57ac7e8c166881635ccf75161d9ef544070ecb31529128bfc22cc93a
    file: src/prov/model/bundle.py
    commit: d276e16d64a21393158689f10313cc6979e97abb
    line_count: 1954
  - sha256: 840aed837fd3a5930d89967405ee9bd3286e63db01015eb62d63ede465ca5be0
    file: src/prov/model/records.py
    commit: d276e16d64a21393158689f10313cc6979e97abb
    line_count: 1703
  historical_dr_exact_artifact_match: 'unresolved: DR reviewed bytes/version not supplied'
  intended_work_match: conceptual identity consistent with acquisition metadata and inspected primary
    surface
artifact_manifest:
- filename: github-metadata-04dc56d289ac3f41.json
  sha256: 04dc56d289ac3f4163b12038ce6a7f1e25a6e8911b48528f246871cf318fa86b
  byte_size: 5151
  role: metadata
  retrieved_at_utc: '2026-09-06T00:17:27.137130+00:00'
  final_url: https://api.github.com/repos/trungdong/prov
  mime_type: application/json
- filename: d276e16d64a21393158689f10313cc6979e97abb.tar
  sha256: 5107607f0f8850a2b94ad8dec55f5612fc8817310b8f777574ef4c98fe003789
  byte_size: 4812800
  role: primary
  retrieved_at_utc: '2026-09-06T00:17:28.457152+00:00'
  mime_type: application/x-tar
- filename: latest-release-5cb53db22fe7caa0.json
  sha256: 5cb53db22fe7caa03b327c92dfbf1b69f809e4cdb71c039db75c57f08c768213
  byte_size: 3684
  role: metadata
  retrieved_at_utc: '2026-09-06T00:17:29.934084+00:00'
  final_url: https://api.github.com/repos/trungdong/prov/releases/latest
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
    commit: d276e16d64a21393158689f10313cc6979e97abb
    sha256: f19ff54eb1f48d8e162727d0bfdb9b50c47a57f26f693a1591c798109fd1c651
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
    - src/prov/model/bundle.py
    - src/prov/model/records.py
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
  checked_against_fingerprint: 5107607f0f8850a2b94ad8dec55f5612fc8817310b8f777574ef4c98fe003789
  reviews: []
summary: The Python PROV library documents import/export support for PROV-O, PROV-XML, PROV-JSON and PROV-JSONLD.
method:
  sample: See linked candidate-specific scope; no local replication performed.
  design: targeted primary-material intake, not exhaustive review
  measures: No new empirical measurement beyond local artifact integrity and locator checks.
  important_limitations:
  - Feature documentation is not a conformance test; package dependencies and round-trip behavior need
    a later bounded test.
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
- EVD-0084
notes:
- DR-0002 was a discovery pointer, not evidence authority. Historical DR-reviewed bytes were not supplied;
  identity resolution is not proof of exact version correspondence.
```
