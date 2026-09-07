# Better at what, exactly?

*V3 chapter sketch v1 — not canonical manuscript text*

There is a fantastic way to prove an AI deployment worked: measure the thing it improved, stop measuring, and write `productivity` in the slide deck. I am being unfair, but only slightly.

One reason the literature became harder to summarize as this project grew is that researchers were not measuring one thing called **AI productivity**. They were measuring completion time, throughput, evaluator-rated quality, correctness, diagnostic quality, assisted practice, later unassisted performance, email time, empathy, creative similarity, allocation-policy performance, and other outcomes that can move in different directions.

That sounds like a boring measurement caveat until you find studies where the outcomes actually **do** move in different directions. Then it becomes the plot.

## Better with the tool is not the same as better afterward

The [Bastani et al. mathematics experiment](../../research/sources/bastani-2025-genai-guardrails-learning.md) is one of the cleanest examples in the current corpus. High-school students practiced mathematics under different conditions. Students with an unrestricted GPT-based system did substantially better during assisted practice, and students using a teacher-designed guardrailed tutor also did very well.

If the evaluation ended there, the obvious headline would be **AI improved student performance**. Then the assistance went away.

On the later unassisted exam, the unrestricted-GPT group performed worse than control. The guardrailed tutor avoided the same penalty, but the study did **not** detect an improvement over control on that later unassisted exam. That wording matters; earlier drafts came close to turning `avoided the penalty` into `improved durable learning`, which the result does not establish.

The useful claim is narrower and stronger because of it:

> **Better performance while assistance is present does not by itself establish better later unaided performance.**

That is [CLM-0006](../../research/claims/CLM-0006-assisted-does-not-establish-unaided.md). It is not a claim that AI makes people stupid. The customer-support evidence in our corpus prevents that easy story: in the [Brynjolfsson, Li, and Raymond](../../research/sources/brynjolfsson-2023-generative-ai-at-work.md) deployment, workers who had previously used the assistant remained above their pre-AI productivity baseline during assistant outages. The authors treated that as suggestive evidence that some useful behavior may have persisted.

Different domain, different design, different outcome; exactly. If you care what a person can do **after** the tool is removed, measure that instead of borrowing the assisted score and hoping it means the same thing.

## An individual win can move the group another way

The [Doshi and Hauser](../../research/sources/doshi-2024-ai-creativity-diversity.md) creativity experiment gave us a different split. Writers who received GPT-generated story ideas produced stories that evaluators rated more highly on average. At the same time, the set of AI-assisted stories became more similar to one another than the human-only stories.

I do not need to tell you whether greater similarity is `good` or `bad` to make the point. **Individual quality and collective diversity were not the same measurement.** You can improve one without having answered the other.

The enterprise Copilot evidence gives us a workplace version. In the [Dillon et al.](../../research/sources/dillon-2025-shifting-work-patterns.md) study, users spent less time on email during the later part of the experiment and reduced work outside normal hours, but researchers did not detect a broad change in measured task quantity or composition over the study horizon. The local time saving is real; it simply does not automatically tell us that the organization reorganized work, increased output, improved coordination, or transformed itself into one of those glowing future-of-work stock photos where everyone has an invisible dashboard.

That became [CLM-0007](../../research/claims/CLM-0007-local-gains-do-not-establish-higher-level-improvement.md):

> **Individual or local gains do not by themselves establish collective or organizational improvement.**

The important words are **by themselves**. A local gain can absolutely contribute to a higher-level gain; it just does not complete the proof.

## Claims love changing level in the middle of the sentence

Once I started noticing this, a lot of AI discussion became structurally funny. A study measures faster completion on a short task; the summary says **knowledge-worker productivity**; the press release says **the future of work**; the CEO quote says **transformation**; by the time the result reaches LinkedIn, somebody's grandchild has a four-day workweek.

The original experiment may be perfectly good. The claim has simply traveled through several levels of analysis without buying a ticket.

We were guilty of milder versions in our own drafts. `Better with AI` wanted to become `better workflow`; `less email time` wanted to become `organizational productivity`; `better practice` wanted to become `learning`; `higher-rated stories` wanted to become `more creativity`. Every jump sounds plausible because the neighboring concepts are related. Related is not identical.

## `AI works` needs coordinates

