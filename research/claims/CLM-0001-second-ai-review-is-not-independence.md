# CLM-0001 — A second AI review is not automatically independent scrutiny

```yaml
id: CLM-0001
claim: >
  A separate AI review should not be assumed to provide independent scrutiny or improved accuracy merely because it is
  another model call. Across the settings reviewed here, the incremental benefit of additional AI review varied with
  reviewer-task pairing, access to additional evidence, calibration or abstention, and sensitivity to particular failure modes.
  Additional calls alone do not establish independent or more reliable verification.
status: supported
scope: >
  AI-assisted evaluation and review workflows, especially self-review, same-model/fresh-session review, cross-model
  critique, multi-agent debate, and LLM-as-a-judge settings. This is not a universal claim about all professional review
  tasks. `Independent scrutiny` is an operational warning about what call count/configuration labels do not establish,
  not a measured statistical-independence coefficient.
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
  - "Independence, diversity, and incremental utility are not interchangeable concepts."
  - "EVD-0029 shows adversarial review can materially help when reviewers expose useful evidence unavailable to the judge; the claim should not be read as anti-debate or anti-multi-agent."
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
  context_pack: "EVD-0022, EVD-0027 through EVD-0033; DEC-0003; DEC-0006; producer self-critique; EXP-0002 blind and informed pilot"
  synthesized_at: "2026-09-05"

reviews:
  - actor: model
    model: "GPT-5.6 Sol"
    run_id: "same producer ChatGPT project conversation; no stable exported run ID recorded"
    blind_to_prior_reasoning: false
    criteria: "Adversarial producer self-critique against evidence scope, wording, counterevidence, and transfer limits"
    reported_verdict: revise
    result: revise
    reviewed_at: "2026-09-05"
  - actor: model
    model: "unknown anonymous/free ChatGPT model; GPT-5.6 Luna is a later product-level inference, not observed in-run"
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
  - actor: model
    model: "unknown anonymous/free ChatGPT model; GPT-5.6 Luna is a product-level inference, not observed in-run"
    run_id: "EXP-0002 informed-01"
    blind_to_prior_reasoning: false
    criteria: "Fixed blind-v1 stimulus plus controlled informed appendix; outside research prohibited"
    reported_verdict: revise
    result: revise
    reviewed_at: "2026-09-05"
  - actor: model
    model: "GPT-5.6 High reasoning"
    run_id: "EXP-0002 informed-02"
    blind_to_prior_reasoning: false
    criteria: "Fixed blind-v1 stimulus plus controlled informed appendix; temporary chat; outside research prohibited"
    reported_verdict: revise
    result: revise
    reviewed_at: "2026-09-05"

used_in: []
last_reviewed: "2026-09-05"
notes:
  - "The tested stimulus intentionally remained frozen while the canonical claim evolved; fresh critics reviewed the stronger pre-revision wording."
  - "All fresh critics converged on the same material scope problem even when their top-line verdict differed: `independence` was not directly measured and `depends on whether` sounded necessity-like."
  - "Blind Round 1 removed the necessity-like wording and added the caveat that repetition/aggregation may still produce value without proven independence."
  - "The informed conditions did not uncover a reason to restore the stronger wording. The matched GPT-5.6 High pair preserved the same central objections with and without producer context."
  - "EXP-0002 does not establish whether producer context helps or contaminates critics; it only demonstrates a viable comparison protocol and preserves the unresolved question."
```

## What survived adversarial review

The useful core survived every condition:

> **Another model call is not evidence of independent scrutiny by itself.**

What did **not** survive was the stronger attempt to define review value through a tidy list of mechanisms. The critics repeatedly pointed out that the evidence does not provide a necessary-and-sufficient theory of reviewer independence or usefulness.

The supported claim therefore stays empirical and boring on purpose: in the reviewed settings, extra AI review produced different value depending on configuration, evidence access, calibration, and failure mode; reviewer count alone did not establish better verification.

## Why this is not the same as saying "AI reviewers make mistakes"

The useful version of this claim is architectural.

A fresh window, different logo, or extra agent creates **procedural separation**. That may be useful, but it does not by itself establish that the reviewer sees different failures. The studies behind this claim point in several directions: self-review can inherit self-bias; critique ability is not identical to generation ability; reviewer quality varies by failure mode; individual judge calls can be unstable; and more agents can fail to beat simpler baselines.

At the same time, adversarial review can help when the setup exposes genuinely useful evidence, calibrated judges can be useful when they are allowed to abstain rather than bluff through every case, and repeated same-model sampling may sometimes help without being formally `independent`.

So the writing shorthand is:

> **Another AI is another observation, not automatically another line of defense.**

That line is rhetoric, not a new empirical result.

## What EXP-0002 changed

The blind/informed pilot exposed a more useful future measurement target than `independence` alone:

> **marginal error-detection value**

For a second reviewer, what extra errors does it catch, what errors do both reviewers miss, what false positives does it add, and how does producer-context exposure change those sets?

That is more measurable than assuming a different window or model family has magically become epistemically independent.

## Still unresolved

- Does a critic given the producer's full reasoning history catch more errors or inherit the same frame?
- How correlated are errors across same-model, same-family, and cross-family reviewers on realistic professional artifacts?
- Can reviewer `detection surface` be operationalized well enough to guide reviewer selection?
- When does repetition/aggregation help even without reviewer diversity?

See `experiments/EXP-0002/adjudication/final-pilot.md`.
