# EVD-0010 — More context is not automatically better context

```yaml
id: EVD-0010
source_id: liu-2024-lost-in-middle
status: reviewed
type: experimental-result
title: "Long-context performance varied sharply with the position of relevant information"

locator:
  pages: [1, 2, 3]
  section: "Abstract; Introduction"
  figure_or_table: "Figure 1"

source_statement: >
  Across multi-document question answering and key-value retrieval experiments, model performance
  often followed a U-shaped pattern: relevant information placed near the beginning or end of long
  contexts was used more effectively than the same information placed in the middle. In the open-domain
  QA case study, adding substantially more retrieved documents produced only marginal gains after performance saturated.

what_was_measured_or_examined: >
  Controlled changes to context length and the position of answer-bearing information, including a
  multi-document QA setup based on 2,655 NaturalQuestions-Open queries and a synthetic retrieval task.

authors_interpretation: >
  Context-window capacity should not be confused with robust use of everything inside that window.
  Longer inputs create a tradeoff between supplying more potentially useful information and increasing
  the amount of material the model must reason over.

our_use: >
  Supports aggressive context curation and the context-pack architecture. "It fits" is not evidence that
  dumping it all into the prompt is good information architecture.

scope:
  population_or_domain: "language-model long-context evaluation"
  task_or_setting: "multi-document QA, key-value retrieval, and open-domain QA"
  model_or_tool: "models evaluated included GPT-3.5-Turbo and Claude 1.3 among others"
  time_context: "published 2024; model generation is older than current frontier systems"

caveats:
  - "The exact magnitude and shape of the effect may differ in newer models."
  - "Controlled retrieval tasks are not identical to long-running conversational work."

does_not_show:
  - "That long context is useless."
  - "That every modern model necessarily has the same positional weakness."

related_claims: []
tags: [context, retrieval, context-window, grounding, ground]
```
