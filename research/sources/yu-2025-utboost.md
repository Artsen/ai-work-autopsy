# Source — UTBoost

```yaml
id: yu-2025-utboost
title: "UTBoost: Rigorous Evaluation of Coding Agents on SWE-Bench"
authors:
  - Boxi Yu
  - Yuxuan Zhu
  - Pinjia He
  - Daniel Kang
published: "2025"
type: empirical-study
status: canonical

provenance:
  canonical_url: "https://aclanthology.org/2025.acl-long.189/"
  doi: "10.18653/v1/2025.acl-long.189"
  retrieved_at: "2026-09-05"
  local_archive: "Working-chat attachment: 2025.acl-long.189.pdf"
  sha256: ""
  license: "CC BY 4.0 via ACL Anthology"

summary: >
  Audits the executable test oracles used by SWE-Bench and introduces an LLM-driven test augmentation pipeline.
  The authors found both insufficient test coverage and errors in the parser that read the test logs.
  They re-evaluated patches with both changes in place and recalculated the leaderboard rankings.

method:
  sample: "SWE-Bench task instances and generated patches; 36 instances identified with insufficient tests"
  design: "Benchmark audit with additional tests, intramorphic testing and a revised log parser"
  measures: "Patch pass/fail status under augmented tests, leaderboard impacts, parser/test coverage failures"
  important_limitations:
    - "Software benchmark setting; not a general study of verification in all knowledge work"
    - "Augmented tests and gold-patch equivalence remain an engineered oracle rather than a proof of full production correctness"
    - "Passing stronger tests still cannot certify properties the tests do not specify"

claims_supported: []
claims_weakened: []
useful_quotes: []

what_it_establishes:
  - "An executable deterministic test suite can systematically misclassify incorrect AI-generated artifacts when the oracle is incomplete."
  - "The combined re-evaluation identified 345 incorrect passes across Lite (176) and Verified (169)."
what_it_does_not_establish:
  - "That missing test coverage alone explains all 345 incorrect passes."
  - "That deterministic verification is weak or should be deprioritized."
  - "That UTBoost's augmented tests completely specify production correctness."

used_in: []
notes:
  - "This source is a direct reason to distinguish objective verification from valid/complete verification."
```
