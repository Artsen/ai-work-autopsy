# EXP-0006 — Blind external audit of CLM-0005 task-allocation synthesis

```yaml
id: EXP-0006
status: active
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
    One fresh GPT-5.6 High reasoning session receives only the frozen CLM-0005 candidate, neutral summaries of
    EVD-0001 through EVD-0004 and EVD-0020 through EVD-0021, and an objection-first rubric. It receives no framework
    history, CHOOSE/COLLABORATE interpretation, CLM-0002, producer self-critique, repo access, or web research.

controls:
  - "Freeze candidate wording and evidence packet before the external review."
  - "Run the critic in a separate temporary chat outside the project."
  - "Use GPT-5.6 High reasoning when available."
  - "Do not browse the web, search GitHub, retrieve papers, or supplement from memory."
  - "Do not tell the critic that the project wants a CHOOSE/allocation component to survive."
  - "Compare underlying criticism propositions before labels/verdicts."

metrics:
  - substantive_objection_count
  - validated_material_objection_count
  - novel_material_objections_vs_producer
  - heterogeneity_vs_prediction_objections
  - circular_task_fit_objections
  - allocation_vs_measurement_objections
  - redundancy_or_tautology_objections
  - claim_wording_changes_triggered
  - false_positive_objection_count
  - human_copy_paste_steps
  - fresh_model_calls

analysis_plan: >
  Separate three layers: observed heterogeneity, inference against blanket generalization, and prospective allocation advice.
  A material criticism is novel only if its substantive proposition was absent from REV-0007. Do not count confirmation
  twice. Specifically test whether `task fit` is predictive or post-hoc, whether worker heterogeneity licenses targeting,
  and whether the claim adds a falsifiable design obligation beyond `AI sometimes helps and sometimes hurts`.

burden_control: >
  Use one blind external critic only. Do not run an informed duplicate unless a concrete context-contamination question
  arises. This is ordinary claim-quality review under the burden rule established after EXP-0004/EXP-0005.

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

## Why this case matters

`CHOOSE` is one of the original five verbs, so this is another confirmation-bias test.

The evidence clearly contains heterogeneous outcomes. The harder question is whether that supports anything operational beyond:

> **Sometimes AI helps and sometimes it does not.**

The claim only deserves to survive if it imposes a stronger discipline, such as treating AI use as an explicit allocation hypothesis that must be measured and revised rather than generalized from success elsewhere.
