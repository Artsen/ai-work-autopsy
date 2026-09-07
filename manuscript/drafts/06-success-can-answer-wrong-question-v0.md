# 6. Success can answer the wrong question

Status: **prose pilot V3 — reader-facing draft, not final manuscript**

There is a simple way to make an AI project look successful: choose a metric the system improves, measure it while the assistance is present, and stop there.

The metric may be perfectly legitimate. The slippage happens afterward.

`Faster with AI` becomes `more productive`.

`Better while assisted` becomes `learned more`.

`Better individual output` becomes `better for the organization`.

The measurement did not necessarily fail. The claim grew larger than the measurement.

Two recurring mistakes matter especially in the evidence reviewed here: performance **while assistance is present** is a different outcome from performance **after assistance is removed**, and improvement at the **individual or local level** does not by itself establish improvement at the **collective or organizational level**.

## Better with the tool can diverge from later unaided performance

A randomized high-school mathematics experiment by Bastani and colleagues gives one of the clearest examples.

During AI-assisted practice, students using an unrestricted GPT-based system performed substantially better than students without the AI. Students using a teacher-designed, guardrailed GPT tutor performed even better during assisted practice.

Then the AI was removed.

On the later unassisted exam, students from the unrestricted-GPT condition performed significantly worse than control. The guardrailed tutor avoided that same later penalty, but it also did not produce a positive unassisted-exam effect over control.

The experiment does not establish a general deskilling law. It establishes a narrower and more useful point: the assisted-practice result did not tell us what those students would do later without the system.

There is counter-pressure in the workplace evidence. In a customer-support deployment studied by Brynjolfsson and colleagues, previously exposed workers remained above their pre-AI productivity baseline during periods when the assistant stopped supplying suggestions. The authors treated that pattern as suggestive evidence that workers had learned reusable behavior from the system.

The designs are not directly comparable. Together they make the measurement rule clearer: if later unaided capability matters, measure it directly rather than inferring it from assisted performance.

## A local win does not automatically roll up

Doshi and Hauser give a clean example because two outcomes moved differently in the same experiment. Writers who received GPT-4-generated story ideas produced stories that evaluators rated more highly. At the same time, the AI-assisted stories became more similar to one another than the human-only stories.

The similarity result is not a verdict on culture or long-run creativity. It shows that individual-quality and distribution-level diversity can move in different directions.

A Microsoft 365 Copilot field experiment gives a messier version of the same warning. Users spent roughly two fewer hours per week on email during the latter part of the experiment and reduced work outside normal hours. The researchers did not detect a broad change in measured task quantity or composition over the study horizon.

Those local benefits are real. They simply do not answer every organization-level question someone might want to attach to them.

If the decision concerns one worker's output, measure that. If it concerns diversity across a pool, measure the pool. If it concerns organizational change, define an organization-level outcome before a local proxy quietly becomes the answer.

## `AI productivity` is usually underspecified

Across the reviewed studies, researchers measured completion time, throughput, evaluator-rated quality, correctness, diagnostic quality, tasks completed, assisted-practice performance, later unassisted performance, empathy, time spent on email, work outside normal hours, cross-output similarity, and performance under different allocation policies.

Those measures are not interchangeable.

So `AI increased productivity by 30%` is incomplete until the reader knows 30% of what, for whom, under which intervention, against which comparator, over what horizon, and at what level of analysis.

Section 3 handled the intervention side of that problem. `Used AI` can hide materially different configurations. This chapter owns the other side: once the intervention is named, the success claim still has to say what changed.

## Population belongs inside the claim

Several reviewed studies found larger gains among lower-experience, lower-baseline, or self-identified-difficulty groups in their own settings. Another entrepreneurship experiment showed the opposite directional pattern: lower-baseline entrepreneurs did worse while higher-baseline entrepreneurs improved.

That does not produce a universal novice-versus-expert rule. Experience, baseline performance, skill, and self-identified difficulty are not interchangeable measures.

A result for one population should therefore remain a result for that population until transport to another group has evidence behind it.

## Verification and outcome evaluation answer different questions

The previous chapter asked whether an artifact, claim, output, or decision satisfies a property we intended to check.

This chapter asks whether the deployed arrangement produced the outcome the decision actually cares about.

A workflow can pass every production check and still fail to improve the relevant outcome. A deployment can improve the outcome while containing poorly verified artifacts. `Verified` and `effective` are different claims, and the measurement systems that support them can be different too.

## Write the success claim before choosing the flattering metric

A useful success statement usually makes six things visible:

**Outcome.** Speed, quality, correctness, later capability, diversity, and organization-level effects are different claims.

**Population.** Expert radiologists, high-school students, microentrepreneurs, developers, and short-form professional writers are bounded groups before they become `knowledge workers` in the abstract.

**Intervention.** Name the actual configuration and assistance design.

**Comparator.** Human alone, AI alone, the prior workflow, no tool, or another assisted design can answer different questions.

**Level.** Individual, team, pool, organization, or another unit relevant to the decision.

**Horizon.** During the task, immediately after, after the tool is removed, or months later may produce different answers.

These are not stages. They are enough detail for somebody else to know what the result applies to.

Compare:

> **Mushy:** `AI increased productivity.`

with:

> **Bounded:** `For this group, using this assistance design reduced time spent on this task over this measurement period compared with the prior workflow. We did not measure later unaided capability or organization-level output.`

The second sentence is less headline-friendly and much more useful.

The same scope discipline applies to negative results. `AI made this metric worse` does not become `AI harms workers`, `AI harms learning`, or `AI harms organizations` without the same work on outcome, population, intervention, comparator, level, and horizon.

Nobody needs a giant evaluation matrix for every chatbot-assisted email. Expensive deployments, job redesigns, ROI claims, and claims about human capability deserve more than `the dashboard moved while the tool was on`.

A favorable metric can be completely real and still answer the wrong question.

Before celebrating or panicking, ask the smaller question first: **better at what, exactly?**