# CLM-0001 — A second AI review is not automatically an independent review

```yaml
id: CLM-0001
claim: >
  A separate AI call should not be treated as independent verification by default. Its value as a reviewer depends on
  whether the review setup adds a meaningfully different detection surface, evidence source, or calibrated escalation
  behavior—not merely another output.
status: proposed
scope: >
  AI-assisted evaluation and review workflows, especially self-review, same-model/fresh-session review, cross-model
  critique, multi-agent debate, and LLM-as-a-judge settings. This is not yet a universal claim about all professional
  review tasks, and `independent` is being used operationally rather than as a measured statistical coefficient.
confidence: medium

supporting_evidence:
  - EVD-0022
  - EVD-0027
  - EVD-0028
  - EVD-0030
  - EVD-0031
  - EVD-0032
  - EVD-0033
supporting_sources: []
counterevidence:
  - EVD-0029
field_evidence: []

assumptions:
  - "Procedural separation is not sufficient evidence that a reviewer catches different failures."
  - "Performance on critique/judge benchmarks is informative about review architecture, while not equivalent to real workplace review."

caveats:
  - "The current evidence does not directly estimate statistical error correlation between arbitrary producer/reviewer pairs."
  - "Several supporting studies are benchmark or preprint results rather than end-to-end professional workflow studies."
  - "Some cited evidence shows adjacent problems—reviewer unreliability, self-bias, or multi-agent inefficiency—rather than independence directly."
  - "EVD-0029 shows adversarial review can materially help when reviewers expose evidence unavailable to the judge; the claim should not be read as anti-debate or anti-multi-agent."
  - "EVD-0030 shows automated review can be useful when calibrated and allowed to abstain/escalate."
  - "Model families, training, and product behavior change quickly, so implementation advice may age faster than the general principle."

what_would_change_our_mind:
  - "Repeated professional-task evidence showing that simply adding a fresh second model call reliably reduces important errors across domains without reviewer-specific calibration or distinct evidence."
  - "Direct measurements showing low enough producer/reviewer error correlation that fresh-session or cross-model separation alone is a dependable proxy for review independence."
  - "Evidence that exposing critics to the producer's reasoning history consistently improves error detection without meaningful anchoring or shared-framing costs."

wording_risks:
  causal: false
  quantitative: false
  universalizing: true
  time_sensitive: true

synthesis_provenance:
  actor: mixed
  model: "GPT-5.6 Sol"
  run_id: "current ChatGPT project conversation; no stable exported run ID recorded"
  context_pack: "EVD-0022, EVD-0027 through EVD-0033; DEC-0003; DEC-0006; prior project discussion"
  synthesized_at: "2026-09-05"

reviews:
  - actor: model
    model: "GPT-5.6 Sol"
    run_id: "same producer ChatGPT project conversation; no stable exported run ID recorded"
    blind_to_prior_reasoning: false
    criteria: "Adversarial producer self-critique against evidence scope, wording, counterevidence, and transfer limits"
    result: revise
    reviewed_at: "2026-09-05"

used_in: []
last_reviewed: "2026-09-05"
notes:
  - "First claim-synthesis pilot. Keep proposed until at least one genuinely fresh blind critic and one informed critic review the same evidence packet."
  - "REV-0002 narrowed the wording from abstract reviewer independence to the practitioner decision of when a second AI call deserves to count as verification."
  - "The phrase `different incentives` was deliberately not added because the current evidence packet does not support that mechanism."
```

## Why this is not the same as saying "AI reviewers make mistakes"

The useful version of this claim is architectural.

A fresh window, different logo, or extra agent creates **procedural separation**. That may be useful, but it does not by itself establish that the reviewer sees different failures. The studies behind this claim point in several directions: self-review can inherit self-bias; critique ability is not identical to generation ability; reviewer quality varies by failure mode; individual judge calls can be unstable; and more agents can fail to beat simpler baselines.

At the same time, adversarial review can help when the setup exposes genuinely different evidence, and calibrated judges can be useful when they are allowed to abstain rather than bluffing through every case.

So the claim we are testing is not "don't use another AI." It is:

> **Do not count another AI as verification merely because another AI was involved. Be able to name what the second pass can see that the first one could not.**

## First self-critique result

`REV-0002` caught an important overreach in the first wording: the evidence does not directly measure a general coefficient of `epistemic independence`. It measures self-bias, critique skill, auditor/failure matching, debate outcomes, reviewer accuracy, abstention, and judge instability.

That changed the claim.

The current wording is intentionally about **what a practitioner should count as verification**, not about pretending we already have a complete statistical theory of multi-model independence.

## Still unresolved

- Does a critic given the producer's full reasoning history catch more errors or inherit the same frame?
- How correlated are errors across same-model, same-family, and cross-family reviewers on realistic professional artifacts?
- Is `different detection surface` measurable enough to become an operational selection rule rather than another nice phrase?

Those are exactly what `EXP-0002` and a later narrow Deep Research run are supposed to attack.