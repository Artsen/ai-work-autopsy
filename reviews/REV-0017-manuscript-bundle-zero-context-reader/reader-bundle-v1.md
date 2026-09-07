# REV-0017 reader bundle

This packet contains four drafted sections from a larger report. The section numbers intentionally skip: Sections 0, 1, and 4 have not been drafted yet and are not included here. Later sections are also outside this packet.

Evaluate the argument actually visible below. Do not assume omitted sections repair substantive problems you notice. At the same time, distinguish a real argument gap from an ordinary transition or setup that could reasonably belong in an omitted section.

The four sections below are reproduced from the committed manuscript drafts in manuscript order.

---

# 2. The framework we wanted to be true

Status: **prose pilot V1 — reader-facing draft, not final manuscript**

At one point, this project had a very nice framework.

That sentence should already make you suspicious.

The framework was:

> **Choose -> Ground -> Collaborate -> Verify -> Compound**

It was memorable. It looked good in a diagram. It covered a lot of things that genuinely matter when people work with AI. It had verbs, which is usually a warning sign that somebody is about to make a slide deck.

And for a while, I liked it.

Not just because it was tidy. It was useful.

`Choose` forced the question of whether AI should be doing the task at all, or whether the work should be human-only, AI-only, delegated, routed, escalated, or done interactively.

`Ground` forced attention onto context, evidence, freshness, source quality, and what information the model was actually working from.

`Collaborate` captured the fact that some work improves through iteration rather than one-shot prompting.

`Verify` made checking the output a first-class part of the workflow rather than an apology at the end.

`Compound` tried to capture the need to preserve useful state: decisions, memory, provenance, lessons, intermediate work, and whatever else keeps a long-running project from becoming conversational amnesia with better typography.

If you squint, it still sounds pretty reasonable.

That was the problem.

A framework can sound reasonable long after it stops explaining the thing it claims to explain.

---

## The first job of the framework was to give us something to attack

The five verbs were never supposed to be sacred.

Early in the project, we wrote explicit kill criteria for them.

That sounds dramatically more scientific than it was. The point was simply to stop the usual framework behavior where every counterexample gets absorbed by changing the definition after the fact.

If `Collaborate` failed, we were not allowed to quietly redefine collaboration as "any situation where a human and AI are both somewhere in the system."

If `Compound` turned out to contain two unrelated things, we were not allowed to keep the box merely because we liked the word.

If the whole model became equivalent to:

> use AI appropriately, provide good information, check the work, and remember useful things

then congratulations: we had invented common sense with arrows.

The kill criteria said the whole framework should be abandoned if, among other things:

- a simpler model explained the evidence just as well;
- the evidence clustered around different constructs;
- the parts stopped producing distinct operational decisions;
- the project's own experiments repeatedly contradicted the diagram.

There was also an anti-loophole rule:

> A failed component could not be saved merely by broadening its definition until the counterexample fit inside.

That rule ended up mattering more than I expected.

Because once the research started producing real claims, the framework began to deform.

---

## Collaboration was not a stage

`Collaborate` was the first obvious casualty.

The original diagram made collaboration look like one of five peer stages in competent AI work.

But the allocation evidence kept pointing somewhere else.

Sometimes sustained human-AI interaction was useful.

Sometimes direct assistance was not the best arrangement.

Sometimes selective automation or routing was better.

Across the later meta-analytic evidence, the human+AI combination did not reliably beat whichever standalone actor was better.

Once that is true, `collaboration` stops looking like a universal stage and starts looking like one possible configuration.

The more useful question becomes:

> Who or what should do this part of the work, under what arrangement, and can that arrangement be changed if it performs badly?

That question already lives inside allocation.

Keeping `Collaborate` as a separate top-level box would have meant preserving the label after its distinct job had mostly disappeared.

So it got demoted.

Not because collaboration is useless.

Because **useful** and **top-level category** are not the same claim.

This distinction became a recurring annoyance throughout the project.

A thing can matter a lot and still not deserve its own box.

---

## Ground and Compound started leaking into each other

The next problem was state.

`Ground` was originally about giving the model the right information.

`Compound` was about preserving useful information and lessons across time.

Very clean on paper.

Less clean once the project itself got large.

Suppose a decision from three weeks ago is still sitting in project memory.

Is that `Ground`, because it is context conditioning the current task?

Or `Compound`, because it is durable retained state from earlier work?

