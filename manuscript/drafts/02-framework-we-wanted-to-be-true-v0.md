# 2. The framework we wanted to be true

Status: **prose pilot V2 — reader-facing draft, not final manuscript**

At one point, this project had a very nice framework:

> **Choose -> Ground -> Collaborate -> Verify -> Compound**

It was memorable, easy to diagram, and built from concerns that still matter.

`Choose` asked whether AI should do the task at all, or whether the work belonged with a human, the model, or some mixture of delegation and interaction.

`Ground` focused on context, evidence, freshness, source quality, and what information the model was actually using.

`Collaborate` captured iterative human-AI work instead of one-shot prompting.

`Verify` made checking the output part of the workflow.

`Compound` tried to preserve useful state: decisions, memory, provenance, lessons, and intermediate work.

The framework was useful. It was also tidy enough that we needed a way to kill it before we became too attached to the diagram.

---

## We wrote the kill criteria before the autopsy

Early in the project, we wrote explicit conditions under which the five-verb model should be abandoned.

The point was practical: frameworks are very easy to save after the fact. A counterexample appears, the definition gets broader, and suddenly the framework explains everything again because its categories no longer have sharp jobs.

If `Collaborate` failed, we were not allowed to redefine collaboration as any situation where both a human and AI existed somewhere in the system. If `Compound` turned out to contain unrelated ideas, we were not allowed to keep the box because the word was convenient.

The framework was supposed to lose if a simpler representation explained the evidence just as well, if the evidence clustered around different boundaries, if the boxes stopped producing distinct operational decisions, or if the project's own experiments repeatedly contradicted the sequence.

That anti-loophole rule ended up doing real work.

---

## Collaboration stopped behaving like a stage

The allocation evidence was the first major problem.

Sometimes sustained human-AI interaction worked well. In other settings, selective automation or routing was competitive with routine direct assistance. Later meta-analytic evidence also showed that human+AI combinations could improve on humans alone without reliably beating whichever standalone actor was already stronger.

Once the configuration can legitimately be human-only, AI-only, routed, selectively automated, or deeply interactive depending on the task, `Collaborate` no longer looks like one universal stage in competent AI use.

The more useful question is:

> Who or what should do this part of the work, under what arrangement, and what result would make us change that arrangement?

Collaboration still matters. It just stopped earning a peer box of its own.

---

## Ground and Compound started leaking into each other

The next problem was state.

`Ground` was about giving the model the right information. `Compound` was about preserving useful information and lessons across time. That distinction looked cleaner on paper than it did inside a growing project.

A decision from three weeks ago can be durable project memory and current task context at the same time. A source can be correctly retained and still be stale. Relevant evidence can exist in the repository while the current workflow fails to use it.

Prompt context, retrieved evidence, durable memory, source provenance, freshness, supersession, and intermediate artifacts are not one thing. But the old Ground/Compound split was no longer helping us reason about the problem.

A better description was emerging:

> What information and state are conditioning the work now, and how do we detect when that state is missing, stale, conflicting, or wrong?

`Compound` also carried another concern: changing the workflow based on what happened after deployment. That is feedback and adaptation, not merely retained memory.

One box had started carrying two different jobs.

---

## Verification refused to stay at the end

The arrow caused its own trouble.

Putting `Verify` late in the sequence implies something like: do the work, then check it.

Real verification did not behave that way. A source may need checking before it enters context. A failed check may change task allocation. A deterministic test may settle one property before a model is involved. An AI reviewer may surface a useful objection without establishing that the objection is correct.

The evidence also made a second distinction unavoidable: having a verifier is not the same as having a valid verification process. A second model can share the first model's failure. A human can inspect the wrong property. A deterministic test can execute perfectly while specifying too little.

The useful question became:

> What failure are we trying to detect, and what does this particular check actually establish?

Verification survived. Its place in a five-step arrow did not.

---

## The arrow became harder to defend than the boxes

By this point, allocation could change after measurement, information/state mattered throughout the work, verification could happen almost anywhere, and deployment outcomes could change future configuration.

The system looked less like a sequence and more like work with feedback loops, changing state, checks, and revisions.

You can always rescue a sequential diagram by saying the arrows are only conceptual. That move has a cost. If the boxes overlap, the order is not really an order, and the categories need increasingly broad definitions to survive, the diagram may still be memorable while explaining less and less.

Our five verbs reached that point.

---

## The framework autopsy

After the first five supported claims were synthesized, we compared the five-part model with what those claims were actually saying. A separate blind critique saw the same frozen problem without seeing the producer's proposed replacement.

Both analyses identified the same broad structural pressures: collaboration no longer deserved peer-stage status, `Compound` mixed state with feedback, verification was cross-cutting, and the arrow-chain no longer matched the work.

Those were two model-mediated analyses inside one project. Separate runs gave us separate receipts, not magical epistemic independence.

The important result was simpler: the old framework triggered the kill criteria we had written before the autopsy.

So we retired it.

The underlying topics stayed. The five-box organizing model did not.

---

## We nearly replaced it immediately

Once the five verbs were dead, cleaner replacements were easy to invent.

One synthesis suggested something like Allocate / State / Evaluate / Adapt. A blind critic preferred a smaller Allocate / Condition / Evaluate compression with feedback nested elsewhere.

Either would have made the report easier to package. Neither had earned authority just because it was neater than what came before.

Choosing between them at that point would have been framework design by aesthetic vote.

So we left the replacement provisional and built a harder test.

---

## We hid the framework from the evidence

EXP-0009 asked whether our own categories had already shaped the research so strongly that later synthesis would merely rediscover them.

We built a framework-scrubbed version of the reviewed corpus. The blind clustering condition did not see the five verbs, our claim IDs, source slugs, project-written titles, tags, caveats, `our_use` notes, claim links, or review prose.

The model produced fifteen overlapping clusters and judged a compact ontology ambiguous. Several existing claim boundaries reappeared cleanly or partially; other clusters cut across them, and one coherent area around critical thinking, trust, and metacognition did not map neatly to a single canonical claim.

That clustering is not a periodic table of AI work. It came from one model examining a mixed corpus that included both workplace evidence and methodological infrastructure. Its value was narrower: the evidence did not collapse back into one obvious little staircase, and the run gave us no warrant to canonize another compact replacement.

That was enough for the decision we actually needed to make.

---

## The failed diagram was still useful

The original framework was not wasted work.

It gave the project something concrete enough to challenge. It generated hypotheses and boundaries. Because the categories were explicit, we could see where they stopped fitting instead of quietly rewriting our worldview and pretending nothing had changed.

The old framework remains in the repository for that reason. It documents the project's intellectual history and the fact that the current conclusions were not obvious from the start. It is a process record, not empirical evidence for the substantive claims in this report.

It also records a human problem that matters in AI-assisted work: the model is not the only participant with an incentive to preserve a good story. I liked the five verbs. They made the project easier to explain. Every new result therefore arrived with a tempting secondary question: can this still fit what I already built?

Sometimes the useful answer is no.

---

## What survived

The report still needs structure, but editorial structure and empirical ontology are different things.

For exposition, several recurring questions now organize the material: how work is configured between humans and AI, what information/state conditions the work, what a check can actually establish, and whether the outcome being measured is the one the decision really depends on.

Those are current, non-exhaustive organizing questions. They are not presented as universal stages, a mandatory sequence, or the final taxonomy of human-AI work.

That distinction only needs to be made once.

The five-verb framework did useful work. Then it failed the test we built for it, and we kept the failure instead of quietly repainting the diagram.
