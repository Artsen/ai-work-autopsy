# dr-0002-factscore-paper: FActScore: Fine-grained Atomic Evaluation of Factual Precision in Long Form Text Generation

```yaml
id: dr-0002-factscore-paper
title: 'FActScore: Fine-grained Atomic Evaluation of Factual Precision in Long Form Text Generation'
authors:
- Min, Sewon
- Krishna, Kalpesh
- Lyu, Xinxi
- Lewis, Mike
- Yih, Wen-tau
- Koh, Pang Wei
- Iyyer, Mohit
- Zettlemoyer, Luke
- Hajishirzi, Hannaneh
published: 2023/05/23
type: framework
status: candidate
provenance:
  canonical_url: https://arxiv.org/abs/2305.14251
  doi: []
  retrieved_at: '2026-09-06T00:17:12.098581+00:00'
  local_archive: External acquired corpus retained locally; resolve via artifact fingerprints, not a public
    repository path.
  sha256: 88f7542131228f320829a67678f5dec2b069a72acf3852b3e563f0c1d03fc8ff
  source_version: 2305.14251v2
  artifact_status: archived
  license: arXiv nonexclusive distribution license; no general republication grant established
bibliographic_identity:
  acquisition_id: factscore-paper
  original_dr_name: FActScore
  original_dr_url: https://arxiv.org/abs/2305.14251
  acquisition_reported_title: 'FActScore: Fine-grained Atomic Evaluation of Factual Precision in Long
    Form Text Generation'
  acquisition_reported_authors:
  - Min, Sewon
  - Krishna, Kalpesh
  - Lyu, Xinxi
  - Lewis, Mike
  - Yih, Wen-tau
  - Koh, Pang Wei
  - Iyyer, Mohit
  - Zettlemoyer, Luke
  - Hajishirzi, Hannaneh
  identifiers:
    arxiv: '2305.14251'
    doi: []
  repository: null
  organization_or_author_credit:
  - Min, Sewon
  - Krishna, Kalpesh
  - Lyu, Xinxi
  - Lewis, Mike
  - Yih, Wen-tau
  - Koh, Pang Wei
  - Iyyer, Mohit
  - Zettlemoyer, Luke
  - Hajishirzi, Hannaneh
reviewed_object:
  version: 2305.14251v2
  immutable_repository_commit: null
  specification_commit: null
  acquisition_primary_sha256: 88f7542131228f320829a67678f5dec2b069a72acf3852b3e563f0c1d03fc8ff
  reviewed_representation_sha256:
  - 88f7542131228f320829a67678f5dec2b069a72acf3852b3e563f0c1d03fc8ff
  repository_file_fingerprints: []
  historical_dr_exact_artifact_match: 'unresolved: DR reviewed bytes/version not supplied'
  intended_work_match: conceptual identity consistent with acquisition metadata and inspected primary
    surface
artifact_manifest:
- filename: landing-33e20f090ca265fb.html
  sha256: 33e20f090ca265fb3bbbcaa20b073c4c566c0684e7838340a66765c2429465b0
  byte_size: 43712
  role: metadata
  retrieved_at_utc: '2026-09-06T00:17:10.821926+00:00'
  final_url: https://arxiv.org/abs/2305.14251
  mime_type: text/html
- filename: 2305.14251v2-88f7542131228f32.pdf
  sha256: 88f7542131228f320829a67678f5dec2b069a72acf3852b3e563f0c1d03fc8ff
  byte_size: 2511276
  role: primary
  retrieved_at_utc: '2026-09-06T00:17:12.098581+00:00'
  final_url: https://arxiv.org/pdf/2305.14251v2
  mime_type: application/pdf
redistribution:
  classification: limited_excerpt_only
  license: arXiv nonexclusive distribution license; no general republication grant established
  scope: Conservative intake policy, not a claim that arXiv grants general excerpt rights
  conditions: Only minimal attributed locator anchors and original paraphrases; full text remains local.
  terms_urls:
  - http://arxiv.org/licenses/nonexclusive-distrib/1.0/
  - https://info.arxiv.org/help/license/index.html
citation_correction: null
intake:
  identity: resolved at work level; version limits preserved
  artifact: all inventoried hash/size checks passed
  content:
    mode: targeted primary-material intake, not exhaustive review
    candidate_pages:
    - 1
    - 9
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
  checked_against_fingerprint: 88f7542131228f320829a67678f5dec2b069a72acf3852b3e563f0c1d03fc8ff
  reviews: []
summary: FActScore decomposes generated text into atomic facts and computes the fraction supported by
  a designated knowledge source. The limitations section identifies people biographies and Wikipedia as
  the main experimental setting; broader-domain applicability is not established by that main evaluation.
method:
  sample: See linked candidate-specific scope; no local replication performed.
  design: targeted primary-material intake, not exhaustive review
  measures: No new empirical measurement beyond local artifact integrity and locator checks.
  important_limitations:
  - The main experiments concern biographies and Wikipedia; precision is not recall or universal truth.
  - Does not imply the method cannot transfer; it limits what the reported experiments directly establish.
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
- EVD-0045
- EVD-0046
notes:
- DR-0002 was a discovery pointer, not evidence authority. Historical DR-reviewed bytes were not supplied;
  identity resolution is not proof of exact version correspondence.
```
