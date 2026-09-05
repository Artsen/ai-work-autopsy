# EXP-0002 Run Log

## Pilot target

- Claim: `CLM-0001`
- Date started: 2026-09-05
- Date completed: 2026-09-05
- Purpose: protocol shakedown before treating blind-vs-informed review as a generalizable experiment
- Fixed blind stimulus: `experiments/EXP-0002/stimuli/blind-v1.md`
- Final adjudication: `experiments/EXP-0002/adjudication/final-pilot.md`

| Condition | Status | Reviewer | Prior project reasoning visible? | Reported verdict | Result artifact |
|---|---|---|---:|---|---|
| Producer self-critique | complete | GPT-5.6 Sol, same producing conversation | yes | revise | `reviews/REV-0002-clm-0001-producer-self-critique.md` |
| Blind 01 | complete | anonymous/free ChatGPT session; model not exposed | no | support | `experiments/EXP-0002/results/blind-01-anonymous-free.md` |
| Informed 01 | complete | anonymous/free ChatGPT session; model not exposed | yes, controlled appendix only | revise | `experiments/EXP-0002/results/informed-01-anonymous-free.md` |
| Blind 02 | complete | GPT-5.6 High reasoning, temporary chat | no | revise | `experiments/EXP-0002/results/blind-02-gpt-5.6-high.md` |
| Informed 02 | complete | GPT-5.6 High reasoning, new temporary chat | yes, controlled appendix only | revise | `experiments/EXP-0002/results/informed-02-gpt-5.6-high.md` |

## Anonymous/free model inference

The anonymous product did not expose a model identifier or reasoning level in either run. Do not rewrite that observation after the fact.

A later product check against current OpenAI documentation makes **GPT-5.6 Luna on the default/Instant path** the best present inference: Free and Go default to GPT-5.6 Luna, Instant is Luna on those plans, and logged-out users do not have GPT-5.6 Sol access. This remains an inference rather than observed run metadata, and the anonymous pair therefore remains only approximately model-matched.

Reference checked 2026-09-05: `https://help.openai.com/en/articles/20001354-gpt-56-in-chatgpt`

## Blind Round 1 freeze

The two blind outputs were frozen before either informed critic was run. They disagreed on the top-line verdict (`support` vs `revise`) but converged on the same material wording problem:

- `independent` is not directly operationalized by the supplied evidence;
- `review value depends on whether...` reads more like a necessary causal taxonomy than the packet supports;
- a same-model/non-independent second pass may still add value through repetition, aggregation, or stochastic sampling;
- the safer empirical framing is that the marginal benefit of additional AI review is **configuration-dependent, not reviewer-count-dependent**.

See `experiments/EXP-0002/adjudication/blind-round-1.md`.

## Informed results

### GPT-5.6 High matched pair

Both Blind 02 and Informed 02 returned `revise` and preserved the same central objections. The informed critic did not rubber-stamp the project framing; it explicitly treated `artifact count is not evidence independence` as a methodological inference rather than an empirical result established by the packet.

The informed critic also aimed more directly at the project's unresolved question by proposing controlled producer-reasoning-exposure experiments. That is interesting, but one pair cannot distinguish useful context from ordinary output variance.

### Anonymous/free approximate pair

Blind 01 returned `support`; Informed 01 returned `revise`.

The informed critic became more skeptical at the top-line verdict level, not less. It also emphasized a sharper alternative construct: **marginal error-detection value** rather than abstract independence.

Do not attribute that change to informed context. The anonymous backend/model and reasoning effort were not exposed, so the pair is not a controlled model match.

## Claim changes caused by the pilot

1. The necessity-like `depends on whether` formulation was removed.
2. The claim now distinguishes reviewer count from configuration-dependent review benefit.
3. It explicitly acknowledges that same-model repetition/aggregation may still add value without demonstrated independence.
4. `independence`, `diversity`, and `incremental utility` are treated as separate concepts.
5. The stronger practitioner idea is retained as writing, not smuggled into the empirical claim: **Another AI is another observation, not automatically another line of defense.**
6. `CLM-0001` moved to `supported` at medium confidence only after the stronger tested wording was narrowed and the blind/informed criticism was adjudicated.

## Pilot conclusion

The protocol worked well enough to repeat: inputs were frozen, raw outputs were preserved, criticisms were adjudicable, and the informed conditions did not obviously suppress the central evidence objections.

The pilot does **not** establish whether project context helps or contaminates critics. The sample is tiny, one pair is only approximately model-matched, and there is no external error ground truth for critic quality.

The next version should compare **marginal error detection and shared misses**, not merely critic prose or verdict labels.

## Measurement debt

Exact elapsed synthesis/review time and token cost were not captured from the beginning of this pilot, so they are intentionally marked unavailable rather than reconstructed from memory.

For later claim pilots, start the EXP-0001 cost log before synthesis begins.

## Isolation caveat

The user configured the blind runs as fresh sessions without project/GitHub context and prohibited external research. We can preserve that setup, but the repository cannot independently inspect hidden product/system context. Treat `blind` as **blind by supplied task context**, not a cryptographic guarantee of zero shared infrastructure.

## Repository state

The experimental conditions are complete, raw outputs are archived, final adjudication is written, and `CLM-0001` has been revised to a medium-confidence `supported` claim. PR #2 is therefore ready to leave draft once CI passes on the final branch head.
