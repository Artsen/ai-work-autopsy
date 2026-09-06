# EVD-0117 — Human-AI augmentation did not imply human-AI synergy

```yaml
id: EVD-0117
source_id: vaccaro-2024-human-ai-synergy-meta-analysis
status: reviewed
type: meta-analytic-result
title: "Combinations beat humans alone on average but not the better standalone performer"

locator:
  pages: []
  section: "Abstract; Overall levels of human-AI synergy"
  figure_or_table: "Figure 1"

source_fingerprint: ""

source_statement: >
  Across 370 effect sizes from 106 experiments, human-AI systems significantly outperformed humans alone on average
  (human augmentation, pooled Hedges' g=0.64, 95% CI 0.53 to 0.74), but significantly underperformed the better of the
  human-alone or AI-alone baselines (human-AI synergy, pooled g=-0.23, 95% CI -0.39 to -0.07).

what_was_measured_or_examined: >
  A preregistered meta-analysis comparing combined human-AI performance both with humans alone and with the stronger of
  human-alone or AI-alone performance across experiments that reported all three configurations.

authors_interpretation: >
  Helping humans perform better is not the same as creating a combined system that outperforms the best available standalone
  actor; human-AI systems should be evaluated against both notions when synergy is the intended goal.

our_use: >
  Directly supports distinguishing augmentation from optimal allocation. A human can improve with AI while the resulting
  human-AI configuration is still worse than simply assigning the task to the stronger standalone performer.

scope:
  population_or_domain: "Cross-domain human-AI experiments meeting the review's three-configuration inclusion rule"
  task_or_setting: "Experimental task performance across studies published 2020 through June 2023"
  model_or_tool: "Multiple AI systems; not restricted to generative AI"
  time_context: "Nature Human Behaviour meta-analysis published 2024"

caveats:
  - "The review combines heterogeneous tasks, systems, populations, and metrics."
  - "The included literature window ends in June 2023."
  - "The result is not limited to generative AI."
  - "A negative average synergy effect does not mean every human-AI combination underperformed."

does_not_show:
  - "That humans should generally be removed from AI-supported workflows."
  - "That augmentation has no value when automation is infeasible or undesirable."
  - "That human-AI synergy cannot be achieved with better allocation or interface design."
  - "That the pooled estimate applies unchanged to current frontier models."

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
    criteria: "Synergy-versus-augmentation baseline definition, pooled-effect accuracy, heterogeneity, time-window, and allocation overreach."
    result: pass
    reviewed_at: "2026-09-06"

related_claims: []
tags: [allocation, augmentation, synergy, meta-analysis, human-ai]
```
