# EVD-0106 — Less-experienced developers adopted the coding assistant more and gained more in this study

```yaml
id: EVD-0106
source_id: cui-2026-high-skilled-work
status: reviewed
type: experimental-result
title: "Developer field experiments: less-experienced workers had higher adoption and larger productivity gains"

locator:
  pages: []
  section: "Published abstract; heterogeneity analysis"
  figure_or_table: ""

source_fingerprint: ""

source_statement: >
  The published study reports that less-experienced developers had higher adoption rates and greater productivity gains from
  the AI coding assistant than more-experienced developers in the analyzed field experiments.

what_was_measured_or_examined: >
  Adoption and heterogeneous productivity responses by developer experience within three company-run randomized-access
  experiments covering 4,867 developers.

authors_interpretation: >
  Experience level helps explain variation in adoption and measured productivity response in these coding-assistant settings.

our_use: >
  This is useful evidence for worker heterogeneity, but not for a universal novice-benefit law. Read alongside Otis et al.,
  where lower baseline performers did worse, it strengthens the project's narrower position that who benefits from AI depends
  on the task, workflow, and user's relationship to the assistance rather than on one stable experience gradient.

scope:
  population_or_domain: "Software developers across Microsoft, Accenture, and an anonymous Fortune 100 company"
  task_or_setting: "Company software-development work with randomized access to a coding assistant"
  model_or_tool: "AI-based coding assistant / code-completion tool"
  time_context: "Experiments preceding the February 2026 final publication"

caveats:
  - "Experience is one moderator in this specific study; it is not a universal proxy for skill, judgment, domain knowledge, or ability to use AI."
  - "Higher adoption and larger gains are related findings; this record does not claim that adoption fully mediates the experience effect."
  - "The paper's primary outcome is completed tasks and does not establish long-run learning or code-quality effects."
  - "The direction of worker heterogeneity differs from other real-world AI studies, including Otis et al.'s entrepreneurship experiment."

does_not_show:
  - "That novices always benefit more from AI."
  - "That experienced developers do not benefit."
  - "That experience causally determines adoption or treatment response independent of task and workplace context."
  - "That the same pattern applies to autonomous coding agents, unfamiliar repositories, or expert maintainers working in mature open-source codebases."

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
    criteria: "Moderator wording, adoption-versus-effect distinction, cross-domain comparison, and anti-universalization check."
    result: pass
    reviewed_at: "2026-09-06"

related_claims: []
tags: [software-development, experience, adoption, heterogeneity, coding-assistant]
```
