# dr-0002-otel-genai: OpenTelemetry GenAI Semantic Conventions

```yaml
id: dr-0002-otel-genai
title: OpenTelemetry GenAI Semantic Conventions
authors:
- open-telemetry repository contributors
published: ''
type: framework
status: candidate
provenance:
  canonical_url: https://github.com/open-telemetry/semantic-conventions-genai
  doi: []
  retrieved_at: '2026-09-06T00:17:29.385613+00:00'
  local_archive: External acquired corpus retained locally; resolve via artifact fingerprints, not a public
    repository path.
  sha256: 1a8222db64cfb4e35262bafaacebc956afc36e64228763be28baddedde7e5528
  source_version: 94f432d7126f5884d30a2cdde6f4e89908ebb6fd
  artifact_status: archived
  license: Apache-2.0
bibliographic_identity:
  acquisition_id: otel-genai
  original_dr_name: OpenTelemetry GenAI semantic conventions
  original_dr_url: https://github.com/open-telemetry/semantic-conventions-genai
  acquisition_reported_title: null
  acquisition_reported_authors: null
  identifiers: {}
  repository: open-telemetry/semantic-conventions-genai
  organization_or_author_credit:
  - open-telemetry repository contributors
reviewed_object:
  version: 94f432d7126f5884d30a2cdde6f4e89908ebb6fd
  immutable_repository_commit: 94f432d7126f5884d30a2cdde6f4e89908ebb6fd
  specification_commit: null
  acquisition_primary_sha256: 1a8222db64cfb4e35262bafaacebc956afc36e64228763be28baddedde7e5528
  reviewed_representation_sha256:
  - c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4
  - 8ab882b40b743b3474de8d651671e0421e82dd0a8a48967d1bd0d7b06380b46d
  - 4145af3ec45572af5e539b6c778019b3d82561f355995d2ec1ba14722b165f39
  - a5e437839341470fa0110574903ab1198b0240ea144ece045e3f28e57659a287
  - b6298d75a7dca8dd18511fb206ce3447845537b15bc4d96d2ba35fb491e10a44
  - 7bc1a3025319821cf8fc3e730e827149a9640ef2e4227bdb5abb02eed7faef69
  repository_file_fingerprints:
  - sha256: c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4
    file: LICENSE
    commit: 94f432d7126f5884d30a2cdde6f4e89908ebb6fd
    line_count: 201
  - sha256: 8ab882b40b743b3474de8d651671e0421e82dd0a8a48967d1bd0d7b06380b46d
    file: README.md
    commit: 94f432d7126f5884d30a2cdde6f4e89908ebb6fd
    line_count: 31
  - sha256: 4145af3ec45572af5e539b6c778019b3d82561f355995d2ec1ba14722b165f39
    file: docs/gen-ai/README.md
    commit: 94f432d7126f5884d30a2cdde6f4e89908ebb6fd
    line_count: 28
  - sha256: a5e437839341470fa0110574903ab1198b0240ea144ece045e3f28e57659a287
    file: docs/gen-ai/gen-ai-spans.md
    commit: 94f432d7126f5884d30a2cdde6f4e89908ebb6fd
    line_count: 1359
  - sha256: b6298d75a7dca8dd18511fb206ce3447845537b15bc4d96d2ba35fb491e10a44
    file: docs/gen-ai/gen-ai-agent-spans.md
    commit: 94f432d7126f5884d30a2cdde6f4e89908ebb6fd
    line_count: 1053
  - sha256: 7bc1a3025319821cf8fc3e730e827149a9640ef2e4227bdb5abb02eed7faef69
    file: model/gen-ai/spans.yaml
    commit: 94f432d7126f5884d30a2cdde6f4e89908ebb6fd
    line_count: 862
  historical_dr_exact_artifact_match: 'unresolved: DR reviewed bytes/version not supplied'
  intended_work_match: conceptual identity consistent with acquisition metadata and inspected primary
    surface
artifact_manifest:
- filename: github-metadata-afde0c84f9a4283f.json
  sha256: afde0c84f9a4283fd78ff35db11ed9c70374d113724e80b60df823cd52cc2294
  byte_size: 7364
  role: metadata
  retrieved_at_utc: '2026-09-06T00:17:27.531703+00:00'
  final_url: https://api.github.com/repos/open-telemetry/semantic-conventions-genai
  mime_type: application/json
- filename: 94f432d7126f5884d30a2cdde6f4e89908ebb6fd.tar
  sha256: 1a8222db64cfb4e35262bafaacebc956afc36e64228763be28baddedde7e5528
  byte_size: 7956480
  role: primary
  retrieved_at_utc: '2026-09-06T00:17:29.385613+00:00'
  mime_type: application/x-tar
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
    commit: 94f432d7126f5884d30a2cdde6f4e89908ebb6fd
    sha256: c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4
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
    - docs/gen-ai/README.md
    - docs/gen-ai/gen-ai-spans.md
    - docs/gen-ai/gen-ai-agent-spans.md
    - model/gen-ai/spans.yaml
    candidate_anchors_checked: 2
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
  checked_against_fingerprint: 1a8222db64cfb4e35262bafaacebc956afc36e64228763be28baddedde7e5528
  reviews: []
summary: The acquired GenAI span convention recommends covering a logical operation including all automatic
  retries within one span. The acquired GenAI inference-span convention marks input-message content as
  an opt-in attribute.
method:
  sample: See linked candidate-specific scope; no local replication performed.
  design: targeted primary-material intake, not exhaustive review
  measures: No new empirical measurement beyond local artifact integrity and locator checks.
  important_limitations:
  - Development-status convention; this does not require enabling retries in the project experiment harness.
  - An opt-in marker is not a redaction implementation or proof of safe downstream retention.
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
- EVD-0085
- EVD-0086
notes:
- Selected conventions explicitly have Development status; schema URL is TODO in README.
- DR-0002 was a discovery pointer, not evidence authority. Historical DR-reviewed bytes were not supplied;
  identity resolution is not proof of exact version correspondence.
```
