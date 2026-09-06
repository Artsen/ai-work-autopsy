# dr-0002-papertrail: PaperTrail: A Claim-Evidence Interface for Grounding Provenance in LLM-based Scholarly Q&A

```yaml
id: dr-0002-papertrail
title: 'PaperTrail: A Claim-Evidence Interface for Grounding Provenance in LLM-based Scholarly Q&A'
authors:
- Martin-Boyle, Anna
- Leckey, Cara A. C.
- Brown, Martha C.
- Kaur, Harmanpreet
published: 2026/02/24
type: empirical-study
status: candidate
provenance:
  canonical_url: https://arxiv.org/abs/2602.21045
  doi:
  - 10.1145/3772318.3791101
  retrieved_at: '2026-09-06T00:17:11.537530+00:00'
  local_archive: External acquired corpus retained locally; resolve via artifact fingerprints, not a public
    repository path.
  sha256: 6e62d875f7c1c0f554eaecc773171fe8f1bbef54019eccc32076c77e762d2882
  source_version: 2602.21045v1
  artifact_status: archived
  license: Conflicting copyright scope
bibliographic_identity:
  acquisition_id: papertrail
  original_dr_name: PaperTrail
  original_dr_url: https://arxiv.org/abs/2602.21045
  acquisition_reported_title: 'PaperTrail: A Claim-Evidence Interface for Grounding Provenance in LLM-based
    Scholarly Q&A'
  acquisition_reported_authors:
  - Martin-Boyle, Anna
  - Leckey, Cara A. C.
  - Brown, Martha C.
  - Kaur, Harmanpreet
  identifiers:
    arxiv: '2602.21045'
    doi:
    - 10.1145/3772318.3791101
  repository: null
  organization_or_author_credit:
  - Martin-Boyle, Anna
  - Leckey, Cara A. C.
  - Brown, Martha C.
  - Kaur, Harmanpreet
reviewed_object:
  version: 2602.21045v1
  immutable_repository_commit: null
  specification_commit: null
  acquisition_primary_sha256: 6e62d875f7c1c0f554eaecc773171fe8f1bbef54019eccc32076c77e762d2882
  reviewed_representation_sha256:
  - 6e62d875f7c1c0f554eaecc773171fe8f1bbef54019eccc32076c77e762d2882
  repository_file_fingerprints: []
  historical_dr_exact_artifact_match: 'unresolved: DR reviewed bytes/version not supplied'
  intended_work_match: conceptual identity consistent with acquisition metadata and inspected primary
    surface
artifact_manifest:
- filename: landing-204447be93dcc4b4.html
  sha256: 204447be93dcc4b482bfda3c39d630cbf010efeffc29aaa14e124c5aea9124e8
  byte_size: 43717
  role: metadata
  retrieved_at_utc: '2026-09-06T00:17:09.782654+00:00'
  final_url: https://arxiv.org/abs/2602.21045
  mime_type: text/html
- filename: 2602.21045v1-6e62d875f7c1c0f5.pdf
  sha256: 6e62d875f7c1c0f554eaecc773171fe8f1bbef54019eccc32076c77e762d2882
  byte_size: 2045169
  role: primary
  retrieved_at_utc: '2026-09-06T00:17:11.537530+00:00'
  final_url: https://arxiv.org/pdf/2602.21045v1
  mime_type: application/pdf
redistribution:
  classification: unclear
  license: Conflicting copyright scope
  scope: No full redistribution clearance
  conditions: License pointers retained, not treated as a verified permission grant. Minimal locator anchors
    and original paraphrases only.
  terms_urls:
  - http://creativecommons.org/licenses/by/4.0/
  - https://info.arxiv.org/help/license/index.html
citation_correction: null
intake:
  identity: resolved at work level; version limits preserved
  artifact: all inventoried hash/size checks passed
  content:
    mode: targeted primary-material intake, not exhaustive review
    candidate_pages:
    - 1
    selected_repository_files: []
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
  checked_against_fingerprint: 6e62d875f7c1c0f554eaecc773171fe8f1bbef54019eccc32076c77e762d2882
  reviews: []
summary: PaperTrail's interface decomposes answers and source documents into claims and evidence and maps
  them to expose support, unsupported assertions, and omissions. In a within-subjects study with 26 researchers
  doing two scholarly editing tasks, the authors report lower trust with PaperTrail than a baseline but
  no corresponding behavioral change in continued reliance on generated edits.
method:
  sample: See linked candidate-specific scope; no local replication performed.
  design: targeted primary-material intake, not exhaustive review
  measures: No new empirical measurement beyond local artifact integrity and locator checks.
  important_limitations:
  - Representing a match does not by itself establish its correctness; the pipeline includes semantic
    extraction.
  - Bounded researcher/task sample; no claim that all provenance interfaces fail or that all forms of
    trust decreased equally.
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
- EVD-0041
- EVD-0042
notes:
- Acquisition lists CC BY 4.0, while PDF page 1 includes ACM permissions language. Redistribution scope
  unresolved; no full text committed.
- DR-0002 was a discovery pointer, not evidence authority. Historical DR-reviewed bytes were not supplied;
  identity resolution is not proof of exact version correspondence.
```
