# EXP-0002 — Blind Round 1 Adjudication

## Bottom line

The two blind critics disagreed on the top-line verdict (`support` vs `revise`) but converged on the same substantive weakness strongly enough that the project should treat the original stimulus claim as **requiring revision**.

This is an adjudication of the critics against the existing EVD packet, not a fresh re-review of every primary source.

## Convergent findings

Both blind critics independently identified the following:

1. **The evidence does not directly operationalize reviewer `independence`.**
   The packet measures self-bias, critique/correction performance, auditor-task matching, debate outcomes, judge instability, code-review accuracy, and selective escalation. It does not estimate a general statistical independence coefficient or joint producer/reviewer error correlation.

2. **`Review value depends on whether...` is stronger than the evidence warrants.**
   The phrase can be read as a necessary/sufficient causal theory of review value. The packet instead shows that review benefit *varied with* reviewer/task pairing, information access, calibration, and failure mode in particular settings.

3. **More calls are not the same thing as more useful error coverage.**
   EVD-0022, EVD-0027, EVD-0031, and EVD-0033 all support caution against using reviewer count, session count, or disagreement as a proxy for meaningful verification.

4. **Additional review can still help without proven formal independence.**
   EVD-0029 and EVD-0030 are important positive cases. The useful empirical target is incremental correct detection/correction or better final decisions, not purity of an abstract independence label.

5. **The missing research is unusually consistent across both critics.**
   Both asked for direct joint-error analysis, controlled same-model/same-family/cross-family comparisons, mechanism ablations, and more realistic professional tasks.

## Verdict disagreement

### Blind 01 — anonymous/free

Reported verdict: `support`.

However, the critic immediately qualified support by saying the claim works better as a decision principle than as a causal law. It then said the packet strongly supports `not automatically independent` while providing weaker support for `review value depends on whether...` and proposed narrower replacement wording.

For project purposes this is **support-with-material-revision**, not a clean pass.

### Blind 02 — GPT-5.6 High

Reported verdict: `revise`.

It made essentially the same core objection more explicitly: `independent` is not measured, and `depends on whether` converts examples/mechanisms into an unsupported necessity claim. It also highlighted a useful alternative mechanism: repeated sampling or aggregation may sometimes add value without clearly distinct reviewer capability.

## Adjudicated wording change

The original stimulus wording should not become the canonical claim unchanged.

The evidence currently supports a narrower statement:

> **A separate AI review should not be assumed to provide independent scrutiny or improved accuracy merely because it is another model call. Across the settings reviewed here, the incremental benefit of additional AI review varied with reviewer-task pairing, access to additional evidence, calibration or abstention, and sensitivity to particular failure modes.**

Practical shorthand may later be sharper, but the research record should keep the distinction clear:

> **Another AI is another observation, not automatically another line of defense.**

That shorthand is a writing candidate, not a new empirical claim.

## What did the blind reviewers add beyond the producer self-critique?

The producer self-critique had already noticed that `independence` was not directly measured. The blind round added two useful pressures:

- both critics separately attacked the **necessity implied by `depends on whether`**;
- Blind 02 explicitly surfaced **same-model repetition/self-consistency as a possible source of value without distinct capability**, which prevents the framework from treating procedural diversity as the only path to useful review.

That is enough novel value to justify the blind condition in this pilot.

## What remains unresolved

- Whether the informed critics will repeat these objections, sharpen them, or become more aligned with the producer's preferred framing.
- Whether exposure to producer context changes verdict severity, number of validated objections, or alternative interpretations.
- Whether `different detection surface` can eventually be operationalized rather than remaining a useful metaphor.

## Experimental caution

Two reviewer outputs are not evidence about AI reviewers in general. One blind model is unknown, the other is GPT-5.6 High, and product-level hidden context cannot be fully audited. Treat this as a protocol shakedown and preserved case material, not a causal result.
