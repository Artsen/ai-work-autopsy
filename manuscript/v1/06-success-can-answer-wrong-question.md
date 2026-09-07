# 6. Success can answer the wrong question

There is a simple way to make an AI project look successful: choose a metric the system improves, measure it while the assistance is present, and stop there.

The metric may be legitimate. The trouble comes when the claim grows larger than the measurement.

`Faster with AI` becomes `more productive`.

`Better while assisted` becomes `learned more`.

`Better individual output` becomes `better for the organization`.

Two recurring mistakes matter especially in the evidence reviewed here: performance **while assistance is present** is a different outcome from performance **after assistance is removed**, and improvement at the **individual or local level** does not by itself establish improvement at the **collective or organizational level**.

## Better with the tool can diverge from later unaided performance

A randomized high-school mathematics experiment by Bastani and colleagues gives one of the clearest examples.

During AI-assisted practice, students using an unrestricted GPT-based system performed substantially better than students without AI. Students using a teacher-designed, guardrailed tutor performed even better during assisted practice.

Then the AI was removed.

On the later unassisted exam, the unrestricted-GPT group performed significantly worse than control. The guardrailed tutor avoided that penalty, but it did not produce a positive unassisted-exam effect over control.

That experiment does not establish a general deskilling law. It shows that assisted-practice performance did not answer what students would do later without the system.

There is counter-pressure in workplace evidence. In a customer-support deployment studied by Brynjolfsson and colleagues, previously exposed workers remained above their pre-AI productivity baseline during periods when the assistant stopped supplying suggestions. The authors treated that pattern as suggestive evidence that some reusable behavior had been learned.

The designs are not directly comparable. Together they make the measurement rule clearer: if later unaided capability matters, measure it.

## A local win may not roll up

Doshi and Hauser provide a clean example because two outcomes moved differently in the same experiment. Writers who received GPT-4-generated story ideas produced stories that evaluators rated more highly. At the same time, the AI-assisted stories became more similar to one another than the human-only stories.

That similarity result is not a verdict on culture or long-run creativity. It shows that individual-quality and distribution-level diversity can move in different directions.

A Microsoft 365 Copilot field experiment gives a messier version of the same warning. Users spent roughly two fewer hours per week on email during the latter part of the experiment and reduced work outside normal hours. The researchers did not detect a broad change in measured task quantity or composition over the study horizon.

Those local benefits are real. They simply do not answer every organization-level question someone may want to attach to them.

If the decision concerns one worker's output, measure that. If it concerns diversity across a pool, measure the pool. If it concerns organizational change, define an organization-level outcome before a local proxy quietly becomes the answer.

## `AI productivity` needs coordinates

Across the reviewed studies, researchers measured completion time, throughput, evaluator-rated quality, correctness, diagnostic quality, assisted-practice performance, later unassisted performance, empathy, time spent on email, cross-output similarity, and more.

Those measures are not interchangeable.

A useful success statement usually makes six coordinates visible:

- **Outcome** — speed, quality, correctness, later capability, diversity, or something else;
- **Population** — who was actually studied;
- **Intervention** — the configuration and assistance design;
- **Comparator** — human alone, AI alone, the prior workflow, or another design;
- **Level** — individual, team, pool, organization, or another unit;
- **Horizon** — during the task, immediately after, after the tool is removed, or months later.

These are not stages. They are enough information for somebody else to know what the result applies to.

Compare:

> **Mushy:** `AI increased productivity.`

with:

> **Bounded:** `For this group, using this assistance design reduced time spent on this task over this measurement period compared with the prior workflow. We did not measure later unaided capability or organization-level output.`

The second sentence is less headline-friendly and much more useful.

## Population can reverse the story

Several studies in the corpus found larger gains among lower-experience, lower-baseline, or self-identified-difficulty groups in their settings. Another entrepreneurship experiment showed the opposite directional pattern: lower-baseline entrepreneurs did worse while higher-baseline entrepreneurs improved.

That does not produce a universal novice-versus-expert rule. Experience, baseline performance, skill, and self-identified difficulty are different measures, and effects can change by task and environment.

Keep the population inside the claim until transport to another group has evidence behind it.

The same discipline applies to negative findings. `AI made this metric worse` does not become `AI harms workers`, `AI harms learning`, or `AI harms organizations` without the same work on outcome, population, intervention, comparator, level, and horizon.

Nobody needs a giant evaluation matrix for every chatbot-assisted email. Expensive deployments, job redesigns, ROI claims, and claims about human capability deserve more than `the dashboard moved while the tool was on`.

A favorable metric can be completely real and still answer the wrong question.

Before celebrating or panicking, ask the smaller one first: **better at what, exactly?**