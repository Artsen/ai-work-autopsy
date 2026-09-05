# EXP-0006 — Blind external audit of CLM-0005 task-allocation synthesis

```yaml
id: EXP-0006
status: complete
title: "Test whether heterogeneous AI effects warrant an allocation principle"

question: >
  Does the reviewed evidence justify moving from heterogeneous observed AI effects to the practitioner claim that
  allocation itself is part of competent AI use, or does that move collapse into post-hoc `use AI where it works` advice?

pilot_claim:
  - CLM-0005

conditions:
  producer_self_critique: >
    REV-0007 is the correlated baseline from the producing project conversation and is explicitly not independent.
  blind_critic: >
    One fresh GPT-5.6 High reasoning session received only the frozen CLM-0005 candidate, neutral summaries of
    EVD-0001 through EVD-0004 and EVD-0020 through EVD-0021, and an objection-first rubric. It received no framework
    history, CHOOSE/COLLABORATE interpretation, CLM-0002, producer self-critique, repo access, or web research.

controls:
  - "Freeze candidate wording and evidence packet before the external review."
  - "Run the critic in a separate temporary chat outside the project."
  - "Use GPT-5.6 High reasoning when available."
  - "Do not browse the web, search GitHub, retrieve papers, or supplement from memory."
  - "Do not tell the critic that the project wants a CHOOSE/allocation component to survive."
  - "Compare underlying criticism propositions before labels/verdicts."

metrics:
  substantive_objection_count: 3
  validated_material_objection_count: 2
  novel_material_objections_vs_producer: 1
  heterogeneity_vs_prediction_objections: 1
  circular_task_fit_objections: 0
  allocation_vs_measurement_objections: 1
  redundancy_or_tautology_objections: 0
  claim_wording_changes_triggered: 2
  false_positive_objection_count: 0
  human_copy_paste_steps: 1
  fresh_model_calls: 1

analysis_plan: >
  Separate three layers: observed heterogeneity, inference against blanket generalization, and prospective allocation advice.
  A material criticism is novel only if its substantive proposition was absent from REV-0007. Do not count confirmation
  twice. Specifically test whether `task fit` is predictive or post-hoc, whether worker heterogeneity licenses targeting,
  and whether the claim adds a falsifiable design obligation beyond `AI sometimes helps and sometimes hurts`.

burden_control: >
  One blind external critic only. No informed duplicate was run because the blind result resolved the ordinary
  claim-quality question without creating a context-contamination ambiguity.

success_conditions:
  - "The review separates evidence for heterogeneous effects from evidence for prospective allocation competence."
  - "The final claim either earns a concrete, falsifiable workflow consequence or is merged/demoted rather than surviving as a slogan."
  - "External-review burden is recorded prospectively in EXP-0001."

kill_or_redesign_conditions:
  - "CLM-0005 adds nothing material beyond CLM-0002 or the tautology that different tasks differ."
  - "The project cannot state an allocation principle without assuming users already know where AI will help."
  - "Repeated blind critics add no marginal material value and confirmation alone no longer justifies the external call."

related_claims:
  - CLM-0005
  - CLM-0002
related_decisions:
  - DEC-0004
```

## Result

The frozen claim required revision but survived as a distinct claim.

### Producer/external convergence

Both reviews identified the main inferential problem:

> heterogeneous realized outcomes do not by themselves tell a practitioner which allocation is correct in advance.

The packet supports making deployment/allocation **testable and revisable** more directly than it supports a universal prospective router.

### Novel blind catch

The external critic identified one material scope problem absent from the producer baseline:

> `uniform productivity intervention` was too narrow for a packet that materially includes correctness, diagnostic quality, and policy-level outcomes.

The final claim therefore uses broader `effects` language.

### Operational principle that survived

CLM-0005 does not say `use AI where it helps`.

It says, in effect:

> **Do not treat a successful AI result elsewhere as a transferable default. Make the deployment choice explicit enough that it can be tested, measured, falsified, and revised.**

That is the concrete workflow obligation that keeps the claim from collapsing into a tautology.

## Why this case matters

`CHOOSE` was one of the original five verbs. EXP-0006 found that the evidence supports it less as a one-time act of prediction and more as a revisable allocation hypothesis.

This result is now input to the framework autopsy rather than a reason to rename the framework immediately.

Raw result: `experiments/EXP-0006/results/blind-01-gpt-5.6-high.md`

Adjudication: `experiments/EXP-0006/adjudication/blind-round-1.md`
