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
