# 3. Configuration is a hypothesis, not a default

Status: **prose pilot V0 — reader-facing draft, not final manuscript**

A lot of AI advice contains an unstated default:

> Keep the human in the loop.

It sounds responsible.

Sometimes it is.

It is also not a complete system design.

`Human in the loop` can mean almost anything. The human might be writing the first draft while AI critiques it. The AI might generate a draft while the human approves it. The AI might rank cases and hand uncertain ones to people. The human might see the AI's prediction, or not see it. The AI might automate some cases, summarize others, highlight evidence, propose options, or simply sit there waiting for somebody to ask it a question.

Those are different interventions.

Calling all of them `human + AI` is a little like evaluating transportation by comparing `person + vehicle` against walking.

You have hidden most of the design inside the plus sign.

---

## Augmentation is not synergy

One of the cleanest reasons to care about this comes from a meta-analysis by Vaccaro and colleagues.

They separated two questions that are very easy to collapse.

First:

> Does the human perform better with AI than the human performs alone?

Call that **augmentation**.

Second:

> Does the human+AI combination outperform whichever standalone actor — the human or the AI — was already better?

Call that **synergy**.

Those are not the same bar.

Across 106 experiments in the review, human+AI systems improved on humans alone on average.

That sounds like the familiar success story.

But against the stronger standalone baseline, the pooled result went the other direction: the combined system underperformed whichever standalone actor was better on average.

That does not mean people should be removed from AI-supported work.

It does not mean AI-only is the universal answer.

The review covered heterogeneous tasks, systems, populations, and metrics, with a literature window ending in mid-2023. Some combinations did achieve synergy. Task type and relative human-versus-AI capability changed the result materially.

The useful lesson is narrower:

> **Making the human better is not the same as building the best-performing system.**

If your goal is to support a person, augmentation may be exactly the right success criterion.

If your goal is to maximize system performance, you need the stronger comparison too.

That sounds obvious after somebody gives the two comparisons different names.

Before that, they both tend to become `human + AI worked`.

---

## Sometimes giving the human more AI adds almost nothing

A fact-checking experiment makes the configuration problem more concrete.

The researchers compared several policies for dividing cases between people and AI.

One policy automated cases where the AI was confident and sent uncertain cases to humans while also showing those humans the AI prediction.

Another, simpler policy automated confident cases and sent the rest to humans **without** the AI prediction.

In that experiment, the two policies were statistically indistinguishable. The extra direct AI assistance to the human added negligible value beyond selective automation.

That is a very specific result.

Binary fact checking is not open-ended research, writing, programming, or strategy work. The best policy depended on the task's particular human/AI information and error structure.

So the lesson is not:

> Stop showing humans what the AI thinks.

The lesson is:

> Do not assume that more direct interaction is where the value comes from.

Sometimes the important design choice is which cases should be automated, which should be delegated, and what information each actor should receive.

The smartest human-AI workflow can, in some settings, involve **less** human-AI interaction.

This was one reason the old `Collaborate` box lost top-level status in this project. Collaboration is a configuration you can choose. It is not automatically the advanced form of AI use.

---

## A better AI prediction can still fail to improve the assisted human

Professional radiology gives us another version of the problem.

In one experiment, AI predictions were more accurate than most of the participating radiologists.

You might expect that showing those predictions to the radiologists would raise average diagnostic quality.

It did not.

Contextual clinical history helped. The AI prediction, on average, did not improve the assisted radiologist's diagnostic quality.

Under the study's estimated environment, conditional assignment among human, AI, and assisted-human configurations was preferable for many cases to simply giving the AI output to every radiologist.

Again, this does not prove a universal routing rule.

It does not prove radiologists should be replaced by AI.

It does not even prove the same result would survive a different interface, different calibration, different case mix, or different model.

It proves something much less cinematic:

> A strong component does not guarantee a strong combination.

Human and AI errors, information, incentives, confidence, and decision rights interact.

The system is not just `human accuracy + AI accuracy`.

How information moves between them matters.

---

## And sometimes direct assistance works extremely well

At this point it would be easy to accidentally turn the chapter into a manifesto for routing, automation, and leaving the poor human alone.

The evidence does not support that either.

In a preregistered field experiment with hundreds of Procter & Gamble professionals, individuals using generative AI produced product-innovation solutions with quality comparable to two-person human teams working without AI. AI-assisted individuals also crossed normal functional boundaries more often than workers without the tool.

That is substantial positive evidence for direct AI-assisted individual work.

In another randomized experiment on bounded professional-writing tasks, people using ChatGPT completed the work faster and produced higher-rated output. Lower initial performers saw larger quality gains in that setting.

These are not awkward exceptions we need to explain away.

They are the point.

The chapter is not arguing that `less collaboration is better`.

