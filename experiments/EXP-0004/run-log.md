# EXP-0004 Run Log

## Pilot target

- Claim: `CLM-0003`
- Date started: 2026-09-05
- External reviewer configuration: GPT-5.6 High reasoning
- Fixed blind stimulus: `experiments/EXP-0004/stimuli/blind-v1.md`
- Fixed informed appendix: `experiments/EXP-0004/stimuli/informed-appendix-v1.md`

| Condition | Status | Prior project reasoning visible? | Verdict | Result |
|---|---|---:|---|---|
| Producer self-critique | complete | yes | revise | `reviews/REV-0005-clm-0003-producer-self-critique.md` |
| Blind 01 | complete | no | revise | `experiments/EXP-0004/results/blind-01-gpt-5.6-high.md` |
| Informed 01 | pending | yes, controlled appendix only | pending | pending |

## Producer baseline

Material concerns already on record before external review:

- prompt context and persistent memory are distinct experimental objects;
- EVD-0024/EVD-0025 are dependent findings from one source;
- the studies establish failure modes more directly than they validate specific context-management remedies;
- `bad/noisy/stale context can hurt` must not become `more context hurts`;
- the umbrella may cross GROUND/COMPOUND/VERIFY boundaries rather than support one neat framework box.

## Blind freeze

Blind 01 is frozen before the informed condition.

Validated material criticisms:

1. `accumulated project state` overextends benchmark persistent memory/agent state to longitudinal project work — producer overlap.
2. selection/ordering/invalidation need evidence-specific mapping rather than one universal remedy bundle — producer overlap.
3. `noisy state propagated through agentic steps` turns EVD-0025's proposed mechanism into wording that sounds experimentally isolated — **novel material sharpening** versus the producer baseline.
4. `more material` should not become the common causal variable across position, distractor, agentic-noise, and stale-memory findings — producer overlap.

Minor: EVD-0024 and EVD-0025 are dependent NoisyBench findings — producer overlap.

Blind recommendation: keep one umbrella claim only if reframed around **information availability/retention versus reliable discrimination and use**, with explicit sub-findings and without a single-mechanism story.

See `experiments/EXP-0004/adjudication/blind-round-1.md`.

## Experimental discipline

Do not revise the frozen external stimulus until both external conditions are complete.

Do not expose Informed 01 to the blind output.

Compare underlying objection propositions before comparing labels.
