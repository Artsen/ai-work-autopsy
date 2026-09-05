# CLM-0001 — A second AI review is not automatically independent scrutiny

```yaml
id: CLM-0001
claim: >
  A separate AI review should not be assumed to provide independent scrutiny or improved accuracy merely because it is
  another model call. Across the settings reviewed here, the incremental benefit of additional AI review varied with
  reviewer-task pairing, access to additional evidence, calibration or abstention, and sensitivity to particular failure modes.
status: proposed
scope: >
  AI-assisted evaluation and review workflows, especially self-review, same-model/fresh-session review, cross-model
  critique, multi-agent debate, and LLM-as-a-judge settings. This is not yet a universal claim about all professional
  review tasks, and `independent scrutiny` is an operational warning rather than a measured statistical independence coefficient.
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
  - "A same-model or otherwise non-independent second pass may still add value through repetition, aggregation, stochastic sampling, or correction; the current evidence does not rule that out."
  - "EVD-0029 shows adversarial review can materially help when reviewers expose evidence unavailable to the judge; the claim should not be read as anti-debate or anti-multi-agent."
  - "EVD-0030 shows automated review can be useful when calibrated and allowed to abstain/escalate."
  - "Model families, training, and product behavior change quickly, so implementation advice may age faster than the general principle."

what_would_change_our_mind:
  - "Repeated professional-task evidence showing that simply adding a fresh second model call reliably reduces important errors across domains regardless of reviewer-task pairing, evidence access, calibration, or failure mode."
  - "Direct measurements showing low enough producer/reviewer error correlation that fresh-session or cross-model separation alone is a dependable proxy for independent scrutiny."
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
  context_pack: "EVD-0022, EVD-0027 through EVD-0033; DEC-0003; DEC-0006; producer self-critique; EXP-0002 blind round 1"
  synthesized_at: "2026-09-05"

reviews:
  - actor: model
    model: "GPT-5.6 Sol"
    run_id: "same producer ChatGPT project conversation; no stable exported run ID recorded"
    blind_to_prior_reasoning: false
    criteria: "Adversarial producer self-critique against evidence scope, wording, counterevidence, and transfer limits"
    result: revise
    reviewed_at: "2026-09-05"
  - actor: model
    model: "unknown anonymous/free ChatGPT model"
    run_id: "EXP-0002 blind-01"
    blind_to_prior_reasoning: true
    criteria: "Fixed blind-v1 stimulus; no repo/project context; outside research prohibited"
    reported_verdict: support
    result: revise
    reviewed_at: "2026-09-05"
  - actor: model
    model: "GPT-5.6 High reasoning"
    run_id: "EXP-0002 blind-02"
    blind_to_prior_reasoning: true
    criteria: "Fixed blind-v1 stimulus; temporary chat; no repo/project context; outside research prohibited"
    reported_verdict: revise
    result: revise
    reviewed_at: "2026-09-05"

used_in: []
last_reviewed: "2026-09-05"
notes:
  - "First claim-synthesis pilot. Keep proposed until the informed condition is run and the blind/informed differences are adjudicated."
  - "REV-0002 narrowed the first wording from abstract reviewer independence to a practitioner warning about when another AI call deserves to count as verification."
  - "Blind Round 1 then removed the necessity-like `depends on whether` wording and added an explicit caveat that repetition/aggregation may still produce value without proven independence."
  - "The word `independent` remains intentionally under stress test because the current packet does not directly estimate joint reviewer-error dependence."
```

## What survived the first blind round

Both blind critics agreed on the useful core even though one reported `support` and the other `revise`:

> **Another model call is not evidence of independent scrutiny by itself.**

They also independently objected to the stronger wording that reviewer value *depends on* a particular list of mechanisms. That wording sounded more like a necessary-and-sufficient theory than the evidence warrants.

The current claim therefore says what the studies actually let us say: in the reviewed settings, the benefit of extra AI review **varied with configuration**—task/reviewer pairing, evidence access, calibration, and failure mode.

## Why this is not the same as saying "AI reviewers make mistakes"

The useful version of this claim is architectural.

A fresh window, different logo, or extra agent creates **procedural separation**. That may be useful, but it does not by itself establish that the reviewer sees different failures. The studies behind this claim point in several directions: self-review can inherit self-bias; critique ability is not identical to generation ability; reviewer quality varies by failure mode; individual judge calls can be unstable; and more agents can fail to beat simpler baselines.

At the same time, adversarial review can help when the setup exposes genuinely different evidence, calibrated judges can be useful when they are allowed to abstain rather than bluff through every case, and even repeated same-model sampling may sometimes help without being formally `independent`.

So the practitioner shorthand we are testing is:

> **Another AI is another observation, not automatically another line of defense.**

That line is writing, not a new empirical result. The research claim above remains narrower.

## Still unresolved

- Does a critic given the producer's full reasoning history catch more errors or inherit the same frame?
- How correlated are errors across same-model, same-family, and cross-family reviewers on realistic professional artifacts?
- Can reviewer `detection surface` be operationalized well enough to guide reviewer selection?
- When does repetition/aggregation help even without reviewer diversity?

Those are exactly what the informed half of `EXP-0002` and a later narrow Deep Research run are supposed to attack.
