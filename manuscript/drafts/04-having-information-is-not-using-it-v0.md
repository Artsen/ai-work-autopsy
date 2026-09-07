# 4. Having the information is not the same as using it

Status: **prose pilot V0 — reader-facing draft, not final manuscript**

One of the stranger failures in this project happened after we had already built a source ledger, evidence records, review states, and a fairly obsessive trail of receipts.

A later framework-blind discovery run surfaced a useful paper by Cui and colleagues on generative AI and software developers.

We checked the repository.

The paper was already there.

It had a source record. We had found it earlier. We had simply never turned it into reviewed evidence.

Nothing was missing in the ordinary sense. The information existed inside the project and still failed to affect the synthesis when it mattered.

That is only a project anecdote, not external proof of a general law. It was useful because it made a distinction painfully concrete:

> **Available is not the same as used.**

The same distinction appears in several external benchmarks, although under different experimental objects: long prompt context, controlled distractors, agentic workflows, and persistent memory.

Those are not one thing. The common failure is narrower. A system can possess relevant information and still fail to let the relevant, current information control the decision.

---

## A large context window does not guarantee attention to everything inside it

The easiest version of the problem is context capacity.

Modern models can accept very large inputs, which makes a tempting mental shortcut possible:

> If it fits in the context window, the model can use it.

A long-context study by Liu and colleagues showed why those statements should stay separate.

Across multi-document question answering and key-value retrieval experiments, model performance often changed depending on where the relevant information appeared. Information near the beginning or end of a long context was often used more effectively than the same information placed in the middle. In one open-domain retrieval case, adding substantially more retrieved documents produced only marginal gains after performance had already saturated.

The evaluated models included older generations such as GPT-3.5-Turbo and Claude 1.3, so the exact positional pattern should not be projected unchanged onto current frontier systems.

The durable point is simpler: **capacity is not evidence of uniform use**.

A context window tells you how much material can be supplied. It does not certify that every relevant fact inside that material will receive equal weight or survive competition with everything around it.

That matters because `just put more context in` is often presented as the end of context engineering.

It is really the beginning of an information-selection problem.

---

## Irrelevant information can be worse than dead weight

Extra context does not merely consume tokens.

NoisyBench tested modern reasoning systems across eleven datasets using several kinds of controlled contextual noise: random documents, irrelevant chat history, and hard-negative distractors that were plausible enough to pull reasoning in the wrong direction.

The authors reported substantial degradation, with drops reaching as high as 80% in evaluated conditions.

That number is benchmark-specific and version-sensitive. Constructed distractors are also not the same thing as the weird sediment that accumulates in a real workplace project.

Still, the result kills another easy assumption:

> Irrelevant context is not always harmless context.

Plausible noise can compete with the useful information and misdirect the reasoning process.

The engineering consequence is not `use less context` as a universal rule. More context can be valuable when it adds relevant information the system can use. The safer conclusion is that **context composition matters**, and token capacity does not remove the need to decide what belongs in the working state.

---

## Agentic scaffolding does not automatically clean up the mess

NoisyBench also tested agentic workflows.

Several of the tool-using or scaffolded workflows that improved performance under clean conditions performed worse than their underlying reasoning-model baselines when the context became noisy.

That observation is important because `agent` can sound like a cure for model weakness. Give the model tools, decomposition, intermediate steps, and retrieval, and surely the extra structure will help it sort good information from bad.

Sometimes it does.

In the represented noisy conditions, several workflows degraded instead.

The paper discusses mechanisms such as error propagation, overtrust, and contaminated routing, but our claim does not pretend one of those mechanisms was experimentally isolated as the universal cause. The direct result is the performance degradation under noisy conditions.

Also, the noisy-context and agentic findings come from the same NoisyBench source. They are two useful observations, not two independent replications.

The practical warning is enough:

> Adding workflow machinery does not guarantee that bad state gets corrected before it spreads through the workflow.

That makes intermediate state worth inspecting on its own terms.

---

## Retrieval is not resolution

Persistent memory creates a different failure mode.

A system can retrieve the new information and still behave as though the old information is true.

