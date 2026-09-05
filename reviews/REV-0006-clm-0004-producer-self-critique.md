# REV-0006 — CLM-0004 producer self-critique

```yaml
id: REV-0006
status: complete
subject: CLM-0004
reviewer: "GPT-5.6 Sol, same producing project conversation"
independent: false
result: revise
reviewed_at: "2026-09-05"
```

## Verdict

`revise`

The evidence is strong enough to reject several naive verification rules, but the frozen candidate turns those failures into a broader routing architecture more confidently than the studies directly warrant.

The durable core is narrower:

> **Verifier type does not determine verifier validity. A check should be judged against the property it is actually capable of establishing.**

The project's full routing architecture remains a practitioner synthesis unless direct comparative evidence is added.

## Material objections

### ARCHITECTURE_OVERREACH

None of the supplied studies directly compares the project's full architecture against a universal fixed ladder across matched tasks.

The packet shows:

- deterministic tests can be incomplete (`EVD-0019`);
- calibrated LLM judges can abstain/escalate in one preference-evaluation regime (`EVD-0030`);
- auditor effectiveness can depend on a known failure category (`EVD-0031`);
- LLM code reviewers can have substantial classification/repair error (`EVD-0032`);
- individual LLM-judge calls can be unstable (`EVD-0033`).

Those findings make a fixed hierarchy suspect. They do not experimentally validate one universal replacement architecture.

### DIFFERENT_ROUTING_DIMENSIONS

The candidate compresses several different design variables into `selected by the property or failure class`:

- **oracle adequacy** — whether a supposedly objective check actually specifies the property (`EVD-0019`);
- **failure-type-specific reviewer effectiveness** — which auditor is good at which known bias (`EVD-0031`);
- **confidence/calibration** — when a judge should abstain in one evaluation setting (`EVD-0030`);
- **stochastic stability** — whether one judge call is a stable measurement (`EVD-0033`).

These are related, but not one experimentally operationalized routing variable.

### RESIDUAL_UNCERTAINTY_OVERREACH

`makes oracle adequacy and residual uncertainty explicit` is partly earned, but `residual uncertainty` is directly operationalized only in the selective-judge work represented by EVD-0030.

An incomplete deterministic oracle can fail confidently. Judge instability can exist without a calibrated probability that identifies the bad cases. The evidence does not establish one common uncertainty score across verifier types.

### COMPLEMENTARITY_AND_ESCALATION_OVERREACH

`then adds complementary checks or escalation when the first verifier cannot cover the consequential failure` is sensible engineering but stronger than the packet.

EVD-0030 directly supports a calibrated cascade among LLM judges in the studied preference-evaluation setting. EVD-0031 supports choosing among auditors by known bias type. Neither directly tests a general policy that moves among tests, primary evidence, AI critics, adversarial review, and humans according to residual coverage.

### COST_OF_ESCAPE_IS_NOT_IN_THIS_PACKET

The project's broader verification workflow uses the cost of an escaped failure to decide how much residual uncertainty deserves additional checking. That is a reasonable risk-engineering principle, but these EVDs do not measure or validate it.

Do not smuggle `consequential failure` into an empirical claim as though the cited studies established the cost-sensitive routing rule.

### EVD-0032 HAS A GROUND-TRUTH CAVEAT

EVD-0032's LLM code-review accuracy is measured against unit-test-derived correctness labels. Its own caveat says those labels inherit oracle-completeness limitations.

It still demonstrates a substantial reviewer ceiling against the study's labels. It should not be narrated as an externally perfect measurement of true code correctness.

### STABILITY_IS_NOT_TRUTH

EVD-0033 supports the claim that a single judge verdict can be noisy or unstable. It does not establish that repeated majority voting becomes correct. The final claim should use this as evidence against treating one call as authoritative, not as evidence for aggregation as a truth procedure.

## What survives

The packet strongly supports the following propositions:

- `deterministic` does not imply `complete` or `valid for the whole intended property`;
- LLM review can be useful without being reliable enough for unattended approval in the studied setting;
- reviewer effectiveness can depend on the failure type under tested conditions;
- a single LLM-judge call can be unstable;
- calibrated abstention/escalation can outperform forcing every automated judge to decide in at least one studied evaluation regime;
- no verifier type in this packet deserves universal authority merely because of what kind of verifier it is.

## Candidate narrower wording

> **Verifier type alone does not determine verification quality. In the reviewed settings, deterministic tests accepted erroneous patches when their oracle was incomplete; LLM reviewers showed substantial accuracy limits, failure-specific effectiveness, and stochastic instability; and calibrated judges could abstain or escalate uncertain cases. These findings support evaluating each verifier against the property it is meant to establish—including the adequacy of its oracle and known uncertainty—rather than assuming a fixed hierarchy of deterministic, AI, or human review is universally valid. The broader choice of complementary checks and escalation paths remains task- and risk-specific.**

This keeps the routing intuition but stops claiming that the full project architecture has already been experimentally validated.

## Framework consequence

`VERIFY` is surviving, but it is becoming less like a stage and more like a **property-to-check matching problem**.

That creates an emerging structural pattern across the claims so far:

- `COLLABORATE` became conditional allocation rather than a stage;
- `GROUND` spilled into persistent-state management rather than one prompt step;
- `VERIFY` looks like routing/matching rather than a fixed downstream stage.

The five verbs may increasingly be **design concerns** rather than a sequence.

## Why the frozen claim stays frozen for external review

Do not revise the external stimulus before the blind critic sees it. The fact that DEC-0003 is already accepted makes this an unusually important case for a fresh critic to attack the evidence without being told that the project already wants the routing conclusion.