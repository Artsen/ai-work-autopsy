# Git knew more than the handoff

*V3 chapter sketch v1 — not canonical manuscript text*

The cleanest state-management failure in this project did not happen in a benchmark. It happened when we replaced the chat running the project.

I called the handoff **Brain Swap** because apparently `new orchestrator session` was not dramatic enough for me. ADAM 2 opened with:

> **Brain swapped. I checked Git before trusting the handoff, and the handoff was already slightly stale.**

The handoff was not garbage. It was useful; it described the project, the active research lane, what had been decided, and what was supposed to happen next. It was also already behind reality. While that summary existed, the repository had moved: review outputs had landed, the relevant branch had advanced, and the successor session found newer durable state in GitHub and continued from that instead of faithfully replaying yesterday's instructions.

That is a wonderfully boring version of AI memory. No synthetic childhood memories, no consciousness upload; the summary was stale, so check the thing the summary is about.

Then I found the other half of the problem. ADAM 2 had recovered the project state but still did not completely understand the operating arrangement: when it should work directly, when I should run something locally, when Astra was justified, and which things should not be treated as independent evidence just because another model touched them. I had to restore that context conversationally.

The handoff therefore exposed two different failures at once. Git could answer **What has actually happened?** It could not, by itself, fully answer **What matters for this task right now?** or **How are we supposed to work together?** Those are different state problems.

## `Context` is doing too much work as a word

AI people use `context` the way normal people use `stuff`: prompt context, long context, retrieved context, memory context, project context, agent context, context engineering. Some of those distinctions matter; the umbrella word makes them look more interchangeable than they are.

In this project I eventually needed at least three separate questions: what state exists, what state is active for this task, and what happens when active state conflicts. The research gave us empirical reasons not to collapse those questions; the project gave us embarrassing examples.

## Fitting inside the window is not the same as being used

The [Lost in the Middle](../../research/sources/liu-2024-lost-in-middle.md) work is the oldest evidence in this part of our corpus and therefore the easiest to misuse. Liu and colleagues tested earlier generations of long-context models and found that performance on several tasks varied depending on where the relevant information appeared in the input. The exact positional pattern should not be projected mechanically onto current frontier models in 2026; the claim record keeps that caveat.

The distinction is still useful: **capacity is not reliable use.** A model accepting 100,000 tokens does not mean the 87,432nd token has been granted a tiny union card and equal voting rights. Sometimes adding more context is exactly right because missing relevant information cannot help you; sometimes you just build a larger haystack around the needle and congratulate yourself on haystack capacity.

The claim we kept is not `less context is better`. It is [CLM-0003](../../research/claims/CLM-0003-context-capacity-is-not-grounding.md):

> **Information being available, retained, or retrieved should not be treated as equivalent to reliable use of the relevant and current information.**

## Noise is not free storage

The [NoisyBench](../../research/sources/lee-2026-noisybench.md) paper makes the next failure more concrete. Its evaluated reasoning models were tested with contextual distractors such as irrelevant documents, chat-history noise, and harder misleading material. Performance degraded materially under noise, and several tool- or agent-style workflows that helped in cleaner conditions could still deteriorate when the information environment became messy.

Earlier V2 prose leaned too hard on the study's largest reported degradation number. That was exactly the kind of statistic that becomes fake certainty when removed from its benchmark condition. The useful result does not need fireworks: **plausible irrelevant information can compete with the information you wanted used.**

This is one reason `just give the model everything` is not a complete state policy. Context engineering is real work when it means deciding what information should control a task; it is buzzword salad when it means `we found a new professional title for filling the context window`.

## Retrieval can work and the answer can still be stale

Persistent memory adds a nastier version of the same problem. The [STALE](../../research/sources/chao-2026-stale.md) benchmark created conflict scenarios where newer observations invalidated older information and then asked downstream questions that depended on the update. The important failure was not simply `the system forgot the new fact`; evaluated memory systems could retrieve newer evidence and still accept stale premises.

That separates two operations people love to merge: **finding the update** and **letting the update win**. Retrieval is not resolution. If old and new state coexist, something has to decide which one is allowed to control the next answer.

That `something` can be a policy, explicit supersession, a task-specific filter, model reasoning, a human decision, or some combination. The benchmark does not validate our repository design; it gives us evidence that the distinction is not philosophical decoration.

## Git was authority for one kind of state, not magical memory

This is where I need to avoid turning Brain Swap into an advertisement for GitHub-as-cognitive-architecture. Git did not solve the project. It did one job extremely well: **it gave the successor session a durable record of what project artifacts actually existed and which version was current.**

