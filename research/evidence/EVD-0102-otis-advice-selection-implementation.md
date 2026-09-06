# EVD-0102 — Uneven outcomes were linked to which AI advice entrepreneurs selected and implemented

```yaml
id: EVD-0102
source_id: otis-2026-uneven-entrepreneurial-performance
status: reviewed
type: observational-result
title: "Kenyan entrepreneurs: heterogeneity linked to advice selection and implementation"

locator:
  pages: []
  section: "Published abstract; Unpacking mechanisms"
  figure_or_table: ""

source_fingerprint: ""

source_statement: >
  In the final published/revised account, the authors report that the differential performance effect does not appear to be
  explained by differences in the questions entrepreneurs asked or the advice the AI supplied. Instead, the observed pattern
  is associated with which pieces of AI advice entrepreneurs selected and implemented.

what_was_measured_or_examined: >
  Post-treatment interaction/advice records and business-change behavior used to investigate why randomized AI access had
  different effects across baseline-performance groups.

authors_interpretation: >
  Human selection and implementation of AI advice are important parts of the pathway from model access to real-world business
  outcomes.

our_use: >
  This helps separate model capability from workflow use. Giving two people access to the same AI is not the same intervention
  if they differ in which recommendations they trust, select, adapt, and act on. It provides a concrete mechanism candidate for
  why worker-level heterogeneity can reverse across settings.

scope:
  population_or_domain: "Kenyan entrepreneurs participating in the randomized field experiment"
  task_or_setting: "Open-ended business advice and subsequent implementation choices"
  model_or_tool: "GPT-4-powered AI business assistant"
  time_context: "Field experiment conducted in 2023; final Management Science publication 2026"

caveats:
  - "This mechanism analysis is not a separately randomized intervention on advice selection or implementation."
  - "The source's language is appropriately cautious (`does not appear` / associated explanation), so this record does not promote the mechanism to a universal causal law."
  - "Earlier versions of the working paper emphasized task/question difficulty differently; the final published/revised version shifts the explanation toward advice selection and implementation."
  - "Selection and implementation behavior may itself reflect unmeasured differences correlated with baseline business performance."

does_not_show:
  - "That advice selection/implementation is the sole cause of the heterogeneous treatment effect."
  - "That low performers necessarily make worse AI-use choices in other domains."
  - "That better prompting alone would remove the observed performance gap."
  - "That model outputs were identical in every substantive respect across entrepreneurs."

extraction:
  actor: model
  model: "GPT-5.6 Sol"
  run_id: "issue-24-chatgpt-source-intake-20260906"
  source_fingerprint: ""
  extracted_at: "2026-09-06"

reviews:
  - actor: model
    model: "GPT-5.6 Sol"
    run_id: "issue-24-chatgpt-source-intake-20260906"
    blind_to_prior_reasoning: false
    source_fingerprint: ""
    criteria: "Mechanism language, observational-versus-randomized distinction, version consistency, and anti-causal-overreach check."
    result: pass
    reviewed_at: "2026-09-06"

related_claims: []
tags: [implementation, judgment, advice-selection, entrepreneurship, heterogeneity, workflow]
```