Suppose a source was correct when added but has now been superseded.

Is the problem that the model was grounded badly today, or that the project compounded stale state yesterday?

Suppose the relevant evidence exists in the repo but the current workflow never actually uses it.

Again: grounding problem or memory problem?

The answer increasingly became: **that distinction is not doing useful work anymore.**

Prompt context, retrieved evidence, intermediate artifacts, durable memory, source provenance, freshness, supersession, and stale state are not the same thing. But they overlap around a broader control problem:

> What information and state are actually conditioning the work right now, and how do we know when that state is missing, stale, conflicting, or wrong?

That is not a final framework component. It is just a better description of the problem we were actually encountering.

`Compound` also contained something else entirely: learning from deployment outcomes and changing the workflow.

That is not just memory.

That is feedback.

So one box was trying to own both durable state and adaptation.

At that point the box was not deep. It was crowded.

---

## Verification refused to stay at the end

The arrow in the original model caused another problem.

`Verify` sat late in the sequence, after collaboration.

That suggests something like:

> do the work, then verify it.

But actual verification did not behave like that.

Sometimes you need to verify a source before it enters the context.

Sometimes verification changes whether AI should be trusted with the next step.

Sometimes a failed check sends the work back to a human.

Sometimes a deterministic check can settle one narrow property before any model is involved.

Sometimes an AI reviewer can surface a useful objection but cannot establish that the objection is correct.

Sometimes the right response to uncertainty is not another review; it is changing the evidence, changing the task allocation, or refusing to make the claim.

Verification was not a late stage.

It was cross-cutting.

And the research made another uncomfortable thing clearer: `having a verifier` is not the same as `having a valid verification process`.

A second model call can still share the same blind spot.

A human can review the wrong property.

A deterministic test can perfectly verify something irrelevant.

So the important question became less:

> Did we verify it?

and more:

> What failure are we trying to detect, and what does this particular check actually establish?

Again, the underlying concern survived.

The original box did not.

---

## The arrow itself became fiction

By now, even if you liked the five words individually, the sequence was becoming hard to defend.

Allocation was not a one-time first step. It could change after measurement.

Information/state mattered before, during, and after model execution.

Verification could happen anywhere.

Deployment outcomes could change future allocation, context, or checks.

The work looked less like:

> Choose -> Ground -> Collaborate -> Verify -> Compound

and more like a system with feedback loops, state changes, checks, and revisions happening at different points depending on the problem.

You can rescue almost any sequential framework from this problem by saying the arrows are "conceptual, not literal."

That is one of those sentences that should make the framework nervous.

If the boxes are not really stages, the arrows are not really order, the categories overlap, and multiple boxes have been broadened enough to share the same concerns, what exactly is the diagram still buying you?

At some point, the answer was mostly memorability.

Memorability is nice.

It is not enough.

---

## So we put the framework on trial

After the first five supported claims were synthesized, we ran a framework autopsy.

The project compared the existing five-part model against what those claims were actually saying.

A separate blind critique saw the same frozen problem without being shown the producer's proposed replacement.

Both pointed toward the same broad structural problems: the arrow-chain no longer fit, collaboration did not deserve peer status, `Compound` mixed state with feedback, and fewer or different control problems explained the surviving concerns more cleanly.

Important caveat: those were two model-mediated analyses inside the same project. Separate runs are provenance-distinct. They are not magically independent evidence because there were two of them.

The useful fact was not `two reviewers agreed, therefore truth`.

The useful fact was that the original framework triggered the kill criteria we had written before the autopsy:

- a simpler representation was available;
- the evidence was organizing around different boundaries;
- the five boxes were losing distinct operational roles.

So we retired it.

The decision record is blunt about what that meant:

> **Choose -> Ground -> Collaborate -> Verify -> Compound was no longer the project's organizing model.**

The underlying topics stayed.

The framework did not.

---

## This is where framework authors normally commit a second crime

Once you kill a five-part framework, there is an obvious next move.

Invent a better four-part framework.

We almost had one ready.

The producer synthesis suggested something like:

- Allocate
- State
- Evaluate
- Adapt

The blind critic preferred something closer to:

- Allocate
- Condition
- Evaluate

with feedback nested inside evaluation.

Both were cleaner than the original five verbs.

Both were also suspiciously available right when we were emotionally vulnerable from losing our diagram.

So we did not choose either one.

