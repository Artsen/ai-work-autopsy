# 4. Having the information is not the same as using it

One of the stranger failures in this project happened after we had already built a source ledger, evidence records, review states, and a fairly obsessive trail of receipts.

A later framework-blind discovery run surfaced a useful paper by Cui and colleagues on generative AI and software developers.

We checked the repository.

The paper was already there.

It had a source record. We had found it earlier. We had simply never progressed it into reviewed evidence.

Nothing was missing in the ordinary sense. The information existed inside the project and still failed to affect the synthesis when it mattered.

That anecdote is not external proof. It is a good example of the problem this chapter cares about: information can be present without becoming controlling state.

## Capacity, retrieval, and use are different things

A large context window tells you how much material a model can accept. It does not certify uniform use of everything inside it.

Liu and colleagues showed this in long-context experiments where performance often varied with the position of relevant information. Their evaluated models included older systems such as GPT-3.5-Turbo and Claude 1.3, so the exact positional pattern should not be projected unchanged onto current frontier models. The durable boundary is narrower: **capacity is not evidence of uniform use**.

Noise adds another problem. NoisyBench tested reasoning systems across eleven datasets with random documents, irrelevant chat history, and hard-negative distractors. The authors reported substantial degradation in evaluated conditions, with some drops reaching as high as 80%.

That number is benchmark-specific and version-sensitive, but it punctures the comforting idea that irrelevant context is merely dead weight. Plausible distractors can compete with useful state.

Several agentic workflows in the same study also degraded under noisy conditions even when they helped under clean ones. That finding does not isolate one universal mechanism, and it comes from the same source as the other NoisyBench results. It is still enough to show that adding scaffolding does not guarantee contaminated state will be cleaned up before it propagates.

## Retrieval can succeed while resolution fails

Persistent memory gives us a cleaner state-conflict example.

The STALE benchmark evaluated long-term-memory systems across 400 expert-validated conflict scenarios and 1,200 queries. Later observations invalidated earlier memories, and the downstream questions tested whether the system could resist stale premises and adapt to the newer state.

Evaluated systems often retrieved the updated evidence and still accepted outdated premises embedded in later queries. The best evaluated model reached 55.2% overall accuracy on the benchmark.

That is not a production failure rate for ChatGPT Projects, enterprise knowledge bases, or whatever memory system someone deploys next year. It establishes a smaller but important point: **retrieving an update does not guarantee that the update wins**.

When old and new state coexist, a system needs some way to resolve which one should control the answer.

## Four jobs that are easy to blur together

`The model had the information` can hide several different questions:

- **Availability:** could the system access the information at all?
- **Retrieval:** was the relevant item surfaced for this task?
- **Retention:** did it persist across time?
- **Resolution:** when state conflicts, which version actually controlled the decision?

A workflow can succeed at the first three and still fail at the fourth.

Our Cui miss was even simpler. The source was retained and discoverable, but it had not entered the reviewed-evidence path used for synthesis. Storage existed; workflow participation did not.

That distinction becomes increasingly useful as projects accumulate source versions, earlier conclusions, rejected ideas, human corrections, model-generated intermediates, and assumptions that were once true and later became stale.

The external studies above do not directly test a months-long research repository like this one. The repo supplies the project example; the literature supplies narrower failure modes that make the example less surprising.

## Provenance helps locate state problems; it does not solve them

Provenance can tell you which source, version, decision, or review state a conclusion depended on. If an old decision is superseded, that relationship can preserve the history without treating the old decision as current guidance.

Those are engineering choices in this project. The long-context and memory studies do not validate our exact ledger or invalidation rules.

That boundary matters because `we built provenance` can otherwise become another magical phrase.

When a result looks wrong, `did the correct information exist somewhere?` is often too weak a debugging question. Ask instead:

- Was the relevant information available?
- Was it surfaced for the task?
- What competed with it?
- Was newer state supposed to supersede something older?
- Which premise actually controlled the decision?

Maybe the fix is retrieval. Maybe it is less noisy context. Maybe it is explicit invalidation. Maybe the information was present and the model reasoned badly anyway.

Those are different failure classes.

The chapter's empirical boundary is correspondingly modest:

> **Information being available, retained, or retrieved is not equivalent to reliable use of the relevant and current information.**

For persistent work, `Can the model see it?` is only part of the state question. The more useful question is which state is actually in control, and whether the workflow can notice when that state has gone stale.