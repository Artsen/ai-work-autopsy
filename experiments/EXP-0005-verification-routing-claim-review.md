# EXP-0005 — Blind external audit of CLM-0004 verification routing

```yaml
id: EXP-0005
status: active
title: "Test whether verifier limitations warrant a routing architecture"

question: >
  Does the reviewed evidence support the frozen CLM-0004 verification-routing claim, or does the project turn several
  domain-specific verifier limitations into a broader normative architecture than the evidence warrants?

pilot_claim:
  - CLM-0004

conditions:
  producer_self_critique: >
    REV-0006 is the correlated baseline from the producing project conversation. It can see DEC-0003 and the project's
    existing verification philosophy and is explicitly not independent.
  blind_critic: >
    One fresh GPT-5.6 High reasoning session receives only the frozen CLM-0004 candidate, neutral summaries of
    EVD-0019 and EVD-0030 through EVD-0033, and an objection-first rubric. It receives no project framework, DEC-0003,
    workflow/VERIFICATION.md, producer self-critique, repo access, or web research.

controls:
  - "Freeze candidate wording and evidence packet before the external review."
  - "Run the critic in a separate temporary chat outside the project."
  - "Use GPT-5.6 High reasoning when available."
  - "Do not browse the web, search GitHub, retrieve papers, or supplement from memory."
  - "Do not tell the critic that the project already accepted a verification-routing decision."
  - "Compare underlying criticism propositions, not merely verdict/category labels."

metrics:
  - substantive_objection_count
  - validated_material_objection_count
  - novel_material_objections_vs_producer
  - evidence_role_disagreements
  - architecture_overreach_objections
  - claim_wording_changes_triggered
  - false_positive_objection_count
  - human_copy_paste_steps
  - fresh_model_calls

analysis_plan: >
  Adjudicate the blind critic against the frozen packet and source/EVD records. Distinguish three layers: direct empirical
  findings, cross-study synthesis, and practitioner architecture. A criticism is novel only if its substantive proposition
  was absent from REV-0006; a different label for the same point does not count. Do not infer that the routing architecture
  is validated merely because fixed universal ladders look naive.

burden_control: >
  Use one blind external critic only. Do not add an informed duplicate unless the blind result creates a concrete unresolved
  ambiguity. EXP-0004 showed that paired informed review added experimental context-contamination information but no second
  material evidentiary defect for CLM-0003.

success_conditions:
  - "The review separates verifier-specific evidence from the project's broader routing architecture."
  - "The critic can attack a conclusion the project already adopted without being told that it is institutionally preferred."
  - "Any additional external-review burden is recorded prospectively in EXP-0001."

kill_or_redesign_conditions:
  - "The external critic adds no material information across repeated claims and confirmation value no longer justifies a ritual external call."
  - "The claim survives only by retreating to a tautology such as different checks check different things."
  - "The review cannot distinguish evidence-backed verifier selection from generic risk-management common sense."

related_claims:
  - CLM-0004
related_decisions:
  - DEC-0003
  - DEC-0006
```

## Why this case matters

This is a harder confirmation-bias test than the previous claims because the project has **already changed its workflow** around the idea being audited.

A favorable review therefore carries unusually little weight by itself. The critic needs to tell us exactly which pieces are directly evidenced and which are architectural synthesis.

The dangerous move is:

> several verifier types have known limitations -> therefore our preferred routing architecture is empirically validated

That inference is precisely what EXP-0005 exists to attack.