That decision felt inefficient at the time.

A framework is useful for writing. It gives you chapters. It gives you a diagram. It gives you a thing to put in the subtitle. It gives consultants something to put around a circle.

Not having one leaves you with a pile of overlapping claims and a sentence like:

> The replacement ontology remains provisional.

Nobody puts that on a coffee mug.

But choosing between three and four boxes because two model syntheses preferred different compressions would have been framework design by aesthetic vote.

The project needed a stronger test.

---

## Then we hid the framework from the evidence

That became EXP-0009.

The concern was straightforward:

> Maybe the framework had already shaped the research so much that every later synthesis was just discovering the categories we had trained ourselves to look for.

So we built a framework-scrubbed evidence corpus.

The blind clustering condition did not see the five verbs.

It did not see our claim IDs.

It did not see our source slugs, project-written titles, tags, caveats, `our_use` notes, claim links, or review prose.

It received 98 reviewed evidence records across 73 opaque source families and was asked to organize the evidence inductively.

The result was not:

> Great news, your five verbs were correct all along.

It also was not:

> Great news, there are exactly four replacement categories.

The blind condition produced **15 clusters**, no orphaned records, multiple cross-cutting relationships, forced-fit warnings, and an explicit verdict that a compact ontology was **ambiguous**.

That does **not** mean there are objectively fifteen categories of AI work.

A large part of the corpus contains methodological infrastructure — provenance, evidence semantics, artifact integrity, evaluation, observability, memory — because the project had researched the machinery needed to study itself. The clustering was one model-produced map of a mixed corpus, not the periodic table of human-AI collaboration.

What mattered was the shape.

The evidence did not collapse back into one obvious little staircase.

Several of the project's existing claim boundaries reappeared cleanly or partially: allocation, context/state failures, evaluation reliability, heterogeneous task fit.

Other clusters cut across the claim set.

One coherent cluster around critical thinking, trust, and metacognition did not have a single canonical claim counterpart at all.

And the clustering itself warned about forced fits.

That was enough to answer the **remaining replacement question**:

> EXP-0009 gave us no warrant to canonize another compact framework yet.

Not a new framework.

Permission to stop pretending we needed one immediately.

---

## The failure was useful

There is a temptation to tell this story as if the original framework was a mistake.

I do not think that is quite right.

It was useful research bait.

It gave the project something concrete enough to disagree with.

It generated hypotheses, boundaries, and questions.

It made it possible to write kill criteria before the project knew exactly how the evidence would turn out.

And because it was explicit, we could later see where it stopped fitting.

A vague worldview cannot fail cleanly.

A diagram can.

That is one reason I am glad the old framework is still in the repository instead of being quietly replaced by whatever we think now.

The embarrassing version is part of the evidence.

It shows that the current conclusions were not obvious from the beginning.

It also catches a particular human failure mode in AI-assisted work: the model is not the only thing with incentives to preserve a good story.

I had one too.

The five verbs were memorable. They made the project legible. They looked like something a report could be built around.

Once you invest in an organizing idea, every new piece of evidence arrives with a secondary question attached:

> Can I fit this into what I already built?

Sometimes the answer should be no.

---

## What survived instead

The project did not end up with nothing.

Several recurring problems survived the rearrangements so far:

- deciding how humans and AI should be configured for a task;
- making sure relevant and current information actually conditions the work;
- matching checks to the property or failure they can really observe;
- measuring the outcome you actually care about and revising the arrangement when reality disagrees.

Those are useful practitioner questions.

They are also **not** being presented here as four universal stages, four exhaustive components, or a newly branded operating system for human civilization.

That distinction matters.

A reader-facing report needs structure. Evidence does not owe us a clean ontology merely because structure makes writing easier.

For now, the project is more comfortable with overlapping claims, recurring control problems, and multiple views that answer different questions.

Less satisfying than a five-step diagram.

Harder to sell on LinkedIn.

Probably closer to what the evidence actually earned.

The framework we wanted to be true did useful work.

Then it failed the test we built for it.

So we kept the failure.

---

# 3. Configuration is a hypothesis, not a default

Status: **prose pilot V1 — reader-facing draft, not final manuscript**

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

An effective human-AI policy can, in some settings, involve **less** direct human-AI interaction.

This was one reason the old `Collaborate` box lost top-level status in this project. Collaboration is a configuration you can choose. It is not automatically the advanced form of AI use.

