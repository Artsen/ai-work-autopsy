# EVD-0029 — Debate can improve weak oversight under controlled information asymmetry

```yaml
id: EVD-0029
source_id: khan-2024-debate
status: reviewed

type: experimental-result

title: "Adversarial debate improved non-expert judge accuracy when debaters had access to hidden evidence"

locator:
  pages: [1, 2]
  section: "Abstract; Introduction"
  figure_or_table: "Figure 1 summarizes judge accuracy by oversight protocol"

source_statement: >
  On QuALITY comprehension tasks, expert LLM debaters could access the source text while non-expert judges could not.
  Debate raised non-expert human judge accuracy to 88% from a 60% naive baseline and LLM judge accuracy to 76% from
  48%; consultancy reached 78% and 54% respectively. More persuasive debaters improved truth identification under debate.

what_was_measured_or_examined: >
  Human and LLM judge accuracy when stronger/expert models present evidence through naive, consultancy, debate, and
  interactive-debate protocols under deliberately asymmetric access to the underlying text.

authors_interpretation: >
  Adversarial competition can expose useful evidence to a weaker overseer and may support scalable oversight when the
  judge cannot independently solve the task.

our_use: >
  Positive evidence for adversarial review—but only when the competing agents actually expose distinct evidence. It is
  a useful boundary condition against interpreting EVD-0022 as "debate is bullshit."

scope:
  population_or_domain: "Reading comprehension with human and LLM judges"
  task_or_setting: "Controlled asymmetric access to source evidence"
  model_or_tool: "Expert LLM debaters; weaker LLM/human judges"
  time_context: "ICML 2024"

caveats:
  - "The setting deliberately guarantees that debaters possess evidence unavailable to the judge."
  - "Does not test shared hallucinations or a common bad premise."
  - "Debate adds inference and oversight cost."

does_not_show:
  - "That adversarial debate should be the default review protocol."
  - "That debate helps when both models are grounded in the same contaminated context."

related_claims: []
tags: [VERIFY, adversarial-review, debate, oversight]
```