By the end of the evidence intake, I stopped trusting a positive or negative AI result until I could answer a few boring questions: better at what, for whom, under what intervention, compared with what, at what level, and over what horizon. Those are not six new framework boxes. They are coordinates that tell you what was actually measured.

Changing one coordinate can reverse the story. The [Jagged Frontier](../../research/sources/dellacqua-2026-jagged-frontier.md) work was built around that problem at the task level: AI could substantially improve performance on some tasks and hurt it on others inside a seemingly related professional workflow. The experienced open-source developer experiment gave us a negative time result in a population that expected the opposite. The entrepreneurship experiment in our later intake produced worker-baseline heterogeneity pointing in the opposite direction from several studies where lower-baseline or less-experienced participants gained more. The legal-assistance study changed the assistance design while keeping the broad task family fixed. The mathematics experiment changed both assistance form and outcome horizon.

There is no honest one-dimensional axis where all of these line up from `AI bad` to `AI good`. That is why [CLM-0005](../../research/claims/CLM-0005-ai-effects-are-conditional.md) ended up broader than a simple task-fit warning:

> **Do not assume a favorable AI result transfers uniformly across tasks, populations, assistance designs, outcomes, or time horizons.**

This is not an excuse to say nothing. It is a rule for saying the thing you actually measured.

## Scope does not have to sound like an apology

One of the manuscript's recurring style failures was taking a strong result and immediately surrounding it with sandbags until the reader could no longer see it. We did that because the research machinery was very good at finding ways a sentence could overreach, and the prose sometimes reacted by sounding terrified of its own nouns.

The better move is to put the boundary into the result itself. `AI improves learning` is too broad. A paragraph beginning `In one bounded randomized high-school mathematics experiment, under conditions not necessarily representative of...` is accurate and unreadable. The useful sentence is: **In the Bastani mathematics experiment, unrestricted GPT improved assisted practice but the same group did worse than control on the later unassisted exam.**

Now the result is strong and the boundary is visible. You do not need to rebuild the fence after every sentence.

## Positive and negative findings deserve the same discipline

People who dislike AI love a negative finding with no coordinates. People who sell AI love a positive finding with no coordinates. Same error, different merch.

The experienced-developer slowdown does not mean AI makes programmers slower. The customer-support gains do not mean AI makes workers more productive in general. The mathematics penalty does not mean AI causes deskilling. The P&G result does not mean one person plus AI replaces teams generally. The creativity result does not mean AI destroys culture. The enterprise email result does not mean copilots transform organizations.

Each result is interesting enough without promoting it. In fact, keeping the measurement honest often makes the finding **more** interesting. `AI is good/bad for work` is boring; `the same broad class of tool can improve immediate output while later unaided performance moves differently under another assistance design` is a real design problem.

## What changed because of this

Before calling an AI result a success, I now want one sentence that would still make sense if every marketing adjective disappeared:

> **For this population, this assistance design changed this outcome relative to this comparator over this time horizon.**

Then ask whether that is actually the outcome the decision cares about. If I am buying a tool because I want faster email, email time may be enough. If I am redesigning a job, email time is not an organization strategy. If I want students to pass an exam without AI, assisted homework performance is not the final metric. If I want more varied creative output, an evaluator's rating of each item is not the whole objective. If I want a human to learn, the quality of the artifact produced while the model is doing half the thinking is not the same measurement as what the human can later do alone.

The question sounds almost childish: **Better at what, exactly?** I wish we had asked it more often before inventing the rest of the machinery, because the next question is whether all that machinery was actually worth the trouble.

---

## Draft support / revision notes — remove before publication

- Restore conventional citations/endnotes for Bastani, Brynjolfsson, Doshi & Hauser, Dillon, Dell'Acqua/Jagged Frontier, METR OSS developer study, Otis, Nielsen, and other studies retained in final prose.
- Bastani guardrailed tutor: say it avoided the unrestricted condition's penalty but did not show later unassisted improvement over control.
- Brynjolfsson outage pattern is suggestive learning evidence, not a matched randomized durable-capability test.
- Doshi/Hauser similarity is a collective output property, not automatic welfare/cultural harm.
- Dillon did not detect broad measured task reorganization; absence of detected change is not proof of no organizational benefit.
- CLM-0007 deliberately stops at collective/organizational outcomes, not universal `system-level` welfare.
- Keep `coordinates` as explanatory prose, not a new formal ontology.