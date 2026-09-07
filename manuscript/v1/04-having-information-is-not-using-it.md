# 4. Having the information is not the same as using it

One of the stranger failures in this project happened after we had already built a source ledger, evidence records, review states, and a fairly obsessive trail of receipts.

A later framework-blind discovery run surfaced a useful paper by Cui and colleagues on generative AI and software developers.

We checked the repository.

The paper was already there.

It had a source record. We had found it earlier. We had simply never progressed it into reviewed evidence.

Nothing was missing in the ordinary sense. The information existed inside the project and still failed to affect the synthesis when it mattered.

That project miss captures the problem in one sentence: **information that exists is not necessarily information that controls the work.**

## Capacity, retrieval, and use are different things

A large context window tells you how much material a model can accept. It does not tell you how effectively every part of that material will be used.

Liu and colleagues showed this in long-context experiments where performance often varied with the position of relevant information. The exact pattern came from older model generations and should not be projected mechanically onto current systems. The design lesson survives the version change: **capacity is not attention, and attention is not reliable use.**

Noise makes the problem harsher. NoisyBench tested reasoning systems across eleven datasets with random documents, irrelevant chat history, and hard-negative distractors. The authors reported substantial degradation in evaluated conditions, with some drops reaching as high as 80%.

The exact number is benchmark-specific. The important point is this: plausible distractors can actively compete with the information you wanted the system to use.

Several agentic workflows in the same study also degraded under noisy conditions even when they helped under clean ones. More scaffolding did not automatically wash bad state out of the workflow before it propagated.

## Retrieval can succeed while resolution fails

Persistent memory makes the state-conflict problem explicit.

The STALE benchmark evaluated long-term-memory systems across 400 expert-validated conflict scenarios and 1,200 queries. Later observations invalidated earlier memories, and downstream questions tested whether the system could adapt to the newer state.

Evaluated systems often retrieved the updated evidence and still accepted outdated premises embedded in later queries. The best evaluated model reached 55.2% overall accuracy on the benchmark.

That number is not a production failure rate for every memory product. The result matters because it separates two operations people often collapse together:

> **Finding the update is not the same as letting the update win.**

When old and new state coexist, something has to resolve which one controls the answer.

## Four jobs that get mislabeled as `the model had the information`

- **Availability:** could the system access the information at all?
- **Retrieval:** was the relevant item surfaced for this task?
- **Retention:** did it persist across time?
- **Resolution:** when state conflicts, which version actually controlled the decision?

A workflow can succeed at the first three and still fail at the fourth.

Our Cui miss was even more basic. The source was retained and discoverable, but it never entered the reviewed-evidence path used for synthesis. Storage existed; workflow participation did not.

That distinction gets more important as projects accumulate source versions, earlier conclusions, rejected ideas, human corrections, model-generated intermediates, and assumptions that were once true and later became stale.

## Provenance makes state inspectable

Provenance does not solve the state problem by itself. What it can do is make the problem traceable.

Which source version fed this claim? Which decision replaced the old one? Which artifact is historical and which one is still authoritative? When the answer changes, can we tell whether the evidence changed or only the model output did?

Those are exactly the questions persistent work starts producing.

The long-context, noise, and memory studies do not validate this project's exact ledger design. They do establish the failure modes that make state control worth treating as a first-class problem.

When a result looks wrong, `did the correct information exist somewhere?` is too weak. Ask:

- Was it available?
- Was it surfaced?
- What competed with it?
- Was newer state supposed to supersede something older?
- Which premise actually controlled the result?

Maybe the fix is retrieval. Maybe it is less noisy context. Maybe it is explicit invalidation. Maybe the information was present and the model reasoned badly anyway.

Those are different failures, which means they need different fixes.

The core claim is direct:

> **Information being available, retained, or retrieved is not equivalent to reliable use of the relevant and current information.**

For persistent work, `Can the model see it?` is the beginning of the state question.

**Which state is actually in control?** is the one that matters.
