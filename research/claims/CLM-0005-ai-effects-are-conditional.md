# CLM-0005 — AI effects are conditional, so allocation is part of use

```yaml
id: CLM-0005
claim: >
  AI assistance should not be treated as a uniform productivity intervention. Across the reviewed evidence, effects varied
  with task fit, worker experience, and workflow/allocation: the same GPT-4 study found substantial gains on selected
  inside-frontier consulting tasks and worse correctness on an outside-frontier task; customer-support gains were much
  larger for novice/lower-skill workers than for the most experienced workers; experienced open-source developers were
  slower with AI in a real-task RCT despite expecting speedups; and fact-checking/radiology studies found selective
  automation or routing competitive with routine direct assistance in their settings. These results support treating the
  decision of when, where, and for whom to use AI as part of competent AI use rather than assuming that usefulness in one
  setting generalizes automatically to neighboring tasks, workers, or workflows.
status: proposed
scope: >
  Cross-study synthesis from the reviewed management-consulting, customer-support, experienced software-development,
  fact-checking, and professional-radiology evidence represented by EVD-0001 through EVD-0004 and EVD-0020 through
  EVD-0021. This is not a claim that the same allocation rule applies across domains, that capability frontiers are easy to
  observe prospectively, or that worker experience is a universal moderator of AI value.
confidence: medium

supporting_evidence:
  - EVD-0001
  - EVD-0002
  - EVD-0003
  - EVD-0004
  - EVD-0020
  - EVD-0021
supporting_sources: []
counterevidence: []
field_evidence: []

assumptions:
  - "Heterogeneous effects across tasks, workers, and allocation policies can support a common practitioner principle without implying one latent variable or one universal allocation algorithm."
  - "A competent-use framework can treat allocation as an explicit decision even when the cited studies do not show that users can perfectly predict the best allocation before acting."

caveats:
  - "EVD-0001 and EVD-0002 come from the same Jagged Frontier study and should not be counted as independent replications."
  - "The outside-frontier result is one deliberately selected managerial task and the frontier moves with model capability."
  - "EVD-0003 involved only 16 highly experienced developers working in familiar mature repositories with early-2025 tools; it does not show AI slows developers generally."
  - "EVD-0004 is one customer-support deployment and does not show novices always gain more from AI."
  - "EVD-0020 and EVD-0021 directly test allocation/assistance policies in structured fact-checking and radiology settings, not open-ended generative knowledge work."
  - "The packet demonstrates heterogeneity more directly than it demonstrates a generally reliable method for predicting the right allocation prospectively."
  - "`competent AI use` is a practitioner synthesis, not an experimentally measured construct."

what_would_change_our_mind:
  - "Strong cross-domain evidence that AI effects are sufficiently uniform across neighboring tasks, worker experience levels, and interaction policies that explicit allocation decisions add little value."
  - "Evidence that simple blanket-use policies perform as well as or better than allocation-aware policies across matched tasks without materially increasing error or cost."
  - "Evidence that allocation is too difficult to predict prospectively for the principle to improve decisions beyond measuring outcomes after the fact."

wording_risks:
  causal: false
  quantitative: false
  universalizing: true
  time_sensitive: true

synthesis_provenance:
  actor: mixed
  model: "GPT-5.6 Sol"
  run_id: "current ChatGPT project conversation; no stable exported run ID recorded"
  context_pack: "EVD-0001, EVD-0002, EVD-0003, EVD-0004, EVD-0020, EVD-0021; CLM-0002; current CHOOSE hypothesis"
  synthesized_at: "2026-09-05"

reviews: []
used_in: []
last_reviewed: "2026-09-05"
notes:
  - "Fifth claim-synthesis pilot."
  - "This claim deliberately tests whether CHOOSE/task allocation is genuinely supported by heterogeneous effects or whether the project is converting post-hoc variation into a vague `choose wisely` slogan."
  - "CLM-0002 already establishes that routine direct assistance was not uniformly superior in three reviewed experiments. CLM-0005 must earn a broader allocation principle without merely duplicating CLM-0002."
```

## Why this claim matters

A huge amount of AI advice begins **after** the important decision has already been made:

> We are using AI. Now how should we prompt it?

The evidence makes that starting point look suspicious.

In the reviewed studies, AI's measured value changes across:

- neighboring tasks in the same professional experiment;
- worker experience levels;
- familiar software-development work;
- automation versus direct assistance policies;
- human-only, AI-only, and assisted diagnostic allocations.

The tempting synthesis is:

> **Task allocation is part of the intelligence of the workflow.**

But the dangerous version is merely hindsight:

> AI worked there and failed here, therefore competent users should magically know the frontier in advance.

The review phase needs to separate evidence for **heterogeneous effects** from evidence that we possess a reliable **prospective allocation method**.
