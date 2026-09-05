# CLM-0003 — Information availability is not reliable use

```yaml
id: CLM-0003
claim: >
  Information being available, retained, or retrieved should not be treated as equivalent to reliable use of the
  relevant and current information. In the reviewed benchmarks, long-context use varied with the position of relevant
  information, plausible distractors reduced performance, several agentic workflows degraded under noisy conditions,
  and persistent-memory systems often accepted stale premises despite newer evidence. These are distinct failure modes
  rather than one mechanism; together they support treating context composition and state resolution as explicit design
  concerns without assuming that either more or less context is inherently better.
status: supported
scope: >
  The reviewed long-context retrieval/QA, controlled noisy-context reasoning and agentic benchmarks, and persistent-memory
  conflict benchmark represented by EVD-0010 and EVD-0024 through EVD-0026. This does not claim that real accumulated
  project state was directly studied, that context quantity is a common causal variable, that current models share identical
  positional behavior, or that one context-management intervention solves all of the observed failures.
confidence: medium

supporting_evidence:
  - EVD-0010
  - EVD-0024
  - EVD-0025
  - EVD-0026
supporting_sources: []
counterevidence: []
field_evidence: []

assumptions:
  - "The four EVDs can support an abstract distinction between information availability/retention/retrieval and reliable use while remaining visibly separate empirical objects."
  - "A practitioner can treat composition and state resolution as design concerns without claiming that the cited studies validated one specific architecture or remedy bundle."

caveats:
  - "EVD-0010 evaluates older model generations; exact positional effects may differ in current frontier systems."
  - "EVD-0024 and EVD-0025 come from the same NoisyBench source and are not independent replications."
  - "Constructed distractors in NoisyBench are not identical to naturally accumulated project context."
  - "EVD-0025 directly establishes worse performance for several tested agentic workflows under noisy conditions; propagation, overtrust, and contaminated routing are reported explanatory interpretations rather than one experimentally isolated causal mechanism."
  - "EVD-0026 studies persistent-memory conflict, not repositories or longitudinal real-world project state."
  - "The evidence establishes failure modes more directly than it establishes the effectiveness of selection, ordering, invalidation, provenance, or other proposed remedies."
  - "More context can be useful when it adds relevant information the model can use; the claim is not anti-long-context or pro-minimization."

what_would_change_our_mind:
  - "Robust evidence that current systems reliably use relevant and current information despite position, plausible distractors, noisy multi-step state, and stale conflicting memory across matched realistic workflows."
  - "Evidence that the cross-study availability-versus-use abstraction obscures important differences enough that keeping one umbrella claim causes worse predictions or design decisions than separating the findings."
  - "Evidence that passive accumulation/retrieval is as reliable as explicit information arbitration under the failure conditions represented here."

wording_risks:
  causal: false
  quantitative: false
  universalizing: false
  time_sensitive: true

synthesis_provenance:
  actor: mixed
  model: "GPT-5.6 Sol"
  run_id: "current ChatGPT project conversation; no stable exported run ID recorded"
  context_pack: "EVD-0010, EVD-0024, EVD-0025, EVD-0026; REV-0005; EXP-0004 matched blind/informed review"
  synthesized_at: "2026-09-05"

reviews:
  - actor: model
    model: "GPT-5.6 Sol"
    run_id: "current producing project conversation"
    blind_to_prior_reasoning: false
    criteria: "producer self-critique against EVD scope, mechanism, remedy, and framework fit"
    result: revise
    reviewed_at: "2026-09-05"
  - actor: model
    model: "GPT-5.6 High reasoning"
    run_id: "EXP-0004 blind-01"
    blind_to_prior_reasoning: true
    criteria: "objection-first evidence audit using frozen EVD packet"
    result: revise
    reviewed_at: "2026-09-05"
  - actor: model
    model: "GPT-5.6 High reasoning"
    run_id: "EXP-0004 informed-01"
    blind_to_prior_reasoning: false
    criteria: "same frozen evidence audit plus controlled project/producer appendix"
    result: revise
    reviewed_at: "2026-09-05"

used_in: []
last_reviewed: "2026-09-05"
notes:
  - "Third claim-synthesis pilot."
  - "The frozen candidate used `accumulated project state`, `noisy state propagated`, and a bundled selection/ordering/invalidation recommendation. External review narrowed all three."
  - "The informed critic returned top-line verdict `split`; adjudication records this as revise because the final decision retained one explicitly abstract claim and separated empirical sub-findings in prose rather than creating three new ledger records."
  - "The central cross-study synthesis is availability/retention/retrieval versus reliable use, not `more context is bad`."
```

## What the evidence actually says

This claim now deliberately separates the empirical sub-findings instead of pretending `context` is one experimental object.

### Prompt and retrieved context

`EVD-0010` shows that information fitting inside a context window does not guarantee uniform use of it: relevant information was often used differently depending on position, and one retrieval case showed diminishing gains after saturation.

`EVD-0024` shows a different failure mode: plausible irrelevant or misleading context can reduce performance rather than merely increase token cost.

### Agentic workflows

`EVD-0025` shows that several tested tool-using workflows that improved clean-condition performance performed worse than their underlying reasoning-model baselines under noisy conditions.

The observed result is the degradation. `Error propagation`, `overtrust`, and `contaminated routing` are reported explanations for that pattern, not one isolated causal mechanism that this claim treats as proven.

### Persistent memory

`EVD-0026` shows that retrieval of newer evidence does not guarantee successful state resolution. Evaluated memory systems could still accept stale premises after updates.

That does not prove that a Git repository, a ChatGPT Project, or ordinary long-running workplace state behaves identically.

## The synthesis

The commonality is intentionally abstract:

> **Availability is not use. Retrieval is not resolution.**

A system can possess the relevant information and still fail to prioritize, discriminate, integrate, or supersede it correctly.

That is enough to make context composition and state resolution legitimate design concerns. It is **not** enough to claim that less context is better, that storage itself is the problem, or that selection + ordering + invalidation is one experimentally validated architecture.

## Framework consequence

This evidence does not belong neatly to one framework box.

- prompt/retrieval composition is most naturally part of `GROUND`;
- persistent-state supersession and conflict resolution are naturally part of `COMPOUND`;
- multi-step noisy-state failures also touch `VERIFY` and workflow design.

That boundary is useful. If the framework has to pretend these are one thing to keep the acronym tidy, the acronym loses.
