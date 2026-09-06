# CLM-0006 — Assisted performance does not by itself establish later unaided performance

```yaml
id: CLM-0006
claim: >
  Improved performance while AI assistance is available does not by itself establish improved later unaided human
  performance after the assistance is removed. In one randomized high-school mathematics field experiment, unrestricted
  GPT substantially improved assisted practice but reduced performance on a later unassisted exam. A teacher-designed
  guardrailed tutor preserved large assisted-practice gains and avoided the same exam penalty, but did not improve
  unassisted-exam performance over control. Separate workplace outage evidence is suggestive that some gains can persist,
  so the reviewed corpus does not support a uniform durable-capability effect in either direction.
status: supported
scope: >
  A narrow non-equivalence claim grounded directly in the reviewed mathematics experiment represented by EVD-0110 through
  EVD-0112, with EVD-0005 retained as counter-pressure from a different customer-support setting. `Later unaided human
  performance` is the measured outcome boundary here; this claim does not assert a latent general skill construct, a universal
  learning mechanism, or that AI use generally causes skill atrophy.

supporting_evidence:
  - EVD-0110
  - EVD-0111
  - EVD-0112
supporting_sources: []
counterevidence:
  - EVD-0005
field_evidence: []

assumptions:
  - "A randomized counterexample is sufficient to reject the inference that favorable assisted performance by itself establishes favorable later unaided performance."
  - "The customer-support outage result is relevant counter-pressure against an anti-learning interpretation even though it is not a matched replication of the mathematics experiment."

caveats:
  - "EVD-0110 through EVD-0112 are multiple measurements from one randomized source family, not three independent replications."
  - "The unrestricted GPT result is from high-school mathematics and does not establish that AI generally harms workplace skill or learning."
  - "The guardrailed tutor avoided the unrestricted condition's later exam penalty but did not produce a positive unassisted-exam effect relative to control."
  - "The study does not isolate which tutor safeguard caused the mitigation."
  - "EVD-0005 is suggestive workplace outage evidence from a non-random rollout context; it does not definitively prove durable learning."
  - "The two source families differ in domain, design, population, and outcome, so they do not establish one named moderator such as `workflow dependence`."

what_would_change_our_mind:
  - "Matched evidence showing that, across relevant settings, assisted-performance gains reliably predict later unaided gains strongly enough that separate post-removal measurement adds little information."
  - "Evidence that the reported mathematics penalty does not survive appropriate reanalysis or replication and that no credible counterexample remains to the non-equivalence inference."
  - "A better operational construct that directly measures durable human capability and shows assisted output is a valid proxy for it across the kinds of tasks represented here."

wording_risks:
  causal: false
  quantitative: true
  universalizing: false
  time_sensitive: true

synthesis_provenance:
  actor: mixed
  model: "GPT-5.6 Sol"
  run_id: "REV-0015 adjudication / Issue #24"
  context_pack: "EVD-0110, EVD-0111, EVD-0112, EVD-0005; REV-0015 P3"
  synthesized_at: "2026-09-06"

reviews:
  - actor: model
    model: "GPT-5.6 Sol"
    run_id: "REV-0015 / 20260906T230043Z-7eae052a"
    blind_to_prior_reasoning: true
    criteria: "Frozen Issue #24 claim-boundary packet; no tools; attack assisted-versus-unaided non-equivalence, guardrail interpretation, and durability overreach"
    result: revise
    reviewed_at: "2026-09-06"

used_in: []
last_reviewed: "2026-09-06"
notes:
  - "REV-0015 accepted the core non-equivalence but rejected wording that could imply the guardrailed tutor improved durable learning."
  - "The final wording replaces the candidate's stronger `workflow-dependent durable-capability effect` language with a narrower statement that the reviewed corpus does not support a uniform effect."
  - "EVD-0005 is counter-pressure, not a matched replication and not a contradiction of the non-establishment rule."
  - "Practitioner shorthand: `Better with the tool is not the same measurement as better after the tool is gone.`"
```

## Why this is a separate claim

This is not just another version of `AI effects vary`.

It identifies a specific inference error: measuring someone **while the assistance is present** and then treating that result as though it measured the person's **later unaided performance**.

The Bastani experiment provides a direct counterexample. Both AI conditions looked very good during assisted practice. The unrestricted GPT condition then performed worse than control on the later unassisted exam. The guardrailed tutor avoided that penalty, but it did not create a positive unassisted-exam effect over control.

The customer-support outage evidence matters because it stops the synthesis from becoming `AI makes people worse`. Some gains may persist in some settings. What the current evidence does not permit is using assisted output as a sufficient proxy for durable unaided capability.
