# EXP-0002 Run Log

## Pilot target

- Claim: `CLM-0001`
- Date started: 2026-09-05
- Purpose: protocol shakedown before treating blind-vs-informed review as a generalizable experiment

| Condition | Status | Reviewer | Prior project reasoning visible? | Result artifact |
|---|---|---|---:|---|
| Producer self-critique | complete | GPT-5.6 Sol, same producing conversation | yes | `reviews/REV-0002-clm-0001-producer-self-critique.md` |
| Blind critic | pending | fresh model session | no | pending |
| Informed critic | pending | fresh model session | yes, via controlled appendix | pending |

## Changes already caused by the correlated baseline

The producer self-critique changed the claim before either independent condition ran:

1. It identified that `independence` was not directly measured by most of the evidence.
2. It separated adjacent evidence (judge instability, reviewer accuracy, debate efficiency) from direct evidence about review diversity.
3. It removed the temptation to add `different incentives` as a mechanism because the current EVD packet does not support it.
4. It reframed the practitioner claim around **when a second AI call deserves to count as verification**.

This is useful, but it is **not independent evidence that the revised claim is correct**. The producer found problems in its own wording while sharing all of the same framing.

## Measurement debt

Exact elapsed synthesis/review time and token cost were not captured from the beginning of this pilot, so they are intentionally marked unavailable rather than reconstructed from memory.

For later claim pilots, start the EXP-0001 cost log before synthesis begins.