It is arguing that **the configuration is part of the treatment**.

If one arrangement works well, record what the arrangement actually was instead of translating it into `AI is good` or `human + AI is best`.

---

## `AI-assisted` can hide the thing that caused the result

Even when the human and AI roles look similar on paper, assistance design can change the outcome.

A legal-work experiment is a useful example.

Participants received different forms of AI assistance while doing the task.

AI-generated highlighting improved performance where AI-generated summaries alone did not. Combining highlighting with summaries was less efficient than highlighting alone, even though it still improved efficiency over no assistance.

All of those conditions could be described casually as:

> lawyers used AI

That description throws away the experimental variable.

The same problem appears elsewhere in the evidence.

In the mathematics study from the previous chapter, unrestricted GPT and a teacher-designed tutor both counted as `AI assistance`, but they produced different later unaided outcomes.

In peer support, the AI did not simply replace the writer. It supplied just-in-time feedback around a response the human was composing, and measured empathy improved.

So `AI access` can be too crude a label.

Generation is not feedback.

Summarization is not highlighting.

Prediction disclosure is not routing.

Automation is not tutoring.

A system can fail because the model is weak. It can also fail because a perfectly capable model has been inserted into a bad information or decision arrangement.

That distinction matters because the fix is different.

---

## There is no universal worker cheat code

Configuration also includes who the system is being designed for.

A tempting story appears in several studies: lower-experience or lower-baseline participants sometimes benefit more from AI.

That happened in customer support.

It appeared in professional writing.

It appeared in some software-development evidence.

It appeared in peer support among people who said they had more difficulty providing support.

Then another experiment with entrepreneurs showed the direction reversing: lower-baseline participants worsened while stronger businesses improved.

That does not mean the earlier pattern was fake.

It means `experience`, `skill`, `baseline performance`, and `self-identified difficulty` are not one universal moderator hiding under four names.

Different tasks demand different kinds of judgment. Different assistance designs remove different bottlenecks. Different users may be better or worse at noticing when the AI is helping versus confidently driving into a ditch.

The current evidence is enough to kill the shortcut:

> AI helps novices more.

It is not enough to replace it with the opposite shortcut.

---

## Treat the deployment as a local hypothesis

This is where the word **configuration** earns its keep.

Instead of asking:

> Should humans collaborate with AI?

ask something closer to:

> For this task, population, assistance design, outcome, and time horizon, which arrangement should we expect to work best — and what evidence would make us change it?

The possible arrangements might include:

- human alone;
- AI alone;
- human with AI-generated information;
- AI draft with human approval;
- human draft with AI feedback;
- selective automation;
- routing by uncertainty or case type;
- escalation to a human;
- sustained human-AI iteration;
- different interfaces exposing the same underlying model.

That list is not a taxonomy of every possible system.

It is a reminder that `human + AI` is not one treatment.

The right comparison also depends on what you care about.

If you care about supporting workers, compare against workers alone.

If you care about maximizing output quality, compare against the strongest plausible standalone or alternative workflow too.

If you care about error coverage, look at where the actors fail differently.

If you care about learning, measure later unaided performance rather than assuming current assistance creates durable capability.

If you care about organization-level outcomes, do not stop at individual task speed.

The configuration and the success metric have to fit each other.

---

## This is not a universal router

There is an obvious way to overreact to all of this.

Build a giant decision tree that claims to tell you, in advance, whether every task belongs to a human, AI, or some precise combination.

The evidence does not earn that.

The fact-checking and radiology studies had structured tasks and unusually explicit information environments. They could estimate or validate policies that would be much harder to specify for open-ended work.

The cross-domain meta-analysis found substantial heterogeneity rather than one simple rule.

Even worker characteristics changed direction across settings.

So the practical discipline is more modest:

1. **Name the configuration.** Do not write `used AI` when what you mean is `AI summarized documents and the human made the final decision`.
2. **Name the alternatives.** Human alone is not always the only comparator that matters.
3. **Name the outcome.** Speed, correctness, quality, later capability, and organization-level effects are not interchangeable.
4. **Test where the stakes justify it.** A deployment is a local hypothesis, not proof that the same arrangement transports elsewhere.
5. **Keep it revisable.** If the observed result disagrees with the theory, change the configuration instead of broadening the story until it sounds successful again.

This is not a new five-step framework hiding in numbered-list clothing.

It is a way to stop the plus sign in `human + AI` from doing all the design work.

The strongest conclusion the current evidence supports is not:

> Humans should always stay in the loop.

or:

> AI should replace the human whenever it can.

It is:

> **The arrangement is part of what you are testing.**

And if you cannot describe the arrangement precisely enough to compare it with an alternative, you probably do not yet know what your success result applies to.
