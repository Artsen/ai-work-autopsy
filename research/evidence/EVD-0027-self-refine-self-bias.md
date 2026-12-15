# EVD-0027 — Self-refinement can amplify a model's bias toward its own output

```yaml
id: EVD-0027
source_id: xu-2024-pride-prejudice
status: reviewed

type: experimental-result

title: "LLMs systematically favored their own generations during self-refinement"

locator:
  pages: [15474, 15475]
  section: "Abstract; Introduction"
  figure_or_table: "Downstream/external-feedback experiments appear later in the paper"

source_statement: >
  The study tested six LLMs across four languages and three tasks. Models tended to favor their own outputs.
  Repeated self-refinement could improve fluency while increasing this preference without a corresponding gain
  in task performance. More accurate external feedback could reduce bias and improve results.

what_was_measured_or_examined: >
  Model evaluations of self-generated versus other-generated text and the effects of iterative self-feedback on translation,
  constrained generation, and mathematical reasoning.

authors_interpretation: >
  Models can improve their own assessment scores without improving the underlying answer.

our_use: >
  For a second review, identify what new evidence the reviewer can use or which additional errors it can detect.

scope:
  population_or_domain: "Six LLMs across four languages and three tasks"
  task_or_setting: "Self-evaluation and iterative self-refinement"
  model_or_tool: "GPT-4, GPT-3.5-Turbo, Gemini, LLaMA2, Mixtral, DeepSeek"
  time_context: "ACL 2024"

caveats:
  - "The count describes the six models tested. It does not establish six independent model families."
  - "Does not imply self-review is always harmful."
  - "Accurate external feedback in the experiment is stronger than merely using another arbitrary model."

does_not_show:
  - "That a fresh same-model session is independent."
  - "That cross-family review necessarily fixes self-bias."

related_claims: []
tags: [VERIFY, self-review, bias, critique]
```
