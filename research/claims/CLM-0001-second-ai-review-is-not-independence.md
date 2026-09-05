# CLM-0001 — A second AI review is not automatically an independent review

```yaml
id: CLM-0001
claim: >
  A second AI review is not automatically an independent review. Review value depends on whether the reviewer adds
  complementary error-detection capability, distinct evidence, calibrated uncertainty, or another genuinely different
  failure sensitivity rather than merely producing another model call.
status: proposed
scope: >
  AI-assisted evaluation and review workflows, especially self-review, same-model/fresh-session review, cross-model
  critique, multi-agent debate, and LLM-as-a-judge settings. This is not yet a universal claim about all professional
  review tasks.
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
  - "Review independence is functional rather than cosmetic: a separate window/model matters only insofar as its errors or evidence differ in useful ways."
  - "Performance on critique/judge benchmarks is informative about review architecture, while not equivalent to real workplace review."

caveats:
  - "The current evidence does not directly estimate statistical error correlation between arbitrary producer/reviewer pairs."
  - "Several supporting studies are benchmark or preprint results rather than end-to-end professional workflow studies."
  - "EVD-0029 shows that adversarial review can materially help when reviewers expose evidence unavailable to the judge; the claim should not be read as anti-debate or anti-multi-agent."
  - "EVD-0030 shows automated review can be useful when calibrated and allowed to abstain/escalate."
  - "Model families, training, and product behavior change quickly, so implementation advice may age faster than the general principle."

what_would_change_our_mind:
  - "Repeated professional-task evidence showing that simply adding a fresh second model call reliably reduces important errors across domains without reviewer-specific calibration or distinct evidence."
  - "Direct measurements showing low enough producer/reviewer error correlation that fresh-session or cross-model separation alone is a dependable proxy for independence."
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

reviews: []

used_in: []
last_reviewed: ""
notes:
  - "First claim-synthesis pilot. Keep proposed until at least one genuinely fresh blind critic and one informed critic review the same evidence packet."
  - "The word independent is intentionally under stress test; current studies mostly measure performance, bias, disagreement, or calibration rather than independence directly."
```

## Why this is not the same as saying "AI reviewers make mistakes"

The useful version of this claim is architectural.

A fresh window, different logo, or extra agent creates **procedural separation**. That may be useful, but it does not by itself establish that the reviewer sees different failures. The studies behind this claim point in several directions: self-review can inherit self-bias; critique ability is not identical to generation ability; reviewer quality varies by failure mode; individual judge calls can be unstable; and more agents can fail to beat simpler baselines.

At the same time, adversarial review can help when the setup exposes genuinely different evidence, and calibrated judges can be useful when they are allowed to abstain rather than bluffing through every case.

So the claim we are testing is not "don't use another AI." It is:

> **Do not count another AI as independent verification merely because another AI was involved.**

The reviewer has to earn that status.

## Obvious ways this claim could be bullshit

- `independent` may be doing too much conceptual work without a direct empirical measure.
- benchmark critique behavior may not transfer cleanly to long, tool-using professional workflows.
- the evidence may support only the weaker claim that reviewer configuration matters.
- future model systems may make reviewer heterogeneity or self-critique much more reliable.

That is why this record begins as `proposed`.