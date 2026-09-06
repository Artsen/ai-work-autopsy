# dr-0002-ragchecker-paper: RAGChecker: A Fine-grained Framework for Diagnosing Retrieval-Augmented Generation

```yaml
id: dr-0002-ragchecker-paper
title: 'RAGChecker: A Fine-grained Framework for Diagnosing Retrieval-Augmented Generation'
authors:
- Ru, Dongyu
- Qiu, Lin
- Hu, Xiangkun
- Zhang, Tianhang
- Shi, Peng
- Chang, Shuaichen
- Jiayang, Cheng
- Wang, Cunxiang
- Sun, Shichao
- Li, Huanyu
- Zhang, Zizhao
- Wang, Binjie
- Jiang, Jiarong
- He, Tong
- Wang, Zhiguo
- Liu, Pengfei
- Zhang, Yue
- Zhang, Zheng
published: 2024/08/15
type: framework
status: candidate
provenance:
  canonical_url: https://arxiv.org/abs/2408.08067
  doi: []
  retrieved_at: '2026-09-06T00:17:14.333298+00:00'
  local_archive: External acquired corpus retained locally; resolve via artifact fingerprints, not a public
    repository path.
  sha256: 1034bf8f0b909895540e093f2d42d6d81f1dfae51711fcf1b0379dc834c084c2
  source_version: 2408.08067v2
  artifact_status: archived
  license: CC-BY-4.0
bibliographic_identity:
  acquisition_id: ragchecker-paper
  original_dr_name: RAGChecker
  original_dr_url: https://arxiv.org/abs/2408.08067
  acquisition_reported_title: 'RAGChecker: A Fine-grained Framework for Diagnosing Retrieval-Augmented
    Generation'
  acquisition_reported_authors:
  - Ru, Dongyu
  - Qiu, Lin
  - Hu, Xiangkun
  - Zhang, Tianhang
  - Shi, Peng
  - Chang, Shuaichen
  - Jiayang, Cheng
  - Wang, Cunxiang
  - Sun, Shichao
  - Li, Huanyu
  - Zhang, Zizhao
  - Wang, Binjie
  - Jiang, Jiarong
  - He, Tong
  - Wang, Zhiguo
  - Liu, Pengfei
  - Zhang, Yue
  - Zhang, Zheng
  identifiers:
    arxiv: '2408.08067'
    doi: []
  repository: null
  organization_or_author_credit:
  - Ru, Dongyu
  - Qiu, Lin
  - Hu, Xiangkun
  - Zhang, Tianhang
  - Shi, Peng
  - Chang, Shuaichen
  - Jiayang, Cheng
  - Wang, Cunxiang
  - Sun, Shichao
  - Li, Huanyu
  - Zhang, Zizhao
  - Wang, Binjie
  - Jiang, Jiarong
  - He, Tong
  - Wang, Zhiguo
  - Liu, Pengfei
  - Zhang, Yue
  - Zhang, Zheng
reviewed_object:
  version: 2408.08067v2
  immutable_repository_commit: null
  specification_commit: null
  acquisition_primary_sha256: 1034bf8f0b909895540e093f2d42d6d81f1dfae51711fcf1b0379dc834c084c2
  reviewed_representation_sha256:
  - 1034bf8f0b909895540e093f2d42d6d81f1dfae51711fcf1b0379dc834c084c2
  repository_file_fingerprints: []
  historical_dr_exact_artifact_match: 'unresolved: DR reviewed bytes/version not supplied'
  intended_work_match: conceptual identity consistent with acquisition metadata and inspected primary
    surface
artifact_manifest:
- filename: landing-40d6cd73b1dff9be.html
  sha256: 40d6cd73b1dff9be61086c4256152328934ccfde85c90237595d6df8a2f70c3e
  byte_size: 43555
  role: metadata
  retrieved_at_utc: '2026-09-06T00:17:13.122452+00:00'
  final_url: https://arxiv.org/abs/2408.08067
  mime_type: text/html
- filename: 2408.08067v2-1034bf8f0b909895.pdf
  sha256: 1034bf8f0b909895540e093f2d42d6d81f1dfae51711fcf1b0379dc834c084c2
  byte_size: 2553412
  role: primary
  retrieved_at_utc: '2026-09-06T00:17:14.333298+00:00'
  final_url: https://arxiv.org/pdf/2408.08067v2
  mime_type: application/pdf
redistribution:
  classification: redistribution_confirmed
  license: CC-BY-4.0
  scope: Exact primary artifact under its explicit license declaration; third-party exclusions still apply
  conditions: Retain attribution, license link and change notice; honor share-alike where applicable.
    No full text is committed in this intake.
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
    - 22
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
  checked_against_fingerprint: 1034bf8f0b909895540e093f2d42d6d81f1dfae51711fcf1b0379dc834c084c2
  reviews: []
summary: RAGChecker proposes a suite of fine-grained metrics intended to diagnose both retrieval and generation
  modules rather than only whole-response quality. The limitations section states that its metrics do
  not distinguish RefChecker's Neutral and Contradiction outcomes when evaluating generated responses.
method:
  sample: See linked candidate-specific scope; no local replication performed.
  design: targeted primary-material intake, not exhaustive review
  measures: No new empirical measurement beyond local artifact integrity and locator checks.
  important_limitations:
  - Benchmark correlations do not establish accuracy on this project's research claims.
  - This is a limitation of the described metric design, not proof that all RAG evaluation frameworks
    conflate those states.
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
- EVD-0051
- EVD-0052
notes:
- Author name is rendered Cheng Jiayang on the acquired PDF page 1 and Jiayang, Cheng in acquisition metadata;
  companion repository citation says Jiayang Cheng. Preserve this unresolved name-order discrepancy.
- DR-0002 was a discovery pointer, not evidence authority. Historical DR-reviewed bytes were not supplied;
  identity resolution is not proof of exact version correspondence.
```
