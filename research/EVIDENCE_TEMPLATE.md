# Evidence Record Template

```yaml
id: EVD-0001
source_id: author-year-short-slug
status: extracted | reviewed | disputed | superseded

type: experimental-result | survey-result | observational-result | synthesis | framework | limitation | vendor-claim | other

title: "Short human-readable label"

locator:
  pages: []
  section: ""
  figure_or_table: ""

source_statement: >
  A tight paraphrase of what the source reports. Keep this inside the source's actual scope.

what_was_measured_or_examined: >
  What the study/report actually observed, tested, surveyed, synthesized, or proposed.

authors_interpretation: >
  How the authors interpret the result, if materially different from the observation itself.

our_use: >
  Why this evidence might matter to AI Work Autopsy. This is interpretation, not source fact.

scope:
  population_or_domain: ""
  task_or_setting: ""
  model_or_tool: ""
  time_context: ""

caveats: []

does_not_show: []

related_claims: []
tags: []
```

## Rules

One EVD record should normally contain one independently useful result, limitation, or framework element.

Keep these layers separate:

1. **source_statement** — what the source reports;
2. **what_was_measured_or_examined** — what actually generated that statement;
3. **authors_interpretation** — what the authors think it means;
4. **our_use** — why we care.

Do not make an EVD record broader than its source. Do not silently convert correlation into causation, self-report into objective behavior, one occupation into all knowledge work, or one model generation into AI forever.

If a claim needs multiple evidence records to be defensible, good. That is the point.
