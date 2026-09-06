# dr-0002-ares-paper: ARES: An Automated Evaluation Framework for Retrieval-Augmented Generation Systems

```yaml
id: dr-0002-ares-paper
title: 'ARES: An Automated Evaluation Framework for Retrieval-Augmented Generation Systems'
authors:
- Jon Saad-Falcon
- Omar Khattab
- Christopher Potts
- Matei Zaharia
published: 2024/6
type: framework
status: candidate
provenance:
  canonical_url: https://aclanthology.org/2024.naacl-long.20/
  doi:
  - 10.18653/v1/2024.naacl-long.20
  retrieved_at: '2026-09-06T00:17:13.561753+00:00'
  local_archive: External acquired corpus retained locally; resolve via artifact fingerprints, not a public
    repository path.
  sha256: 5a585d88f7b63c06439a4ecb8fd3165615d637e2061f242bff3f6ec3a209bd34
  source_version: 2024.naacl-long.20
  artifact_status: archived
  license: Scope/terms not fully established from acquired material
bibliographic_identity:
  acquisition_id: ares-paper
  original_dr_name: ARES
  original_dr_url: https://aclanthology.org/2024.naacl-long.20/
  acquisition_reported_title: 'ARES: An Automated Evaluation Framework for Retrieval-Augmented Generation
    Systems'
  acquisition_reported_authors:
  - Jon Saad-Falcon
  - Omar Khattab
  - Christopher Potts
  - Matei Zaharia
  identifiers:
    acl: 2024.naacl-long.20
    doi:
    - 10.18653/v1/2024.naacl-long.20
  repository: null
  organization_or_author_credit:
  - Jon Saad-Falcon
  - Omar Khattab
  - Christopher Potts
  - Matei Zaharia
reviewed_object:
  version: 2024.naacl-long.20
  immutable_repository_commit: null
  specification_commit: null
  acquisition_primary_sha256: 5a585d88f7b63c06439a4ecb8fd3165615d637e2061f242bff3f6ec3a209bd34
  reviewed_representation_sha256:
  - 5a585d88f7b63c06439a4ecb8fd3165615d637e2061f242bff3f6ec3a209bd34
  repository_file_fingerprints: []
  historical_dr_exact_artifact_match: 'unresolved: DR reviewed bytes/version not supplied'
  intended_work_match: conceptual identity consistent with acquisition metadata and inspected primary
    surface
artifact_manifest:
- filename: landing-c0fd54b398d27227.html
  sha256: c0fd54b398d2722743bf213b86d6df77b8546e9564b48d719ccbd873cf088956
  byte_size: 42755
  role: metadata
  retrieved_at_utc: '2026-09-06T00:17:12.509227+00:00'
  final_url: https://aclanthology.org/2024.naacl-long.20/
  mime_type: text/html
- filename: 2024.naacl-long.20-5a585d88f7b63c06.pdf
  sha256: 5a585d88f7b63c06439a4ecb8fd3165615d637e2061f242bff3f6ec3a209bd34
  byte_size: 717417
  role: primary
  retrieved_at_utc: '2026-09-06T00:17:13.561753+00:00'
  final_url: https://aclanthology.org/2024.naacl-long.20.pdf
  mime_type: application/pdf
redistribution:
  classification: unclear
  license: Scope/terms not fully established from acquired material
  scope: No full redistribution clearance
  conditions: License pointers retained, not treated as a verified permission grant. Minimal locator anchors
    and original paraphrases only.
  terms_urls:
  - https://aclanthology.org/faq/copyright/
  - http://creativecommons.org/licenses/by/4.0/
  - https://creativecommons.org/licenses/by-nc-sa/3.0/
  - https://creativecommons.org/licenses/by/4.0/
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
  checked_against_fingerprint: 5a585d88f7b63c06439a4ecb8fd3165615d637e2061f242bff3f6ec3a209bd34
  reviews: []
summary: ARES evaluates context relevance, answer faithfulness and answer relevance using lightweight
  judges finetuned on synthetic training data. ARES incorporates a human-annotated sample through prediction-powered
  inference to mitigate judge prediction error and provide uncertainty estimates.
method:
  sample: See linked candidate-specific scope; no local replication performed.
  design: targeted primary-material intake, not exhaustive review
  measures: No new empirical measurement beyond local artifact integrity and locator checks.
  important_limitations:
  - The paper's evaluated datasets are English; judge adaptation and compute are additional requirements.
  - The annotation sample and target distribution still matter; this is not a guarantee of every individual
    judgment.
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
- EVD-0049
- EVD-0050
notes:
- DR-0002 was a discovery pointer, not evidence authority. Historical DR-reviewed bytes were not supplied;
  identity resolution is not proof of exact version correspondence.
```