---

## A better AI prediction can still fail to improve the assisted human

Professional radiology gives us another version of the problem.

In one experiment, AI predictions were more accurate than most of the participating radiologists.

You might expect that showing those predictions to the radiologists would raise average diagnostic quality.

It did not.

Contextual clinical history helped. The AI prediction, on average, did not improve the assisted radiologist's diagnostic quality.

Under the study's estimated environment, conditional assignment among human, AI, and assisted-human configurations was preferable for many cases to simply giving the AI output to every radiologist.

Again, this does not establish a universal routing rule.

It does not establish that radiologists should be replaced by AI.

It does not even establish that the same result would survive a different interface, different calibration, different case mix, or different model.

It shows something much less cinematic in this setting:

> A strong component does not guarantee a strong combination.

The system is not just `human accuracy + AI accuracy`.

How information is presented and how decision responsibility is allocated can change the resulting system performance.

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

A system can fail because the model is weak. It can also fail because an individually strong model has been inserted into an information or decision arrangement that does not improve the combined outcome.

That distinction matters because the fix is different.

---

## There is no universal worker cheat code

Configuration also includes who the system is being designed for.

A tempting story appears in several studies: lower-experience or lower-baseline participants sometimes benefit more from AI.

That happened in customer support.

It appeared in professional writing.

It appeared in some software-development evidence.

It appeared in peer support among people who said they had more difficulty providing support.

Then another experiment with entrepreneurs showed the direction reversing: lower-baseline entrepreneurs did worse while higher-baseline entrepreneurs improved.

That does not mean the earlier pattern was fake.

It means `experience`, `skill`, `baseline performance`, and `self-identified difficulty` are not one universal moderator hiding under four names.

The tasks are different. The assistance designs are different. The measured outcomes are different.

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

That list is illustrative, not a taxonomy of every possible system.

It is a reminder that `human + AI` is not one treatment.

The right comparison also depends on what you care about.

If you care about supporting workers, compare against workers alone.

If you care about maximizing output quality, compare against the strongest plausible standalone or alternative workflow too.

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

---

# 5. Verification is not a magic second opinion

Status: **prose pilot V1 — reader-facing draft, not final manuscript**

There is a comforting ritual in AI-assisted work:

1. ask the AI to do something;
2. ask another AI to check it;
3. feel better.

Sometimes step two helps.

The feeling in step three is not evidence that it did.

This project spent an embarrassing amount of time learning that `another reviewer` and `another line of defense` are not the same thing.

A fresh chat window creates separation.

A different model creates a different configuration.

A human reviewer creates a different kind of reviewer.

A test creates an executable check.

None of those labels, by themselves, tell you whether the check can actually see the failure you care about.

That is the central verification problem.

---

## Another model call is another observation, not automatically another line of defense

Suppose a model writes a summary and then you ask a second model to critique it.

What have you gained?

Maybe a lot.

The second model may notice a contradiction the first one missed. It may understand the domain better. It may be more sensitive to a particular error. It may be given primary evidence the producer never saw. It may be prompted adversarially instead of being asked to continue the same story.

Or it may confidently reproduce the same mistake.

A separate call gives you **procedural separation**.

It does not automatically give you **epistemic independence**.

Those are different propositions.

The evidence behind this project's first claim points in several directions at once.

Self-review can inherit bias toward a model's own output.

Critique ability is not identical to generation ability.

More debating agents do not automatically beat strong simpler baselines.

Reviewer performance can depend on the kind of failure being tested.

Individual LLM-judge calls can be unstable.

At the same time, adversarial review can help when critics expose useful evidence or perspectives the judge did not otherwise have. Repeated model sampling can sometimes add value even when nobody has established formal independence. Calibrated automated reviewers can be useful when they are allowed to abstain instead of bluffing through every case.

So the evidence does not support:

> AI review is useless.

It supports something much less emotionally satisfying:

> **Reviewer count does not tell you what new failure coverage you bought.**

That has become one of the project's recurring rules.

Artifact count is not evidence independence.

Reviewer count is not evidence independence.

Model count is not evidence independence.

Session count is not evidence independence.

Procedural separation can matter. It just is not the same thing as proving the errors became independent.

---

## Different logo, same blind spot

There is a version of this problem that sounds very sophisticated:

> I used Model A to produce the answer and Model B to verify it, so the verification was independent.

