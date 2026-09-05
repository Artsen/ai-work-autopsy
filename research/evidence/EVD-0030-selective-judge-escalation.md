# EVD-0030 — Calibrated abstention can route uncertain evaluations instead of trusting every judge output

```yaml
id: EVD-0030
source_id: jung-2024-trust-or-escalate
status: reviewed

type: experimental-result

title: "Selective evaluation achieved high human agreement while escalating uncertain cases"

locator:
  pages: [1, 2]
  section: "Abstract; Introduction"
  figure_or_table: "Figure 1 illustrates cascaded selective evaluation"

source_statement: >
  The paper calibrates when an LLM judge should be trusted versus abstain/escalate. On a ChatArena subset, its cascade
  achieves over 80% agreement with human preferences while evaluating 79.1% of samples without abstention; 88.1% of
  those covered samples are handled by cheaper Mistral-7B or GPT-3.5 judges rather than GPT-4.

what_was_measured_or_examined: >
  Human-agreement risk and coverage under confidence-calibrated selective evaluation, including cascades from weaker
  judges to stronger judges.

authors_interpretation: >
  Automated evaluation should treat uncertainty as a routing decision rather than forcing a verdict from every judge.

our_use: >
  Concrete evidence for verification-as-escalation: use cheap/automated review where calibrated confidence is adequate,
  and surface the uncertain remainder instead of pretending every item deserves the same review path.

scope:
  population_or_domain: "Pairwise preference evaluation, including summarization and chatbot-response comparison"
  task_or_setting: "LLM-as-a-judge with calibration and abstention"
  model_or_tool: "Mistral-7B, GPT-3.5, GPT-4 cascade among evaluated judges"
  time_context: "arXiv 2024"

caveats:
  - "Human agreement is the target, not objective truth."
  - "Calibration assumes the deployment distribution resembles the calibration data."
  - "Does not directly establish an escalation threshold for code or factual research."

does_not_show:
  - "That an AI judge is safe to use without calibration."
  - "That the remaining abstained cases should always be sent to a human rather than another verifier."

related_claims: []
tags: [VERIFY, escalation, abstention, calibration, cost]
```
