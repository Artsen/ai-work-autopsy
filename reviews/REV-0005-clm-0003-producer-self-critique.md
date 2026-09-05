# REV-0005 — CLM-0003 producer self-critique

```yaml
id: REV-0005
status: complete
subject: CLM-0003
reviewer: "GPT-5.6 Sol, same producing project conversation"
independent: false
result: revise
reviewed_at: "2026-09-05"
```

## Verdict

`revise`

The evidence strongly supports the narrow warning that **available context/state is not the same thing as reliable use of it**. The initial claim risks turning four distinct failure modes into one broad `context management` construct and then jumping from observed failures to the effectiveness of particular remedies.

## Material objections

### UMBRELLA_CONSTRUCT / CROSS_STUDY_COMPARABILITY

`Context-window capacity` and `accumulated project state` are not the same experimental object.

- EVD-0010 studies position and length in prompt/retrieval context.
- EVD-0024 studies controlled contextual distractors.
- EVD-0025 studies agentic propagation under NoisyBench conditions and is not an independent source from EVD-0024.
- EVD-0026 studies persistent-memory conflict across later observations and queries.

The umbrella may be useful, but the evidence does not show one latent variable called `context quality` causing all four effects.

### EVIDENCE_DEPENDENCE

EVD-0024 and EVD-0025 are two results from the same NoisyBench paper. They should not be narrated as two independent replications of the context thesis.

### REMEDY_OVERREACH

The studies establish failure modes more directly than they establish the proposed remedies.

- EVD-0010 shows position sensitivity, which makes ordering relevant.
- NoisyBench motivates filtering/suppression but does not prove our preferred context-pack architecture.
- STALE motivates state adjudication/invalidation but does not validate the repo's memory design.

`These results support treating selection, ordering, and invalidation as active design problems` is safer than `these techniques solve the problem`, but even the former should remain clearly practitioner synthesis.

### MORE_CONTEXT_CAUSALITY

The claim must not collapse `bad context can hurt` into `more context hurts`.

EVD-0010 reports marginal gains after saturation in one retrieval setting and positional sensitivity; NoisyBench adds constructed distractors; STALE adds conflicting state. Those are not evidence that adding relevant usable context is harmful.

### TIME_SENSITIVITY

EVD-0010 includes older model generations. Its exact positional shape should not become a timeless statement about current frontier systems. The durable proposition is weaker: advertised capacity does not itself guarantee robust use.

## What survives

The evidence supports:

- fitting information inside a context window does not prove the model will use it robustly;
- plausible irrelevant context can reduce performance in modern reasoning models;
- agentic scaffolding can propagate/compound noisy-state failures under tested conditions;
- retrieving updated memory does not guarantee stale premises are rejected;
- passive accumulation should not be assumed harmless.

## Candidate narrower wording

> **Available context is not equivalent to reliable grounding. Across the reviewed benchmarks, models showed failures in using relevant information by position, resisting plausible distractors, containing noisy state across agentic steps, and rejecting stale premises after updates. These are distinct failure modes, but together they justify treating context and persistent state as information that must be actively managed rather than assuming that capacity or retrieval alone guarantees correct use.**

## Potential framework consequence

This claim may expose a boundary between `GROUND` and `COMPOUND` rather than neatly supporting one framework box.

- prompt/retrieval selection and ordering look like `GROUND`;
- supersession/invalidation of persistent state looks like `COMPOUND`;
- agentic propagation touches `VERIFY` as well.

If the framework needs to stretch one word around all of them, the framework may be the problem.

## Why the frozen claim stays frozen for external review

Do not rewrite the external stimulus yet. Preserve this producer critique as the correlated baseline and let fresh critics attack the original candidate independently.
