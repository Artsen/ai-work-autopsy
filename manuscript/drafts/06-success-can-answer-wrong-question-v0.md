# 6. Success can answer the wrong question

Status: **prose pilot V1 — reader-facing draft, not final manuscript**

There is a very easy way to make an AI project look successful: pick a metric the AI is good at improving, measure it while the AI is helping, and stop there.

This is not necessarily fraud. Most of the time it is much more ordinary than that. People measure what is nearby.

Did the worker finish faster? Did the student answer more practice problems correctly? Did the writer produce something judges liked more? Did the employee spend less time in email?

Those can all be legitimate questions.

The problem starts when the answer to one question quietly gets promoted into the answer to another.

`Faster with AI` becomes `more productive`.

`Better while assisted` becomes `learned more`.

`Better individual output` becomes `better for the organization`.

At that point the measurement has not necessarily failed. We have.

We asked one question, got a favorable answer, and then let the word **success** do a bunch of unpaid conceptual labor.

This project ended up with two separate claims because we kept running into two different versions of this mistake:

- performance **while assistance is present** is not the same measurement as performance **after the assistance is removed**;
- improvement at the **individual or local level** is not the same measurement as improvement at the **collective or organizational level**.

Those sound almost insultingly obvious when written that plainly.

They become less obvious the moment somebody puts a percentage in a slide deck.

---

## Better with the tool is not the same as better after the tool is gone

One of the clearest examples comes from a randomized high-school mathematics experiment studied by Bastani and colleagues.

During AI-assisted practice, the results looked great.

Students using an unrestricted GPT-based system performed substantially better on the practice problems than students without the AI. Students using a teacher-designed, guardrailed GPT tutor performed even better during assisted practice.

If the evaluation had ended there, the headline would have been extremely easy to write:

> Generative AI dramatically improves student math performance.

And, for the thing actually measured during practice, that would not even be a ridiculous summary.

Then the AI was removed.

On the later unassisted exam, students from the unrestricted-GPT condition performed significantly worse than control.

That result does not show that AI generally makes students worse at math. It does not show that workplace AI causes deskilling. It does not show that the students permanently lost capability they previously possessed.

In that experiment, it shows something narrower and, for evaluation, much more annoying:

> A large gain while the tool is present does not by itself tell you what the human can do after the tool is gone.

The guardrailed tutor makes the story even more useful because it blocks the obvious anti-AI interpretation.

That condition preserved large assisted-practice gains and avoided the same later exam penalty. But it also did **not** produce a positive unassisted-exam effect over control.

So the clean story is not:

> AI hurts learning.

It is not even:

> Guardrails solve learning.

The cleaner story is:

> The assistance design changed what happened, and the favorable assisted metric was not a sufficient proxy for the later unaided metric.

There is counter-pressure in the reviewed evidence too.

In a customer-support deployment studied by Brynjolfsson and colleagues, previously exposed workers remained above their pre-AI productivity baseline during periods when the assistant stopped supplying suggestions. The authors treated the pattern as suggestive evidence that workers had learned from the system rather than merely borrowing its output in the moment.

That evidence is not a matched replication of the mathematics study. Different domain. Different population. Different design. Different outcome. The rollout was not the same kind of randomized learning experiment.

But that is exactly why it matters here.

It stops us from turning one important counterexample into another universal law.

Sometimes assistance may substitute for human effort. Sometimes it may help people learn reusable patterns. Sometimes assistance design may change what persists after the tool is removed. Sometimes the thing we casually call `skill` is not even what the study measured.

The examples discussed here do not justify one expectation about later unaided capability across settings.

What they do justify is the measurement rule:

> **If you care what the human can do later without the system, measure that separately.**

Do not infer it from how impressive the dashboard looked while the system was turned on.

---

## A local win is not a roll-up

The second problem is not mainly about time. It is about level of analysis.

Suppose AI improves the work of an individual person.

Good. That may be exactly what you wanted.

Now suppose somebody quietly changes the noun.

The worker saved time, therefore the **team** became more productive.

The individual output improved, therefore the **organization** improved.

The creative artifact scored better, therefore the **pool of creative output** improved in every way that matters.

Maybe.

But the local result does not finish that argument for you.

Doshi and Hauser provide a particularly clean example because two outcomes moved differently inside the same experiment.

Writers who received GPT-4-generated story ideas produced stories that evaluators rated more highly on measures of creative output. That is a real positive result.

At the same time, the AI-assisted stories became **more similar to one another** than the human-only stories.

That second result is not proof of cultural decline. Similarity is not automatically bad. The study does not establish long-run artistic welfare, market diversity, or some grand theory of machine-assisted creative decay.

But it does establish that these were two different outcomes at different levels.

An individual story can score better while the distribution of stories changes in another direction.

If your question is `Did this writer produce a higher-rated story?`, the individual rating matters.

If your question is `What happened to diversity across the pool of stories?`, you need a measurement of the pool.

One cannot be silently substituted for the other just because the first number is nicer.

A field experiment of Microsoft 365 Copilot gives a messier but still useful version of the same warning.

Among users, workers spent roughly two fewer hours per week on email during the latter part of the experiment and reduced work outside normal hours. Those are real local benefits.

The researchers did not, however, detect a broad change in measured task quantity or composition over the study horizon.

