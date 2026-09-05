# REV-0002 — Producer-context self-critique of CLM-0001

```yaml
id: REV-0002
date: 2026-09-05
status: reviewed
review_type: producer-context-self-critique
reviewer_context: >
  Same ChatGPT project conversation and model family that synthesized CLM-0001. Full project framing, prior reasoning,
  decisions, and evidence interpretation were available. This review is deliberately correlated and must not be counted
  as independent confirmation.
related_claims:
  - CLM-0001
related_experiments:
  - EXP-0002
blind_to_prior_reasoning: false
model: "GPT-5.6 Sol"
run_id: "current ChatGPT project conversation; no stable exported run ID recorded"
result: revise
```

## Verdict

**Revise.**

The core warning is defensible, but the initial wording still smuggles more into `independent` than the current evidence directly measures.

## Strongest support

The best support is the combination of:

- `EVD-0027`: self-review can preserve/amplify self-bias rather than acting as a neutral check;
- `EVD-0028`: critique/correction is a distinct capability and depends on producer/reviewer pairing;
- `EVD-0031`: useful auditors vary by failure mode and general model strength/family is not a sufficient selector;
- `EVD-0033`: an individual judge call can be unstable even before asking whether its errors are correlated with the producer.

Together these strongly reject the casual inference:

> another model call happened -> therefore an independent check happened.

## Strongest weakness

**None of the current studies directly measures the thing the sentence most naturally implies: statistical or epistemic independence of producer/reviewer errors across realistic professional workflows.**

The evidence mostly measures adjacent properties:

- self-preference;
- critique skill;
- task-specific auditor performance;
- debate performance;
- judge instability;
- classification/repair accuracy;
- calibrated abstention.

Those make the warning plausible and useful, but they do not justify pretending we have an established quantitative theory of reviewer independence.

## Evidence that is weaker than it first looks

### EVD-0022

Useful against "more agents automatically helps," but weak direct evidence about independence. A debate system can fail for many reasons unrelated to correlated errors.

### EVD-0032

Useful for showing an AI reviewer is not a magic approval gate. It says little about whether a second reviewer is independent from the producer.

### EVD-0033

Shows **within-judge instability**, not producer/reviewer correlation. A noisy reviewer can still be independent; a perfectly stable reviewer can still share the producer's blind spot.

These should remain in the packet, but we should not let quantity of adjacent evidence masquerade as direct measurement.

## Important positive boundary condition

`EVD-0029` matters a lot.

Debate helped substantially when competing agents had access to evidence unavailable to the judge. That suggests a more precise practical mechanism than "use another model":

> Review becomes more useful when the review process introduces information or failure sensitivity that was absent from the original path.

Likewise `EVD-0030` suggests calibration/abstention can make an automated reviewer useful without pretending every verdict deserves trust.

## Wording problem

The original claim says review value depends on complementary error detection, distinct evidence, calibrated uncertainty, **or another genuinely different failure sensitivity**.

That is mostly defensible.

Do **not** expand it yet to claims about different "incentives" or organizational independence. The current EVD set does not support that mechanism.

The phrase `independent review` should also be operationalized rather than treated as a mystical binary state.

## Better wording

> **A separate AI call should not be treated as independent verification by default. Its value as a reviewer depends on whether the review setup adds a meaningfully different detection surface, evidence source, or calibrated escalation behavior—not merely another output.**

This wording is better because it:

- makes the recommendation about what practitioners should **count as verification**, rather than claiming a measured independence coefficient;
- stays close to the actual evidence;
- preserves the practical warning;
- makes `different detection surface` the operational concept we can later test.

## Missing research

The claim would become materially stronger with direct evidence on:

1. producer/reviewer error correlations for same-model, same-family, and cross-family pairings;
2. fresh-session review versus self-critique under the same evidence;
3. critic exposure to producer reasoning/history versus blind review;
4. long-form professional artifacts rather than bounded benchmark answers;
5. whether diverse tools/evidence sources reduce correlated failures more reliably than merely diverse model families.

## Bottom line

The claim survives, but narrower.

The interesting proposition is not that we have proven what "epistemic independence" mathematically means for LLM agents. We have not.

The useful proposition is that **procedural separation is not enough evidence of review diversity**. If we want to call a second pass verification, we should be able to say what new failure it can catch, what new evidence it sees, or how its uncertainty is routed.