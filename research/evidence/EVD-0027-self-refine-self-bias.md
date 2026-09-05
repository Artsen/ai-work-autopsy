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
  Across six model families and several tasks/languages, the authors find persistent self-bias: LLMs favor their own
  generations during evaluation. Self-refinement can improve fluency and understandability while further amplifying
  that bias instead of improving the task target. More accurate external feedback reduces bias and can improve downstream performance.

what_was_measured_or_examined: >
  Model evaluations of self-generated versus other-generated text and the effects of iterative self-feedback on translation,
  constrained generation, and mathematical reasoning.

authors_interpretation: >
  Self-feedback is not a neutral evaluator; models can optimize toward their own biased assessment unless supplied with
  a better external signal.

our_use: >
  Strong reason not to equate "ask the producing model to check itself" with independent verification. The second pass
  needs a different source of evidence or failure sensitivity, not merely another reassuring monologue.

scope:
  population_or_domain: "Six LLM families across bounded NLP/reasoning tasks"
  task_or_setting: "Self-evaluation and iterative self-refinement"
  model_or_tool: "GPT-4, GPT-3.5, Gemini, LLaMA2, Mixtral, DeepSeek"
  time_context: "ACL 2024"

caveats:
  - "Does not imply self-review is always harmful."
  - "Accurate external feedback in the experiment is stronger than merely using another arbitrary model."

does_not_show:
  - "That a fresh same-model session is independent."
  - "That cross-family review necessarily fixes self-bias."

related_claims: []
tags: [VERIFY, self-review, bias, critique]
```
