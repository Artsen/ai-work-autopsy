# CLM-0005 — AI effects are conditional, so deployment should be testable and revisable

```yaml
id: CLM-0005
claim: >
  AI should not be assumed to have uniform effects across tasks, workers, or workflows. In the reviewed evidence,
  outcomes differed across neighboring consulting tasks, worker experience levels in customer support, experienced
  software-development work, and alternative automation/assistance policies. These findings support treating AI
  deployment as a task-, worker-, and workflow-specific hypothesis that should be tested, measured, and revised rather
  than assuming benefits generalize automatically from another setting. They do not establish a universal allocation rule
  or show that the best allocation can always be identified in advance.
status: supported
scope: >
  Cross-study synthesis from the reviewed management-consulting, customer-support, experienced software-development,
  fact-checking, and professional-radiology evidence represented by EVD-0001 through EVD-0004 and EVD-0020 through
  EVD-0021. The empirical outcomes include productivity, speed, quality, correctness, diagnostic quality, and policy-level
  performance; they are not treated as one common outcome variable. This is not a claim that the same allocation rule
  applies across domains, that capability frontiers are easy to observe prospectively, or that worker experience is a
  universal moderator of AI value.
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
  - "Heterogeneous effects across tasks, workers, and allocation policies can support a common generalization warning without implying one latent variable or one universal allocation algorithm."
  - "A practitioner framework can make deployment/allocation an explicit hypothesis to test and revise even when the cited studies do not show that users can perfectly predict the best allocation before acting."

caveats:
  - "EVD-0001 and EVD-0002 come from the same Jagged Frontier study and should not be counted as independent replications."
  - "The outside-frontier result is one deliberately selected managerial task and the frontier moves with model capability."
  - "EVD-0003 involved only 16 highly experienced developers working in familiar mature repositories with early-2025 tools; it does not show AI slows developers generally or that experience caused the slowdown."
  - "EVD-0004 is one customer-support deployment and does not show novices always gain more from AI."
  - "EVD-0020 and EVD-0021 directly test allocation/assistance policies in structured fact-checking and radiology settings, not open-ended generative knowledge work."
  - "The packet demonstrates heterogeneous realized effects more directly than it demonstrates a generally reliable method for predicting the right allocation prospectively."
  - "`tested, measured, and revised` is the project's evidence-informed operating discipline, not a directly measured construct shared by all six studies."

what_would_change_our_mind:
  - "Strong cross-domain evidence that AI effects are sufficiently uniform across neighboring tasks, worker groups, and interaction policies that local testing and reassessment add little practical value."
  - "Evidence that simple blanket-use policies perform as well as or better than allocation-aware or locally evaluated policies across matched tasks without materially increasing error or cost."
  - "Evidence that making allocation explicit and revisable does not improve decisions beyond ordinary after-the-fact measurement or adds more overhead than value."

wording_risks:
  causal: false
  quantitative: false
  universalizing: false
  time_sensitive: true

synthesis_provenance:
  actor: mixed
  model: "GPT-5.6 Sol"
  run_id: "current ChatGPT project conversation; no stable exported run ID recorded"
  context_pack: "EVD-0001, EVD-0002, EVD-0003, EVD-0004, EVD-0020, EVD-0021; CLM-0002; REV-0007; EXP-0006 blind review"
  synthesized_at: "2026-09-05"

reviews:
  - actor: model
    model: "GPT-5.6 Sol"
    run_id: "current producing project conversation"
    blind_to_prior_reasoning: false
    criteria: "producer self-critique against heterogeneity, prospective allocation, task-fit circularity, duplication, and framework fit"
    result: revise
    reviewed_at: "2026-09-05"
  - actor: model
    model: "GPT-5.6 High reasoning"
    run_id: "EXP-0006 blind-01"
    blind_to_prior_reasoning: true
    criteria: "blind evidence audit of frozen CLM-0005 candidate, including prospective-allocation and operationality checks"
    result: revise
    reviewed_at: "2026-09-05"

used_in: []
last_reviewed: "2026-09-05"
notes:
  - "Fifth claim-synthesis pilot."
  - "The frozen candidate said `uniform productivity intervention`; blind review caught that the evidence also includes correctness, diagnostic quality, and allocation-policy outcomes. Final wording uses broader `effects`."
  - "Producer and blind critic converged that observed heterogeneity does not provide a universal prospective router. The final claim therefore makes deployment a testable/revisable hypothesis rather than implying that users can simply identify the correct allocation in advance."
  - "CLM-0002 remains distinct: it concerns direct assistance versus alternative arrangements; CLM-0005 concerns heterogeneous AI effects, cross-setting generalization, and empirical reassessment of deployment."
```

## What the evidence actually says

The packet does not support one scalar called `AI productivity`.

It contains several different outcome types:

- speed, throughput, and quality on selected consulting tasks (`EVD-0001`);
- correctness on a neighboring outside-frontier task (`EVD-0002`);
- measured completion time versus perceived speedup in experienced software work (`EVD-0003`);
- productivity heterogeneity by worker experience/skill in customer support (`EVD-0004`);
- policy-level performance across automation/delegation/disclosure strategies (`EVD-0020`);
- diagnostic quality and estimated case routing in radiology (`EVD-0021`).

The common empirical point is therefore **conditionality**, not one shared moderator or one universal allocation formula.

## What this adds beyond CLM-0002

`CLM-0002` establishes a narrower collaboration result:

> Routine direct human-AI assistance was not uniformly superior to alternative arrangements in the reviewed experiments.

`CLM-0005` asks a different question:

> If AI outcomes vary across neighboring tasks, worker groups, tools, and workflow policies, what should we infer about generalizing deployment decisions?

The answer supported here is deliberately limited:

> **Do not generalize a favorable AI result as though it were a property of AI in the abstract. Treat the deployment choice as a hypothesis whose value has to survive measurement in the actual task/workflow.**

That is not a universal router. It is a refusal to turn local success into blanket policy.

## Prospective allocation boundary

The reviewed evidence gives uneven support for ex-ante allocation.

- `EVD-0020` directly evaluates multiple allocation policies and experimentally validates them in a structured fact-checking setting.
- `EVD-0021` supports conditional routing under an estimated radiology environment.
- `EVD-0001`/`EVD-0002` make task fit consequential, but also expose the practical problem that capability-frontier location can be difficult to know.
- `EVD-0003` and `EVD-0004` mainly show realized heterogeneity rather than a general prospective targeting rule.

So the project policy is not:

> **Know the right allocation.**

It is:

> **Make the allocation explicit enough that it can be wrong, measured, and changed.**

That makes the principle operational instead of collapsing into `use AI where it helps`.

## Framework consequence

`CHOOSE` survives the evidence less as a one-time first step and more as a revisable allocation decision.

The emerging shape is something like:

> **allocate -> observe -> revise allocation**

That is an input to the forthcoming framework autopsy, not a framework rename yet.
