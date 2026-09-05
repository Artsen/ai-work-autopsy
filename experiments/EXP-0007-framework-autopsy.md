# EXP-0007 — Blind autopsy of the original five-part framework

```yaml
id: EXP-0007
status: completed
title: "Test whether the first five supported claims still justify the original framework ontology"

question: >
  After the first five evidence-backed claim syntheses, should CHOOSE -> GROUND -> COLLABORATE -> VERIFY -> COMPOUND
  remain the project's top-level organizing model, or do the supported claims and kill criteria imply that components should
  be kept, merged, demoted, renamed, or killed?

inputs:
  - CLM-0001
  - CLM-0002
  - CLM-0003
  - CLM-0004
  - CLM-0005
  - research/framework-kill-criteria.md

conditions:
  producer_autopsy: >
    `research/framework-autopsy-v1.md` is the correlated producer synthesis. It can see the project's full history and is
    explicitly not independent.
  blind_critic: >
    One fresh GPT-5.6 High reasoning session received the original framework definitions, the explicit kill criteria, and
    bounded summaries of the five supported claims plus their limitations. It did not receive the producer autopsy, the
    candidate replacement ontology, the repo, prior project conversations, or web research.

controls:
  - "Freeze the original five-part framework and kill criteria before external review."
  - "Treat the five supported claims as the supplied evidence base for ontology review; do not browse or retrieve papers."
  - "Do not reveal the producer's keep/merge/demote/kill verdicts or candidate V2 ontology."
  - "Ask the critic to propose a simpler ontology only after it has independently classified the original components."
  - "Do not preserve a component merely by redefining it broadly after the evidence crossed its boundary."
  - "Do not reward simplicity for its own sake; a merger must preserve useful distinctions that change decisions."

metrics:
  - component_verdicts
  - sequence_verdict
  - whole_framework_verdict
  - independently_proposed_merges
  - independently_proposed_demotions
  - simpler_ontology_proposal
  - tautology_risk
  - operationality_objections
  - producer_external_convergence
  - novel_material_framework_objections
  - human_copy_paste_steps
  - fresh_model_calls

analysis_plan: >
  Compare the critic's substantive ontology judgments with `research/framework-autopsy-v1.md` only after the blind output is
  frozen. Distinguish three questions: whether each concern matters, whether it deserves top-level status, and whether the
  arrow-chain accurately represents the relationships. A component can matter while being demoted or merged. Do not treat
  survival of the underlying idea as survival of the original framework slot.

burden_control: >
  Use one fresh blind external critic first. Because this is a framework-level decision rather than an ordinary claim audit,
  a second critic is allowed only if the first creates a concrete unresolved structural disagreement that would materially
  change the framework decision.

success_conditions:
  - "The review can kill or merge a component without treating that as failure of the entire project."
  - "The critic distinguishes useful concerns from a useful ontology."
  - "Any replacement model is simpler because the evidence clusters that way, not because four boxes look nicer than five."
  - "The final framework decision records what was lost, not just what was renamed."

kill_or_redesign_conditions:
  - "The five-part model survives only because every component has been broadened until overlaps are unavoidable."
  - "A simpler ontology preserves the same practical decision rules with fewer top-level constructs."
  - "The arrow sequence materially misrepresents revisable allocation, persistent state, or cross-cutting verification."
  - "The critic cannot derive distinct actions from the component boundaries."
```

## Result

The blind critic returned:

- whole-framework verdict: **`kill as organizing model`**;
- sequence verdict: **`no`**;
- `COLLABORATE`: merge into allocation;
- `COMPOUND`: demote from top-level status;
- allocation, information/context/state, and verifier adequacy: retain as distinct control problems;
- missing original construct: deployment-level measurement/revision;
- simpler candidate: `ALLOCATE / CONDITION / EVALUATE` with feedback rather than a sequence.

The producer independently reached the same decision about the **original** framework before seeing that output. The producer's replacement candidate had four concerns (`ALLOCATE / STATE / EVALUATE / ADAPT`), while the blind critic nested adaptation into evaluation and proposed three.

That disagreement is useful. It means the experiment supports retiring the old ontology more strongly than it supports adopting either replacement.

## Final disposition

> **The original five-part framework is retired as the project's organizing model.**

This is not a claim that collaboration, durable memory, grounding, or any other underlying concern is useless. It is a claim about ontology and top-level status.

No second critic was run. The remaining disagreement is about the replacement ontology, and a second vote over the same bounded packet would be weaker than the planned framework-blind evidence-clustering / upstream-selection stress test tracked separately.

See:

- `experiments/EXP-0007/results/blind-01-gpt-5.6-high.md`
- `experiments/EXP-0007/adjudication/blind-vs-producer.md`
- `research/framework-autopsy-v1.md`

## Why this is different from the claim audits

The five supported claims did **not** automatically support the framework that motivated them.

A framework can generate productive questions and still be the wrong final ontology.

EXP-0007 answered the harsher question:

> **Did the boxes survive the evidence, or did the evidence merely survive after escaping the boxes?**

The answer was the latter.
