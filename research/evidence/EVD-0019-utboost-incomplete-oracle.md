# EVD-0019 — Gaps in test coverage and log parsing can let faulty patches pass

```yaml
id: EVD-0019
source_id: yu-2025-utboost
status: reviewed

type: experimental-result

title: "UTBoost found 345 incorrect passes after adding tests and improving log parsing"

locator:
  pages: [3762, 3767, 3768, 3769]
  section: "Abstract and sections 4.2–4.4"
  figure_or_table: "Separate test and parser analyses, then the combined leaderboard evaluation in section 4.4"

source_statement: >
  The authors found inadequate test coverage in 36 SWE-Bench task instances. They also found errors in the
  parser that interpreted test logs. With both changes in place, 176 patch results in Lite and 169 in Verified
  switched from pass to fail, for 345 incorrect passes across the two evaluations. Rankings changed for 18
  of 44 Lite entries (40.9%) and 11 of 45 Verified entries (24.4%).

what_was_measured_or_examined: >
  The study examined test coverage, log interpretation, patch outcomes and leaderboard rankings. The authors
  evaluated extra issue-specific tests and a revised parser separately, then used them together.

authors_interpretation: >
  Both the scope of the tests and the way the benchmark reads their output affect its assessment of a patch.

our_use: >
  Check whether the suite tests the property the decision depends on and whether the reporting path reads
  its result correctly. A repeatable outcome can conceal a failure at either step.

scope:
  population_or_domain: "AI coding agents evaluated on SWE-Bench Python software-engineering tasks"
  task_or_setting: "Generated patches tested against issue-specific executable test suites"
  model_or_tool: "UTGenerator/UTBoost plus SWE-Bench agent patches"
  time_context: "Published ACL 2025"

caveats:
  - "The 345 combines both corrections. The separate mechanism counts overlap and cannot be added."
  - "Augmented tests still do not constitute proof of every production property or hidden requirement."
  - "Software supplies unusually machine-checkable outputs; generalization to prose/research is conceptual, not direct."

does_not_show:
  - "That deterministic verification is inferior to AI or human review."
  - "That a passing UTBoost evaluation guarantees production correctness."

related_claims: []
tags: [VERIFY, testing, oracle, software, deterministic-checks]
```
