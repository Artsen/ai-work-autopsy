# Git knew more than the handoff

*V3 chapter sketch v0 — not canonical manuscript text*

The cleanest state-management failure in this project did not happen in a benchmark.

It happened when we replaced the chat running the project.

I called the handoff **Brain Swap** because apparently `new orchestrator session` was not dramatic enough for me.

ADAM 2 opened with:

> **Brain swapped. I checked Git before trusting the handoff, and the handoff was already slightly stale.**

The handoff was not garbage. It was useful. It described the project, the active research lane, what had been decided, and what was supposed to happen next.

It was also already behind reality.

While that summary existed, the repository had moved. Review outputs had landed. The relevant branch had advanced. The successor session inspected GitHub, found newer durable state, and continued from that instead of faithfully replaying yesterday's instructions.

That is a wonderfully boring version of AI memory.

No synthetic childhood memories. No consciousness upload. Just:

**the summary was stale, so check the thing the summary is about.**

Then, almost immediately, I found the other half of the problem.

ADAM 2 had recovered the project state but still did not completely understand the operating arrangement. It did not yet have the full practical rule for when it should work directly, when I should run something locally, when Astra was justified, and which things should not be treated as independent evidence just because another model touched them.

So I had to restore that context conversationally.

The handoff therefore failed in two different ways at once, and that turned out to be much more useful than a generic lecture about `memory`.

Git could answer:

> **What has actually happened?**

It could not, by itself, fully answer:

> **What matters for this task right now?**

or:

> **How are we supposed to work together?**

Those are different state problems.

## `Context` is doing too much work as a word

AI people use `context` the way normal people use `stuff`.

Prompt context. Long context. Retrieved context. Memory context. Project context. Agent context. Context engineering. Context windows large enough to fit a small municipal archive and, if marketing is to be believed, your entire childhood.

Some of those distinctions matter. The umbrella word makes them look more interchangeable than they are.

In this project I eventually needed at least three separate questions:

1. **What state exists?**
2. **What state is active for this task?**
3. **What happens when active state conflicts?**

The research gave us empirical reasons not to collapse those questions.

The project gave us embarrassing examples.

## Fitting inside the window is not the same as being used

The [Lost in the Middle](../../research/sources/liu-2024-lost-in-middle.md) work is the oldest evidence in this part of our corpus and therefore the easiest one to misuse.

Liu and colleagues tested earlier generations of long-context models and found that performance on several tasks varied depending on where the relevant information appeared in the input. The exact positional pattern is not something I would blindly project onto current frontier models in 2026; the claim record explicitly keeps that caveat.

But the distinction is durable enough to be useful:

**capacity is not reliable use.**

A model accepting 100,000 tokens does not mean the 87,432nd token has been granted a tiny union card and equal voting rights.

That matters because one of the easiest ways to respond to context failure is to shove in more context.

Sometimes that is exactly right. Missing relevant information cannot help you.

Sometimes you just build a larger haystack around the needle and congratulate yourself on haystack capacity.

The claim we kept is not `less context is better`.

It is [CLM-0003](../../research/claims/CLM-0003-context-capacity-is-not-grounding.md):

> **Information being available, retained, or retrieved should not be treated as equivalent to reliable use of the relevant and current information.**

That sounds obvious until you watch systems repeatedly violate it.

## Noise is not free storage

The [NoisyBench](../../research/sources/lee-2026-noisybench.md) paper makes the next failure more concrete.

Its evaluated reasoning models were tested with contextual distractors such as irrelevant documents, chat-history noise, and harder misleading material. Performance degraded materially under noise, and several tool/agent-style workflows that helped in cleaner conditions could still deteriorate when the information environment got messy.

Earlier V2 prose threw around the study's largest reported degradation number too casually. That is exactly the kind of statistic that becomes fake certainty when removed from its benchmark condition.

The useful result does not need the fireworks:

> **Plausible irrelevant information can compete with the information you wanted used.**

This is one reason `just give the model everything` is not a complete state policy.

It is also one reason I am skeptical every time prompt engineering reincarnates as a bigger noun and promises the same thing with more folders.

Context engineering is real work when it means deciding what information should control a task.

It is buzzword salad when it means `we found a new professional title for filling the context window`.

## Retrieval can work and the answer can still be stale

Persistent memory adds a nastier version of the same problem.

The [STALE](../../research/sources/chao-2026-stale.md) benchmark created conflict scenarios where newer observations invalidated older information and then asked downstream questions that depended on the update.

The important failure was not simply `the system forgot the new fact`.

Evaluated memory systems could retrieve newer evidence and still accept stale premises.

That separates two operations people love to merge:

> **finding the update**

from

> **letting the update win**.

Retrieval is not resolution.

If old and new state coexist, something has to decide which one is allowed to control the next answer.

That `something` can be a policy, explicit supersession, a task-specific filter, model reasoning, a human decision, or some combination. The benchmark does not validate our repository design. It gives us evidence that the distinction is not philosophical decoration.

## Git was not memory; Git was authority for one kind of state

This is where I need to be careful not to turn the Brain Swap into an advertisement for GitHub-as-cognitive-architecture.

Git did not solve the project.

Git did one job extremely well:

