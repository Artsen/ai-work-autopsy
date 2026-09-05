# CLM-0003 — Context capacity is not reliable grounding

```yaml
id: CLM-0003
claim: >
  Context-window capacity and accumulated project state should not be treated as equivalent to reliable grounding.
  Across the reviewed evidence, performance or state resolution degraded when relevant information was poorly positioned,
  context contained plausible distractors, noisy state propagated through agentic steps, or newer evidence conflicted with
  stale memory. These results support treating context selection, ordering, and invalidation as active design problems rather
  than assuming that retaining or supplying more material is harmless.
status: proposed
scope: >
  Long-context retrieval/QA, controlled noisy-context reasoning and agentic benchmarks, and persistent-memory conflict
  benchmarks represented by EVD-0010 and EVD-0024 through EVD-0026. This is not a claim that long context is generally
  harmful, that a specific token count is too large, or that all four failure modes share one causal mechanism.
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
  - "Position sensitivity, distractor sensitivity, agentic noise propagation, and stale-memory acceptance can be usefully synthesized as failures of reliable context/state use without pretending they are the same mechanism."
  - "The evidence can motivate active context management as a design problem even though it does not directly compare every proposed management technique."

caveats:
  - "EVD-0010 evaluates older model generations; exact positional effects may differ in current frontier systems."
  - "EVD-0024 and EVD-0025 come from the same NoisyBench source and should not be counted as independent replications."
  - "Constructed distractors in NoisyBench are not identical to naturally accumulated project context."
  - "EVD-0026 studies persistent-memory conflict, not ordinary single-prompt context."
  - "The current evidence shows failure modes more directly than it proves that selection, ordering, or invalidation interventions will fix them."
  - "More context can be useful when it adds relevant information that the model can use; the claim is not anti-long-context."

what_would_change_our_mind:
  - "Robust evidence that modern systems reliably use relevant information regardless of position, plausible distractors, or stale conflicting state across realistic workflows."
  - "Evidence that passive context accumulation performs as well as or better than selective/invalidation-aware context management across matched tasks without adding important failure modes."
  - "Evidence that the proposed umbrella of context/state management obscures more than it clarifies and should be split into separate claims."

wording_risks:
  causal: false
  quantitative: false
  universalizing: true
  time_sensitive: true

synthesis_provenance:
  actor: mixed
  model: "GPT-5.6 Sol"
  run_id: "current ChatGPT project conversation; no stable exported run ID recorded"
  context_pack: "EVD-0010, EVD-0024, EVD-0025, EVD-0026; current GROUND/COMPOUND hypotheses"
  synthesized_at: "2026-09-05"

reviews: []
used_in: []
last_reviewed: "2026-09-05"
notes:
  - "Third claim-synthesis pilot."
  - "Initial wording intentionally tests whether `context management` is a legitimate synthesis or another umbrella that hides unlike mechanisms."
```

## Why this claim matters

Large context windows make it tempting to treat `fits in the prompt` as synonymous with `the model is grounded in it`.

The evidence we have points to several different ways that can fail:

- relevant information can be harder to use depending on where it appears;
- plausible distractors can actively misdirect reasoning;
- agentic loops can reintroduce and amplify contaminated state;
- persistent memory can retrieve newer evidence while still accepting a stale premise.

Those are not one mechanism. The claim under test is whether they justify one practical conclusion:

> **Context is state to manage, not storage to maximize.**

That line is intentionally stronger than the raw studies. The review phase needs to decide whether it is useful compression or framework-shaped bullshit.