The STALE benchmark evaluated long-term-memory systems on 400 expert-validated conflict scenarios and 1,200 queries. Later observations implicitly invalidated earlier memories, and downstream questions tested whether the system could resist stale premises and adapt to the newer state.

The paper reports a persistent gap between finding the updated evidence and acting on it. Evaluated systems often accepted outdated premises embedded in later queries even when newer evidence had been retrieved. The best evaluated model reached 55.2% overall accuracy on the benchmark.

That is a benchmark result, not a production failure rate for ChatGPT Projects, Git repositories, company knowledge bases, or whatever memory system someone deploys next year.

It establishes a narrower point with ugly practical consequences:

> **Retrieving an update does not guarantee that the update wins.**

If old and new state coexist, the system may still need some way to determine which one should control the answer.

That problem is different from long-context position sensitivity and different from noisy distractors. It is about state conflict and supersession.

---

## Availability, retrieval, retention, and resolution are different jobs

A lot of AI systems blur these together because they can all look like `the model had the information`.

They answer different questions.

**Availability:** does the system have access to the information at all?

**Retrieval:** did the relevant item get surfaced for this task?

**Retention:** is the information preserved across time rather than disappearing with the session?

**Resolution:** when multiple pieces of state conflict, which one actually controls the decision?

A system can succeed at the first three and still fail at the fourth.

Our own Cui miss was even more basic. The source was retained and discoverable in the repository, but it had not been converted into reviewed evidence and therefore did not participate in the synthesis path we were using.

Again, that project miss does not prove the external claim. It shows why the external distinction matters inside real work: storage is not workflow participation.

This is why I no longer find `we put everything in the knowledge base` especially reassuring by itself.

The next question is what the system does with that knowledge when facts compete, change, or become irrelevant.

---

## Long-running work turns state into a first-class problem

Short prompts hide a lot of this.

If a task begins and ends inside one small exchange, the current input is usually obvious. As work becomes persistent, more kinds of state appear:

- source material;
- earlier conclusions;
- rejected ideas;
- decisions that have been superseded;
- model-generated intermediate artifacts;
- human corrections;
- retrieved external evidence;
- assumptions that were once true and are not true anymore.

The external studies reviewed for CLM-0003 do **not** directly study a months-long research repository like this one. That transfer would be too strong.

The repo's own experience supplies the project-level examples, while the external evidence gives us narrower failure modes that make those examples less surprising.

Once the work persists, `memory` stops meaning `remember more stuff`.

It starts raising questions about currentness, conflict, provenance, and which state is authorized to control later decisions.

---

## Provenance helps with a different question

Provenance does not make an answer true.

What it can do is tell you what object, version, source, decision, or review state a later conclusion depended on.

That matters when the problem is stale state.

If a claim was synthesized from source version A and version B later changes the relevant fact, provenance gives you a path for asking what needs to be revisited. If two decisions conflict, a supersession relationship can tell the workflow that the older one remains part of the historical record without remaining authoritative for current work.

Those are project engineering choices. The context and memory studies above did not collectively validate our exact source ledger, decision records, invalidation rules, or provenance architecture.

The evidence supports the failure modes more directly than the remedies.

Our implementation choices are attempts to make those failures inspectable and correctable.

That distinction matters because it keeps `we built provenance` from becoming another magical phrase like `we added a reviewer`.

---

## The useful question is which state actually controls the decision

When a model gives a wrong answer, asking whether the correct information existed somewhere is often too weak.

A better debugging sequence is:

- Was the relevant information available?
- Was it retrieved or placed in the working context?
- What other information competed with it?
- Was there newer state that should have superseded something older?
- Which version or premise actually controlled the resulting decision?

That is not one experimentally validated context-management recipe. It is a way to separate failure types before choosing a remedy.

Maybe the fix is better retrieval. Maybe it is less noisy context. Maybe the answer needs explicit state invalidation. Maybe the information was present and the model simply reasoned badly anyway.

Those are different problems and should remain different problems.

The chapter's core claim is therefore deliberately modest:

> **Information being available, retained, or retrieved is not equivalent to reliable use of the relevant and current information.**

For long-running AI-assisted work, `Can the model see it?` is only the first question.

The nastier one is:

> **Which state is actually controlling this decision, and can we tell when that state is stale?**
