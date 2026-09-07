# 6. Success can answer the wrong question

Status: **prose pilot V2 — reader-facing draft, not final manuscript**

There is a simple way to make an AI project look successful: choose a metric the system improves, measure it while the assistance is present, and stop there.

The metric may be perfectly legitimate. The slippage happens afterward.

`Faster with AI` becomes `more productive`.

`Better while assisted` becomes `learned more`.

`Better individual output` becomes `better for the organization`.

The measurement did not necessarily fail. The claim grew larger than the measurement.

Two recurring mistakes matter especially in the evidence reviewed here:

- performance **while assistance is present** is not the same outcome as performance **after the assistance is removed**;
- improvement at the **individual or local level** does not automatically establish improvement at the **collective or organizational level**.

Both mistakes are obvious when stated plainly. A favorable percentage can make them much harder to notice.

---

## Better with the tool is not the same as better after the tool is gone

A randomized high-school mathematics experiment by Bastani and colleagues gives us one of the clearest examples.

During AI-assisted practice, students using an unrestricted GPT-based system performed substantially better than students without the AI. Students using a teacher-designed, guardrailed GPT tutor performed even better during assisted practice.

If the evaluation had ended there, `generative AI improves student math performance` would have described the assisted-practice result reasonably well.

Then the AI was removed.

On the later unassisted exam, students from the unrestricted-GPT condition performed significantly worse than control.

That finding is narrow but important. It does not establish a general deskilling law or show that AI makes students worse at mathematics. It establishes that the large assisted-practice gain did not tell us what those students would do later without the system.

The guardrailed tutor adds another useful boundary. It preserved large assisted-practice gains and avoided the same later penalty, but it also did not produce a positive unassisted-exam effect over control.

Assisted performance and later unaided capability therefore need separate measurement when both matter.

There is counter-pressure in the reviewed evidence. In a customer-support deployment studied by Brynjolfsson and colleagues, previously exposed workers remained above their pre-AI productivity baseline during periods when the assistant stopped supplying suggestions. The authors treated that pattern as suggestive evidence that workers had learned reusable behavior from the system.

The designs are not directly comparable. One is a randomized education experiment with a later unassisted exam; the other is a workplace rollout with outage behavior. Together they make the measurement rule more useful, not less:

> **If later unaided capability matters, measure it directly.**

Do not infer it from assisted performance alone.

---

## A local win is not a roll-up

The second problem is about level of analysis.

Suppose an individual worker saves time or produces a better artifact. That can be a meaningful success.

The broader claim requires broader evidence.

Doshi and Hauser give us a clean example because two outcomes moved differently in the same experiment. Writers who received GPT-4-generated story ideas produced stories that evaluators rated more highly. At the same time, the AI-assisted stories became more similar to one another than the human-only stories.

The similarity result is not a verdict on culture, artistic welfare, or long-run creativity. It shows that an individual-quality measure and a distribution-level diversity measure can move differently.

If the decision concerns the quality of one writer's output, individual ratings matter. If the decision concerns diversity across a pool of outputs, measure the pool.

A Microsoft 365 Copilot field experiment gives us a messier version of the same warning. Users spent roughly two fewer hours per week on email during the latter part of the experiment and reduced work outside normal hours. Those are real local benefits. The researchers did not detect a broad change in measured task quantity or composition over the study horizon.

Email time, task quantity, and task composition are different outcomes, and the telemetry captured only part of what an organization might care about. The result matters because it shows how quickly a local time-saving number can be asked to support a much broader organizational-productivity story.

A favorable local result can contribute to that broader case. It does not complete it.

---

## `AI productivity` is usually underspecified

The phrase `AI improves productivity` hides several choices.

Across the reviewed studies, researchers measured completion time, throughput, evaluator-rated quality, correctness, diagnostic quality, tasks completed, assisted-practice performance, later unassisted performance, empathy, time spent on email, work outside normal hours, cross-output similarity, and performance under different allocation policies.