That was enough to outrank a stale textual handoff on questions like whether a review had already run, what commit was on the branch, whether a decision changed, whether a PR was merged, and which result was current. The handoff remained useful for a different job: compressing intention, rationale, unresolved questions, and operating guidance into something a new session could absorb without rereading the entire repo.

Then I had to supply part of the operating guidance the handoff still missed. So the hierarchy was never `Git good, chat bad`. It was more like this: for durable project facts, current records should outrank a stale summary; for operating arrangements, current explicit instructions should outrank old assumptions; and for task relevance, neither storage location settles the question by itself.

That is much less sexy than `external memory architecture`, which is probably why I trust it more.

## The paper that was already there

V2 tried to make one project incident carry far too much drama. A later framework-blind discovery run surfaced a software-developer paper by [Cui and colleagues](../../research/sources/cui-2026-high-skilled-work.md). We checked the repo and found that the paper already had a source record.

V2 treated this like the walls of the epistemic temple had cracked open. What actually happened was easier to explain: the fresh discovery condition did not have the full project progression state, so it surfaced a relevant paper that the broader repository already knew about. The source existed, but it had not progressed into the reviewed-evidence path that controlled the relevant synthesis.

That is a real workflow miss, and also a very ordinary one. The useful question is not `how could our glorious memory system forget the paper?` It is **Did the project reach a substantive conclusion while relevant known material had not entered the evidence path that conclusion depended on?**

The later evidence intake showed that the broader omitted-literature batch did create real claim pressure. It broadened the evidence behind conditional AI effects and helped motivate the later explicit distinctions between assisted performance and durable capability, and between local gains and higher-level outcomes. Cui was one paper inside that larger intake; it did not single-handedly cause every downstream change. The scene is better smaller: **the file existed; the workflow had not made it matter yet.**

## Several failures can all look like `it had the information`

When somebody says `the AI had the information`, I now want to know what they mean. Was the information available at all? Was it retrieved for the task? Did it persist across sessions? When old and new state conflicted, which version won? Had the information even entered the workflow stage whose decisions were supposed to depend on it?

Those questions point to different failures. The Cui incident is mostly a progression problem. Lost in the Middle is a use/position problem under long input. NoisyBench is a competition/distraction problem. STALE is a conflict-resolution problem. Brain Swap includes a stale-summary problem plus an operating-context gap. Calling all of these `context failure` is convenient and not very useful.

Different failures need different repairs.

## More context is not the lesson; less context is not either

This chapter would be much easier to sell if the conclusion were **use less context**, **use a memory database**, or **put everything in Git**. Unfortunately, the evidence refused to become a course funnel. More relevant information can absolutely help. External state can make long-running work resumable. Retrieval can recover facts that would otherwise be missing. Persistent memory can be valuable.

The problem is treating **presence** as proof of **control**. For consequential work I now want to know what is authoritative, what is merely available, what is active in this task, what is stale but still present, what conflicts, what is supposed to supersede what, and what has not yet entered the decision path.

That sounds like data plumbing because it is data plumbing. A lot of `AI reasoning failure` is impossible to diagnose until you know what information the model was actually being asked to reason over.

## What changed because of this

The practical lesson I took from the state work is smaller than a memory architecture and larger than a prompt trick:

> **For persistent AI-assisted work, decide which state is allowed to control the next decision.**

Sometimes that means trimming distractors; sometimes retrieving something missing; sometimes marking an old decision superseded; sometimes checking the source instead of trusting the summary; sometimes asking the human because the operating rule was never written down. And sometimes the right answer is simply: **check Git before trusting the handoff.**

That rule got us through the brain swap. The next problem was deciding **who should do the work in the first place**, because after enough experiments the phrase `human + AI` started looking less like a treatment and more like a refusal to specify the setup.

---

## Draft support / revision notes — remove before publication

- Restore conventional citations/endnotes for Liu et al., NoisyBench, STALE, and Cui rather than relying on internal source links alone.
- Keep Lost-in-the-Middle effects scoped to older evaluated models; do not imply current frontier models have identical positional curves.
- Do not repeat the NoisyBench `up to 80%` statistic unless the exact condition is explained and the number earns its space.
- STALE supports retrieval-versus-resolution failure in its benchmark, not a general production memory failure rate.
- Cui stays a bounded progression/selection example; do not call it failed memory/retrieval by itself and do not attribute all Issue #24 downstream changes to that paper.
- `progression` is project-case vocabulary, not an added canonical empirical construct unless later warranted.
- Keep Git authority scoped to durable repository state; do not turn Git into a universal context/memory prescription.