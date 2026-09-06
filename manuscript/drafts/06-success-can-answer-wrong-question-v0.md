# 6. Success can answer the wrong question

Status: **prose pilot V0 — reader-facing draft, not final manuscript**

There is a very easy way to make an AI project look successful: pick a metric the AI is good at improving, measure it while the AI is helping, and stop there.

This is not necessarily fraud. Most of the time it is much more ordinary than that. People measure what is nearby.

Did the worker finish faster? Did the student answer more practice problems correctly? Did the writer produce something judges liked more? Did the employee spend less time in email? Did the human+AI pair beat the human alone?

Those can all be legitimate questions.

The problem starts when the answer to one question quietly gets promoted into the answer to another.

`Faster with AI` becomes `more productive`.

`Better while assisted` becomes `learned more`.

`Better individual output` becomes `better for the organization`.

`Human + AI beat the human` becomes `the combination was the best available system`.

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

On the later unassisted exam, students from the unrestricted-GPT condition performed **17% worse than control**.

That result does not prove that AI generally makes students worse at math. It does not prove that workplace AI causes deskilling. It does not prove that the students permanently lost capability they previously possessed.

It proves something narrower and, for evaluation, much more annoying:

> A large gain while the tool is present does not by itself tell you what the human can do after the tool is gone.

The guardrailed tutor makes the story even more useful because it prevents the obvious anti-AI interpretation.

That condition preserved large assisted-practice gains and avoided the same later exam penalty. But it also did **not** produce a positive unassisted-exam effect over control.

So the clean story is not:

> AI hurts learning.

It is not even:

> Guardrails solve learning.

The cleaner story is:

> The assistance design changed what happened, and the favorable assisted metric was not a sufficient proxy for the later unaided metric.

That is a much less exciting sentence than `AI makes students 127% better at math`, which is probably why it is also a more useful one.

There is counter-pressure in the reviewed evidence too.

In a customer-support deployment studied by Brynjolfsson and colleagues, previously exposed workers remained above their pre-AI productivity baseline during periods when the assistant stopped supplying suggestions. The authors treated the pattern as suggestive evidence that workers had learned from the system rather than merely borrowing its output in the moment.

That evidence is not a matched replication of the mathematics study. Different domain. Different population. Different design. Different outcome. The rollout was not the same kind of randomized learning experiment.

But that is exactly why it matters here.

It stops us from turning one important counterexample into another universal law.

Sometimes assistance may substitute for human effort. Sometimes it may teach reusable patterns. Sometimes the design may preserve immediate gains while reducing later downside. Sometimes the thing we call `skill` is not even what the study measured.

The current evidence does not support one durable-capability effect in either direction.

What it does support is the measurement rule:

> **If you care what the human can do later without the system, measure that separately.**

Do not infer it from how impressive the dashboard looked while the system was turned on.

---

## A local win is not a roll-up

The second problem is not about time. It is about level.

Suppose AI improves the work of an individual person.

Good. That may be exactly what you wanted.

Now suppose somebody quietly changes the noun.

The worker saved time, therefore the **team** became more productive.

The individual output improved, therefore the **organization** improved.

The creative artifact scored better, therefore the **creative ecosystem** improved.

Maybe.

But the local result does not finish that argument for you.

Doshi and Hauser provide a particularly clean example because two outcomes moved in different directions inside the same experiment.

Writers who received GPT-4-generated story ideas produced stories that evaluators rated more highly on measures of creative output. That is a real positive result.

At the same time, the AI-assisted stories became **more similar to one another** than the human-only stories.

That second result is not proof of cultural collapse. Similarity is not automatically bad. The study does not establish long-run artistic welfare, market diversity, or some grand theory where ChatGPT turns every novel into the same beige paste.

But it does establish that these were two different outcomes.

An individual story can score better while the distribution of stories changes in another direction.

If your question is `Did this writer produce a higher-rated story?`, the individual rating matters.

If your question is `What happened to diversity across the pool of stories?`, you need a different measurement.

One cannot be silently substituted for the other just because the first number is nicer.

The same logic appears at an organizational scale in a field experiment of Microsoft 365 Copilot.

Among users, workers spent roughly two fewer hours per week on email during the latter part of the experiment and reduced work outside normal hours.

Again: real local benefits.

But the researchers did not detect a broad change in measured task quantity or composition over the study horizon.

That does not prove Copilot failed at the organizational level. Adoption was incomplete. The telemetry could only observe certain things. Individual tool provision is not the same intervention as coordinated organizational redesign, so this study does not tell us what a broader redesign would produce.

The result is useful precisely because it refuses both easy stories.

Not:

> Workers saved time, therefore the organization was transformed.

And not:

> The organization was not transformed, therefore the worker-level savings were fake.

Both can be wrong at the same time.

The narrower conclusion is:

> **If the outcome you care about exists at a higher level, measure the higher level.**

A favorable local result can be relevant evidence. It is not the whole case.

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
- policy-level performance under different human/AI allocation schemes.

Those are not interchangeable.

A system can improve one while doing nothing to another. It can improve one now and hurt another later. It can improve the individual's result while leaving a broader outcome unchanged. It can help humans relative to humans alone while still underperforming the AI alone.