Those measures are not interchangeable.

A system can improve one while leaving another unchanged. It can help now and fail to transfer later. It can improve an individual's output while changing a group-level property in another direction.

So a sentence such as `AI increased productivity by 30%` is incomplete until the reader knows 30% of what, for whom, under which intervention, against which comparator, over what horizon, and at what level of analysis.

Section 3 made the same point on the input side: `used AI` is too coarse when highlighting, generation, routing, feedback, tutoring, and automation are materially different interventions. This chapter owns the output side of that distinction. Once the intervention is named, the success claim still has to name what changed.

---

## Population is part of the claim

Results also vary across populations.

Several reviewed studies found larger gains among lower-experience, lower-baseline, or self-identified-difficulty groups in their own settings. Another entrepreneurship experiment showed the opposite directional pattern: lower-baseline entrepreneurs did worse while higher-baseline entrepreneurs improved.

That does not give us a universal rule about novices or experts. The underlying labels are not even interchangeable. Experience, baseline performance, skill, and self-identified difficulty measure different things.

The practical consequence is narrower: a result for one population should remain a result for that population until transport to another group has evidence behind it.

---

## Verification is not outcome evaluation

The previous chapter asked a different question:

> Does this artifact, claim, output, or decision satisfy the property we intended to check?

This chapter asks:

> Did the deployed arrangement produce the outcome the decision actually cares about?

A workflow can pass every production check and still fail to improve the relevant outcome. A deployment can improve the outcome while containing poorly verified artifacts. `Verified` and `effective` are different claims.

That distinction matters because the measurement systems are different. Verification can often use schemas, tests, source comparison, targeted review, or other property-specific checks. Outcome evaluation may require baselines, comparison groups, repeated observation, later follow-up, or measurement at a broader level of analysis.

The exact design depends on the stakes and setting. The conceptual boundary does not.

---

## Write the success claim before choosing the flattering metric

Start with the decision question.

If the question is `Does this make people faster while the tool is available?`, measure that.

If the question is `Does this build capability people retain without the tool?`, include a later unaided measure.

If the question is organizational, decide what organization-level outcome would actually count before a local proxy becomes the de facto answer.

A useful success claim names at least these pieces:

**Outcome.** Speed, quality, correctness, later capability, diversity, and organization-level effects are different claims.

**Population.** Expert radiologists, high-school students, microentrepreneurs, developers, and short-form professional writers are bounded groups before they become `knowledge workers` in the abstract.

**Intervention.** The exact configuration and assistance design belong in the claim. Section 3 handles that design problem in detail.

**Comparator.** Human alone, AI alone, the prior workflow, no tool, or another AI-assisted design can answer different questions.

**Level.** Individual, team, pool, organization, or some other unit relevant to the decision.

**Horizon.** During the task, immediately after, after the tool is removed, or months later may produce different answers.

These are not six stages of an evaluation framework. They are the nouns a success statement needs if you want someone else to know what the result applies to.

---

## A bounded claim is less exciting and more useful

Compare these two statements:

> **Mushy:** `AI increased productivity.`

> **Bounded:** `For this group, using this assistance design reduced time spent on this task over this measurement period compared with the prior workflow. We did not measure later unaided capability or organization-level output.`

The second sentence is harder to turn into a universal headline. That is the feature.

Scope discipline applies to negative results too. `AI made this metric worse` does not become `AI harms workers`, `AI harms learning`, or `AI harms organizations` without the same work on outcome, population, intervention, comparator, level, and horizon.

The amount of measurement should match the stakes. Nobody needs a forty-seven-cell evaluation matrix for every chatbot-assisted email. Expensive deployments, job redesigns, ROI claims, and assertions about human capability deserve more than `the dashboard moved while the tool was on`.

The deeper pattern is anti-slippage, not anti-AI.

A deployment can produce a genuine improvement and still be misunderstood. The useful question remains:

> Better at what, exactly?
