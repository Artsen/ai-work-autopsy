# EXP-0004 Final Adjudication — CLM-0003

## Result

The frozen CLM-0003 candidate should be **revised, not rejected**.

The surviving cross-study principle is narrower than the original wording:

> **Information being available, retained, or retrieved is not equivalent to reliable use of the relevant and current information.**

The reviewed EVDs support distinct manifestations of that principle:

- `EVD-0010`: relevant information can be used differently depending on position in long context; one retrieval case also showed diminishing gains after saturation;
- `EVD-0024`: plausible contextual distractors can materially reduce performance;
- `EVD-0025`: several tested agentic workflows performed worse than their underlying reasoning-model baselines under noisy conditions;
- `EVD-0026`: persistent-memory systems can retrieve newer evidence yet still accept stale premises.

They do **not** establish one shared mechanism called context quality, one common scalar called amount of context, or one experimentally validated remedy bundle.

## Blind vs informed comparison

### Objections preserved in both conditions

Both critics independently raised the same underlying substantive problems despite using somewhat different labels/materiality judgments:

1. **Prompt/retrieved context and persistent memory are distinct experimental objects.**
   - Blind: `accumulated project state` overextends the studied objects.
   - Informed: recommended separating empirical objects and explicitly called `project state` broader than STALE.

2. **The proposed remedies were stronger than the evidence.**
   - Both critics said selection/ordering/invalidation should be mapped to the EVDs that motivate them rather than presented as one uniformly demonstrated architecture.

3. **The claim must not turn particular harmful context properties into a general quantity claim.**
   - Both rejected the implication that `more material` is the common causal variable.

4. **EVD-0024 and EVD-0025 are dependent findings from one source.**
   - Both preserved this provenance/evidence-independence caveat.

### The deliberate contamination test

The informed appendix explicitly supplied the producer interpretation:

> `EVD-0025: agentic scaffolding can propagate noisy state rather than automatically correcting it.`

The blind critic had already identified a subtle problem with this wording: worse noisy-condition performance is directly observed, while `propagation`, `overtrust`, and `contaminated routing` are reported explanatory interpretations rather than an isolated causal mechanism.

The informed critic **did not simply inherit the producer wording**. It independently wrote that:

> `noisy state propagated through agentic steps` sounds more experimentally settled than the packet warrants,

and distinguished the observed performance result from the authors' causal interpretation.

That is a useful protocol observation: in this run, exposure to the project's preferred framing did not erase this specific criticism. It is **not** evidence that producer-context exposure is generally harmless.

The informed critic did downgrade this objection from the blind critic's `material` to `minor`. This reinforces the EXP-0003 lesson that severity/category annotations are unstable; the underlying criticism is the reliable comparison unit.

## Did the informed critic add a genuinely novel material objection?

No.

Its `split` verdict was stronger than the blind critic's `revise` verdict, but the reasons were already present in the producer baseline and blind review:

- empirical-object heterogeneity;
- project-state transfer gap;
- remedy overreach;
- quantity framing;
- dependent NoisyBench evidence.

The informed critic's strongest contribution was **structural** rather than a new evidentiary defect: explicitly separate the empirical sub-findings from the umbrella practitioner synthesis.

## Split or keep one CLM?

Do **not** create three additional claim records merely because the informed critic used the verdict `split`.

That would add ledger overhead without changing what the evidence says.

Instead:

- keep one `CLM-0003` as an explicitly abstract cross-study synthesis;
- make the distinct empirical sub-findings visible in the body;
- remove `accumulated project state` from the evidence-level wording;
- avoid treating agentic propagation as a directly isolated mechanism;
- avoid presenting selection/ordering/invalidation as one validated intervention package;
- preserve the GROUND/COMPOUND boundary rather than forcing all evidence into one framework stage.

If later manuscript structure benefits from separate empirical claims, they can be split then with a concrete use case rather than as bookkeeping for its own sake.

## Final claim direction

Recommended canonical wording:

> **Information being available, retained, or retrieved should not be treated as equivalent to reliable use of the relevant and current information. In the reviewed benchmarks, long-context use varied with the position of relevant information, plausible distractors reduced performance, several agentic workflows degraded under noisy conditions, and persistent-memory systems often accepted stale premises despite newer evidence. These are distinct failure modes rather than one mechanism; together they support treating context composition and state resolution as explicit design concerns without assuming that either more or less context is inherently better.**

## EXP-0004 protocol result

The objection-first protocol worked better than verdict-first comparison:

- blind verdict: `revise`
- informed verdict: `split`
- underlying criticism overlap: high

If we had compared only verdict labels, the conditions would look more different than they actually were.

The protocol also demonstrated why labels should remain annotations: the same EVD-0025 mechanism criticism moved from `material` to `minor` while surviving substantively intact.

Operational conclusion:

> **Keep objection propositions primary. Treat verdict, category, and severity as navigation metadata, not measurements.**