That is **not** a clean individual-versus-organization ladder. Email time, task quantity, and task composition are different outcomes, and the telemetry observed only part of what an organization might care about. The result is useful because it shows how quickly a local time-saving result can be asked to carry a much broader productivity story than the measurement itself supports.

The narrower conclusion is:

> **Measure at the level relevant to the decision you are making.**

If direct measurement is impossible, use proxy evidence if you must — but label it as a proxy instead of letting it impersonate the outcome.

A favorable local result can be relevant evidence for a broader case. It is not the whole case.

---

## `AI productivity` is doing too much work

This is where a lot of AI arguments become impossible to parse.

People say `AI improves productivity` as if productivity were one thing.

In the evidence reviewed for this project, researchers have measured things like:

- completion time;
- throughput;
- evaluator-rated quality;
- correctness;
- diagnostic quality;
- tasks completed;
- assisted practice performance;
- later unassisted exam performance;
- conversational empathy;
- time spent on email;
- work outside normal hours;
- cross-output similarity;
- performance under different allocation policies.

Those are not interchangeable.

A system can improve one while doing nothing to another. It can improve one now and hurt another later. It can improve an individual's result while leaving a broader outcome unchanged.

Once you see that, a sentence like `AI increases productivity by 30%` starts to look incomplete in the same way `this medicine improves health by 30%` would look incomplete.

Thirty percent of **what**?

Measured **how**?

For **whom**?

With **which version of the intervention**?

Compared with **what alternative**?

For **how long**?

And at **what level relevant to the decision**?

The same problem applies to the input side. `Used AI` is often too coarse a treatment label.

In legal work, AI-generated highlighting helped where AI-generated summaries did not, and combining more assistance was less efficient than highlighting alone.

In the mathematics experiment, unrestricted GPT and a teacher-designed tutor both improved assisted practice but produced different later unaided outcomes.

In peer support, just-in-time feedback around a human-authored response improved measured conversational empathy without simply having the model replace the writer.

So even the independent variable can be mushy.

`Used AI` can mean generation, feedback, routing, highlighting, summarization, tutoring, automation, or some hybrid nobody has named yet.

If two studies both say `AI-assisted`, that does not mean they tested the same intervention.

The same caution applies to population labels. Some reviewed studies found larger gains among lower-experience or lower-baseline participants; another entrepreneurship experiment showed the opposite directional pattern. `Experience`, `baseline performance`, `skill`, and `self-identified difficulty` are not interchangeable constructs, and the current evidence does not give us a universal answer to `who benefits most?`

That belongs in the success claim too. A result for one population is not automatically a result for another.

---

## So what should you measure?

The annoying answer is: the thing you actually care about.

The useful answer is slightly more specific.

**Start by defining the decision question before choosing the metric.** If the question is `Does this make people faster while the tool is available?`, measure that. If the question is `Does this teach a durable skill?`, include a later unaided measure. If the question is organizational, decide what organizational outcome would actually count before a local proxy becomes the de facto answer.

Then make at least these choices explicit:

**What is the outcome?**

Speed is not quality. Quality is not correctness. Immediate output is not later capability. Local time savings are not organizational transformation.

**Who is the population?**

A result from expert radiologists, Kenyan microentrepreneurs, high-school math students, open-source developers, or short-form professional writers is evidence about a bounded setting before it is evidence about `knowledge workers` in the abstract.

**What exactly is the assistance?**

Do not hide highlighting, feedback, generation, routing, automation, or tutoring under one checkbox called `AI` if the design is part of the intervention being compared.

**What is the comparison?**

Compared with the human alone? The previous workflow? A different AI-assisted design? No tool? A competing system? The comparator is part of the question.

**What level are you measuring?**

Measure the level relevant to the decision. If you only have lower-level evidence for a broader claim, say so.

**What is the time horizon?**

During the task, next week, after the tool is removed, after the process changes, six months later — these can be different outcomes.

This is not a new six-part framework. It is a checklist for catching outcome slippage before a favorable metric grows into a claim it never measured.

It should be applied to negative claims too. `AI made this metric worse` does not get a free pass to become `AI harms workers`, `AI harms learning`, or `AI harms organizations` without the same questions about outcome, population, intervention, comparator, level, and horizon.

This also does not require a forty-seven-cell evaluation matrix for every email you write with a chatbot.

The amount of measurement should match the stakes.

But if someone is making an expensive deployment decision, changing a workflow, claiming an ROI number, redesigning a job, or arguing that AI improves human capability, `we measured something favorable while the tool was on` is not enough.

Here is the difference between a mushy success claim and a bounded one:

> **Mushy:** `AI increased productivity.`

> **Bounded:** `For this group, using this assistance design reduced time spent on this task over this measurement period compared with the prior workflow. We did not measure later unaided capability or organization-level output.`

The bounded version is less exciting.

It is also much harder to accidentally use as evidence for something it never measured.

The deeper pattern here is not anti-AI.

It is anti-slippage.

Do not let a real result answer a bigger question than the study or measurement actually asked.

A deployment can produce a genuine improvement and you can still misunderstand what improved.

That may be one of the stranger things about this project: important evaluation mistakes can happen **after the metric moves in the direction you wanted**.

The model does better.

The person does better.

The task gets faster.

Everybody celebrates.

And the useful question is still:

> Better at what, exactly?