**it gave the successor session a durable record of what project artifacts actually existed and which version was current.**

That was enough to outrank a stale textual handoff on questions like:

- Has this review already run?
- What commit is on the branch?
- Did the decision change?
- Is the PR merged?
- Which result is current?

The handoff remained useful for a different job: compressing intention, rationale, unresolved questions, and operating guidance into something a new session could absorb without rereading the entire repo.

Then I had to supply part of the operating guidance that the handoff still missed.

So the hierarchy was not:

```text
Git good
chat bad
```

It was closer to:

```text
for durable project facts:
Git/current records > stale handoff > model recollection

for operating arrangement:
explicit current instruction > old handoff > assumption

for current task relevance:
neither storage location settles it by itself
```

That is much less sexy than `external memory architecture`, which is probably why I trust it more.

## The paper that was already there

V2 tried to make one project incident carry far too much drama.

A later framework-blind discovery run surfaced a software-developer paper by [Cui and colleagues](../../research/sources/cui-2026-high-skilled-work.md).

We checked the repo.

The paper already had a source record.

V2 treated this like the walls of the epistemic temple had cracked open.

What actually happened was easier to explain: the fresh discovery condition did not have the full project progression state, so it surfaced a relevant paper that the broader repository already knew about. The source existed, but it had not progressed into the reviewed evidence path that controlled the relevant synthesis.

That is a real workflow miss.

It is also a very ordinary one.

The useful question is not `how could our glorious memory system forget the paper?`

It is:

> **Did the project reach a substantive conclusion while relevant known material had not entered the evidence path that conclusion depended on?**

The later evidence intake showed that the broader omitted-literature batch did create real claim pressure. It broadened the evidence behind conditional AI effects and helped motivate the later explicit distinctions between assisted performance and durable capability, and between local gains and higher-level outcomes.

But Cui was one paper inside that larger intake. It did not single-handedly cause every downstream change.

So the scene stays, smaller and more believable:

**the file existed; the workflow had not made it matter yet.**

That is enough.

## Four failures that all look like `it had the information`

When somebody says `the AI had the information`, I now want to ask what they mean.

**Availability:** Could the system access the information at all?

**Retrieval:** Did the task surface the relevant item?

**Retention:** Did the information survive across time/sessions?

**Resolution:** When state conflicted, which version actually controlled the decision?

And this project added a fifth practical question:

**Progression:** Did the information enter the workflow stage whose decisions were supposed to depend on it?

The Cui incident is mostly a progression problem.

Lost-in-the-Middle is a use/position problem under long input.

NoisyBench is a competition/distraction problem.

STALE is a conflict-resolution problem.

Brain Swap includes a stale-summary problem plus an operating-context gap.

Calling all of these `context failure` is convenient and not very useful.

Different failures need different repairs.

## More context is not the lesson; less context isn't either

This chapter would be much easier to sell if the conclusion were:

> **Use less context.**

or:

> **Use a memory database.**

or:

> **Put everything in Git.**

Unfortunately, the evidence refused to become a course funnel.

More relevant information can absolutely help. External state can make long-running work resumable. Retrieval can recover facts that would otherwise be missing. Persistent memory can be valuable.

The problem is treating **presence** as proof of **control**.

For consequential work I now want to know:

- What is authoritative?
- What is merely available?
- What is active in this task?
- What is stale but still present?
- What conflicts?
- What is supposed to supersede what?
- What has not yet entered the decision path?

That sounds like data plumbing because it is data plumbing.

A lot of `AI reasoning failure` is impossible to diagnose until you know what information the model was actually being asked to reason over.

## What changed because of this

The practical lesson I took from the state work is smaller than a memory architecture and larger than a prompt trick:

> **For persistent AI-assisted work, decide which state is allowed to control the next decision.**

Sometimes that means trimming distractors.

Sometimes it means retrieving something missing.

Sometimes it means marking an old decision superseded.

Sometimes it means checking the source instead of trusting the summary.

Sometimes it means asking the human because the operating rule was never written down.

And sometimes the right answer is simply:

> **Check Git before trusting the handoff.**

That rule got us through the brain swap.

The next problem was deciding **who should do the work in the first place**, because after enough experiments the phrase `human + AI` started looking less like a treatment and more like a refusal to specify the setup.

---

## Draft support / revision notes — remove before publication

- Restore conventional citations/endnotes for Liu et al., NoisyBench, STALE, and Cui rather than relying on internal source links alone.
- Keep exact Lost-in-the-Middle effects scoped to older evaluated models; do not imply current frontier models have identical positional curves.
- Do not repeat the NoisyBench `up to 80%` statistic unless the exact condition is explained and the number earns its space.
- STALE supports retrieval-versus-resolution failure in its benchmark, not a general production memory failure rate.
- Cui stays a bounded progression/selection example; do not call it failed memory/retrieval by itself and do not attribute all Issue #24 downstream claim changes to that paper.
- `progression` is project-case vocabulary in this sketch, not an added canonical empirical construct unless later warranted.
- Confirm the exact Brain Swap chronology against the Git-backed event map before canonical prose.
- Keep Git authority scoped to durable repository state; do not turn Git into universal context/memory prescription.