Once you see that, a sentence like `AI increases productivity by 30%` starts to look incomplete in the same way `this medicine improves health by 30%` would look incomplete.

Thirty percent of **what**?

Measured **how**?

For **whom**?

With **which version of the intervention**?

Compared with **what alternative**?

For **how long**?

And at **what level of the system**?

The reviewed corpus has become increasingly hostile to treating `AI use` as one homogeneous treatment too.

In legal work, AI-generated highlighting helped where AI-generated summaries did not, and combining more assistance was less efficient than highlighting alone.

In the mathematics experiment, unrestricted GPT and a teacher-designed tutor both improved assisted practice but produced different later unaided outcomes.

In peer support, just-in-time feedback around a human-authored response improved measured conversational empathy without simply having the model replace the writer.

So even the independent variable can be mushy.

`Used AI` can mean generation, feedback, routing, highlighting, summarization, tutoring, prediction disclosure, automation, or some ugly hybrid nobody has named yet.

If two studies both say `AI-assisted`, that does not mean they tested the same intervention.

---

## The worker variable is not a cheat code either

Another tempting compression is to find the kind of person who benefits most.

Maybe AI helps novices more.

There is evidence that points that way in some settings.

Customer-support agents with less experience benefited more in one large deployment. Less-experienced software developers showed larger measured gains in another set of company experiments. Lower initial performers received larger quality gains in a professional-writing experiment. Peer supporters who said they had difficulty providing support showed a larger empathy increase from just-in-time feedback.

That starts to look like a pattern.

Then the entrepreneurship study ruins the party.

In that experiment, lower-baseline entrepreneurs got worse while stronger businesses improved.

Now we have a choice.

We can invent a sophisticated-sounding universal theory that explains both directions after the fact.

Or we can admit that `experience`, `baseline performance`, `skill`, and `self-identified difficulty` are not even the same construct, the tasks are wildly different, and the direction of benefit did not generalize cleanly across settings.

The second option is less satisfying and currently better supported.

There may eventually be useful predictive moderators. The present corpus does not give us a universal worker cheat code.

---

## So what should you measure?

The annoying answer is: the thing you actually care about.

The useful answer is slightly more specific.

Before declaring an AI deployment successful, make at least these choices explicit:

**What is the outcome?**

Speed is not quality. Quality is not correctness. Immediate output is not later capability. Local time savings are not organizational transformation.

**Who is the population?**

A result from expert radiologists, Kenyan microentrepreneurs, high-school math students, open-source developers, or short-form professional writers is evidence about a bounded setting before it is evidence about `knowledge workers` in the abstract.

**What exactly is the assistance?**

Do not hide highlighting, feedback, generation, routing, automation, tutoring, and prediction disclosure under one checkbox called `AI` if the design is part of the intervention being compared.

**What is the comparison?**

Human + AI beating human alone is not the same question as human + AI beating AI alone. Augmentation is not synergy.

**What level are you measuring?**

Individual, team, organization, collective, market, system — these are examples of different decision levels, not one outcome ladder. Changing the level changes the evidentiary question; a favorable local measurement does not answer a broader one automatically.

**What is the time horizon?**

During the task, next week, after the tool is removed, after the process is redesigned, six months later — these can be different outcomes.

This is not a new six-part framework. It is a checklist for catching outcome slippage before a favorable metric grows into a claim it never measured.

This does not require a forty-seven-cell evaluation matrix for every email you write with a chatbot.

The amount of measurement should match the stakes.

But if someone is making an expensive deployment decision, changing a workflow, claiming an ROI number, redesigning a job, or arguing that AI improves human capability, `we measured something favorable while the tool was on` is not enough.

The deeper pattern here is not anti-AI.

It is anti-slippage.

Do not let a real result answer a bigger question than the study or measurement actually asked.

AI can work extremely well and you can still misunderstand what improved.

That may be one of the strangest things about this entire project: some of the most important failure modes happen **after the metric moves in the direction you wanted**.

The model does better.

The person does better.

The task gets faster.

Everybody celebrates.

And the autopsy starts by asking:

> Better at what, exactly?

---

## Draft traceability notes

This prose pilot is reader-facing synthesis, not a new claim record.

Primary canonical support:

- `CLM-0005` — AI effects should not be assumed to transfer uniformly across tasks, populations, assistance designs, outcomes, or time horizons.
- `CLM-0006` — better assisted performance does not by itself establish better later unaided human performance.
- `CLM-0007` — individual/local gains do not by themselves establish collective or organizational improvement.

Primary evidence families referenced in prose:

- Bastani et al. (`EVD-0110`–`EVD-0112`);
- Brynjolfsson et al. outage evidence (`EVD-0005`) as counter-pressure;
- Doshi & Hauser (`EVD-0113`–`EVD-0114`);
- Dillon et al. (`EVD-0103`–`EVD-0104`);
- Nielsen et al. (`EVD-0107`–`EVD-0109`);
- Sharma et al. (`EVD-0115`–`EVD-0116`);
- Noy & Zhang / Cui / Otis and related heterogeneity EVDs through `CLM-0005`.

The drafting pass intentionally uses `does not by itself establish` / `not the same measurement` language rather than stronger causal claims such as `AI causes deskilling`, `local gains are irrelevant`, or `AI homogenizes culture`.