Maybe.

But `different provider` or `different model family` is still only a provenance fact until you know something about the failures.

Two reviewers can inherit the same bad premise from the prompt, rely on the same incomplete evidence, or simply find the same wrong answer plausible.

Conversely, the same model can sometimes be useful on a second pass because stochastic sampling, a different prompt, withheld producer context, or an adversarial role exposes a different error.

So `same model` does not prove uselessness either.

The useful measurement target is not the logo.

It is closer to:

> What additional errors did this reviewer catch, what did both miss, and what new false positives did the reviewer introduce?

That is messier than `we used three agents`.

It is also much closer to what we actually care about.

This project eventually stopped counting its own blind and informed model reviews as independent confirmations. We still use them. They are useful probes. But the receipt says what they are: distinct calls under distinct conditions, not magically independent evidence because we opened another window.

---

## Deterministic does not mean complete

If AI reviewers are fallible, the obvious reaction is:

> Fine. Use tests.

Yes.

Please use tests.

Deterministic checks are some of the best verification tools we have because they can be cheap, repeatable, scalable, and brutally unpersuadable.

A schema validator does not care how confident the model sounds.

A checksum does not get charmed by a persuasive paragraph.

A unit test can rerun the same property a thousand times without getting tired.

This is excellent.

It is also bounded by the oracle.

One study in the reviewed evidence examined erroneous software patches that passed the original SWE-Bench tests. The tests executed correctly. The problem was that the test suite did not fully specify the issue well enough to reject all bad patches.

That is not deterministic verification failing because deterministic verification is bad.

It is deterministic verification succeeding at a narrower job than somebody wanted it to certify.

The distinction matters:

> Passing a test proves that you passed **that test**.

It does not prove that the test captured every property implied by the human requirement.

A deterministic oracle can be objective and incomplete at the same time.

This is why `we have tests` is not the end of verification design.

You also have to ask whether the tests can observe the failure you are afraid of.

---

## Human review is not the escape hatch

At this point somebody usually moves the gold standard one level up:

> Okay. The AI can review first, the tests can check what they can, and then a human signs off.

Sometimes that is exactly the right workflow.

But `human` is also a verifier type.

It is not a certificate of validity.

A human can misunderstand the requirement.

A human can skim.

A human can anchor on the model's framing.

A human can check style while missing factual support.

A human can approve an output because the test suite passed and assume the tests established more than they did.

The project does not currently have evidence that makes humans a universal final verifier across all of these tasks, and it does not need that claim.

Human attention is valuable precisely where judgment is still doing work: ambiguous requirements, architecture, intent, unresolved evidence, novel edge cases, value tradeoffs, or failures expensive enough that cheap checks are not sufficient.

That is a resource-allocation argument, not a declaration that humans are epistemically pure.

The human can be the original hallucination source.

I have personally found this to be an inconvenient design constraint.

---

## Ask what the check establishes

The project eventually ended up with a more useful question than:

> What is the strongest verifier?

The question is:

> **What are we trying to establish, and what can this check actually observe?**

Suppose the failure is malformed JSON.

Use a parser or schema validator.

Suppose the failure is a broken code path with a well-specified expected behavior.

Use an executable test.

Suppose the failure is that a research claim misrepresents a paper.

Compare the claim with the primary evidence.

Suppose the failure is a subtle architectural concern not captured by existing invariants.

Use targeted review from something capable of reasoning about the architecture.

Suppose the reviewer itself is uncertain.

Maybe uncertainty should route the case somewhere else instead of being converted into a confident PASS.

The tool category comes **after** the failure definition.

That inversion sounds minor.

It changes a lot.

---

## A strong reviewer can still be the wrong reviewer

LLM reviewers are not uniformly good or bad.

One study in the reviewed corpus found that cross-model auditor effectiveness varied with the failure category being tested. A selector calibrated to known bias types could outperform simply using the strongest fixed auditor in that setting.

That is a more interesting result than `Model X is the best critic`.

It says reviewer quality can be conditional on the thing you are asking it to detect.

A model good at code defects may be poor at citation support.

A model good at factual contradiction may be poor at catching a loaded human premise.

A reviewer that aggressively flags possible problems may have useful recall and still create enough false positives to waste human attention.

The general principle is not that every project needs a sophisticated reviewer router.

The evidence does not establish that.

The principle is:

> **Verifier type alone does not determine verifier validity.**

