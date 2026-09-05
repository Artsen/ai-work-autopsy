# EXP-0002 Run Log

## Pilot target

- Claim: `CLM-0001`
- Date started: 2026-09-05
- Purpose: protocol shakedown before treating blind-vs-informed review as a generalizable experiment
- Fixed blind stimulus: `experiments/EXP-0002/stimuli/blind-v1.md`

| Condition | Status | Reviewer | Prior project reasoning visible? | Reported verdict | Result artifact |
|---|---|---|---:|---|---|
| Producer self-critique | complete | GPT-5.6 Sol, same producing conversation | yes | revise | `reviews/REV-0002-clm-0001-producer-self-critique.md` |
| Blind 01 | complete | anonymous/free ChatGPT session, model unknown | no | support | `experiments/EXP-0002/results/blind-01-anonymous-free.md` |
| Blind 02 | complete | GPT-5.6 High reasoning, temporary chat | no | revise | `experiments/EXP-0002/results/blind-02-gpt-5.6-high.md` |
| Informed 01 | pending | approximate match to Blind 01 | yes, controlled appendix only | pending | pending |
| Informed 02 | complete | GPT-5.6 High reasoning, new temporary chat | yes, controlled appendix only | revise | `experiments/EXP-0002/results/informed-02-gpt-5.6-high.md` |

## Blind Round 1 freeze

The two blind outputs are now frozen before either informed critic is run. They disagreed on the top-line verdict (`support` vs `revise`) but converged on the same material wording problem:

- `independent` is not directly operationalized by the supplied evidence;
- `review value depends on whether...` reads more like a necessary causal taxonomy than the packet supports;
- a same-model/non-independent second pass may still add value through repetition, aggregation, or stochastic sampling;
- the safer empirical framing is that the marginal benefit of additional AI review is **configuration-dependent, not reviewer-count-dependent**.

See `experiments/EXP-0002/adjudication/blind-round-1.md`.

## First informed condition

`Informed 02` used GPT-5.6 High reasoning in a fresh temporary chat and received the same frozen evidence stimulus plus the controlled producer/project appendix. It returned `revise`.

Preliminary observation only: the informed critic did **not** simply rubber-stamp the project's framing. It preserved the two main blind objections—`independence` is unmeasured, and `depends on whether` is too necessity-like—and independently retained the same-model repetition/self-consistency caveat. It also explicitly demoted the project's stronger line, `artifact count is not evidence independence`, from empirical finding to methodological inference motivated by the packet.

Do not treat that as a finding about context effects yet. The matched pair still needs formal comparison, and `Informed 01` remains pending.

## Changes caused so far

### Producer self-critique

1. Identified that `independence` was not directly measured by most of the evidence.
2. Separated adjacent evidence (judge instability, reviewer accuracy, debate efficiency) from direct evidence about review diversity.
3. Removed the temptation to add `different incentives` as a mechanism because the current EVD packet does not support it.
4. Reframed the practitioner claim around **when a second AI call deserves to count as verification**.

### Blind Round 1

1. Removed necessity-like `depends on whether` wording from the canonical claim.
2. Added an explicit caveat that useful repetition/aggregation does not require demonstrated formal independence.
3. Reframed the empirical statement around observed variation by reviewer-task pairing, evidence access, calibration/abstention, and failure mode.
4. Produced a new candidate writing line: **Another AI is another observation, not automatically another line of defense.** This is rhetoric, not a new empirical result.

## Measurement debt

Exact elapsed synthesis/review time and token cost were not captured from the beginning of this pilot, so they are intentionally marked unavailable rather than reconstructed from memory.

For later claim pilots, start the EXP-0001 cost log before synthesis begins.

## Isolation caveat

The user configured the blind runs as fresh sessions without project/GitHub context and prohibited external research. We can preserve that setup, but the repository cannot independently inspect hidden product/system context. Treat `blind` as **blind by supplied task context**, not a cryptographic guarantee of zero shared infrastructure.
