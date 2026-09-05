# EVD-0019 — Deterministic tests can certify bad patches when the oracle is incomplete

```yaml
id: EVD-0019
source_id: yu-2025-utboost
status: reviewed

type: experimental-result

title: "SWE-Bench tests incorrectly passed hundreds of erroneous patches"

locator:
  pages: [3762]
  section: "Abstract; Introduction"
  figure_or_table: "Headline audit result; detailed task/leaderboard tables later in paper"

source_statement: >
  UTBoost reports 36 SWE-Bench task instances with insufficient test cases and 345 erroneous generated patches
  that the original benchmark had incorrectly labeled as passing. Correcting these errors affected 40.9% of
  SWE-Bench Lite and 24.4% of SWE-Bench Verified leaderboard entries and changed 18 and 11 rankings respectively.

what_was_measured_or_examined: >
  The authors audited SWE-Bench test adequacy, generated additional tests, and re-evaluated agent-generated patches
  against stronger issue-related test oracles.

authors_interpretation: >
  The manually written tests used by SWE-Bench can be too narrow to reliably establish that an agent patch actually
  resolves the underlying issue; stronger test augmentation improves benchmark rigor.

our_use: >
  Directly falsifies the lazy version of our verification rule. "Deterministic" is not synonymous with "valid." A test
  can give a repeatable yes/no answer to an incomplete specification. Verification should prefer objective checks when
  the oracle actually covers the property we care about, while treating oracle adequacy as its own problem.

scope:
  population_or_domain: "AI coding agents evaluated on SWE-Bench Python software-engineering tasks"
  task_or_setting: "Generated patches tested against issue-specific executable test suites"
  model_or_tool: "UTGenerator/UTBoost plus SWE-Bench agent patches"
  time_context: "Published ACL 2025"

caveats:
  - "Augmented tests still do not constitute proof of every production property or hidden requirement."
  - "Software supplies unusually machine-checkable outputs; generalization to prose/research is conceptual, not direct."

does_not_show:
  - "That deterministic verification is inferior to AI or human review."
  - "That a passing UTBoost evaluation guarantees production correctness."

related_claims: []
tags: [VERIFY, testing, oracle, software, deterministic-checks]
```