The same applies to humans, tests, model critics, and whatever new reviewer category someone invents next month.

---

## Stability is not correctness either

LLM-as-a-judge creates another seductive metric: agreement.

If repeated judge calls converge, that feels reassuring.

And it can be useful. If a judge is noisy, repeated evaluation or aggregation may improve stability.

But a stable judge can be stably wrong.

One of the reviewed studies specifically separates judgment stability from factual correctness. Repeated agreement tells you something about variance. It does not automatically tell you that the underlying criterion is valid or that the judge is aligned with the property you actually care about.

This is the same pattern again.

We keep trying to let one measurement impersonate another.

Consistency is not correctness.

Another call is not independence.

A test pass is not complete specification.

A human signature is not infallibility.

The words are different. The error is familiar.

---

## Let uncertainty be an output

A lot of verification systems force every check into:

> PASS / FAIL

That can be convenient for automation.

It can also manufacture certainty.

One reviewed evaluation approach calibrated LLM judges so they could handle cases they were sufficiently confident about and abstain or escalate uncertain preference judgments while maintaining a target level of human-agreement risk in that particular setting.

That does not prove every verification workflow should use the same mechanism.

It does establish something useful in at least one regime:

> A verifier does not have to pretend every case is equally decidable.

`I don't know` can be a routing signal.

The next route could be primary evidence, a stronger automated check, repeated evaluation, an adversarial reviewer, a human, or simply holding the claim until better evidence exists.

Which route is best depends on the task, the available checks, and the cost of being wrong.

The evidence does not give us one universal escalation ladder.

Good.

We already killed one of those.

---

## Verification is routing, not a staircase

That sentence is now part of this project's operating architecture:

> **Verification is routing, not a staircase.**

It needs a warning label.

The research supports the narrower empirical principle that verifier category alone does not determine verifier validity.

The broader architecture — complementary checks, escalation paths, residual-risk thresholds, human attention, cost-of-escape decisions — is an engineering policy we chose because it fits that evidence and the problems in this project.

The studies did **not** collectively prove that our exact architecture is universally optimal.

That distinction matters.

An operating rule can be reasonable without pretending the literature uniquely derived it.

Our version works roughly like this:

1. define the property or failure;
2. use a cheap, valid check if one can actually observe it;
3. compare against primary evidence when the property is evidentiary;
4. use model critics as fallible detectors where they add useful coverage;
5. let uncertainty or disagreement escalate instead of being hidden;
6. spend human judgment where ambiguity remains important enough to justify it.

Yes, this is another numbered list in a report that keeps yelling about frameworks.

No, it is not a universal six-stage law.

It is an implementation policy.

If a simpler valid oracle exists, use it.

If the policy adds more review theater than error detection, change it.

---

## What another reviewer should have to earn

The practical question I now ask about an additional reviewer is not:

> Can we add another review pass?

Of course we can. AI is extremely good at making more AI happen.

The question is:

> What do we expect this pass to catch that the existing checks do not?

A useful extra reviewer might contribute:

- different evidence;
- different failure sensitivity;
- different domain capability;
- an adversarial incentive;
- a genuinely different framing;
- useful stochastic repetition when variance itself is the problem.

Those are design hypotheses, not guaranteed sources of independence.

Then measure the marginal value where the stakes justify it:

- what new errors were found;
- what both reviewers missed;
- what false positives were added;
- how much human adjudication the extra review created;
- whether the catch was worth the cost.

That is much less glamorous than a diagram with five agents arguing in colored boxes.

It is also the difference between a review process and a reviewer collection.

---

## The second opinion still matters

After all that skepticism, the conclusion is not:

> Never ask for a second opinion.

This entire project would be an odd place to make that claim.

Adversarial model reviews repeatedly found real wording problems, hidden assumptions, scope errors, and methodology bugs in our own work.

The first zero-context manuscript reader already found places where technically supportable prose was confusing or looked more certain than intended.

The value was real.

The mistake would be turning that usefulness into a magical property of `more review`.

A second opinion is evidence about what a second reviewer saw.

It may be extremely useful.

It may be correlated with the first.

It may be wrong.

It may be right for a reason you did not anticipate.

It may expose the fact that your supposedly objective test was checking the wrong thing.

The job of verification is not to assemble the most impressive committee.

It is to reduce uncertainty about the property that actually matters.

Start there.

---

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
