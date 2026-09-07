# 2. The framework we wanted to be true

Status: **prose pilot V3 — reader-facing draft, not final manuscript**

At one point, this project had a very nice framework:

> **Choose -> Ground -> Collaborate -> Verify -> Compound**

It was memorable, easy to diagram, and built from concerns that still matter.

`Choose` asked whether AI should do the task at all. `Ground` covered context and evidence. `Collaborate` captured iterative human-AI work. `Verify` made checking explicit. `Compound` tried to preserve useful state, decisions, and lessons across time.

The problem was not that those topics became irrelevant. The problem was that the evidence stopped behaving as though they were five peer stages in one sequence.

Fortunately, we had written rules for killing the framework before we became too attached to it.

## The kill criteria mattered more than the diagram

Frameworks are very easy to save after the fact. A counterexample appears, a definition gets broader, and suddenly the model explains everything again because its categories no longer have sharp jobs.

We tried to block that escape route in advance. The five-verb model was supposed to lose if a simpler representation explained the evidence just as well, if the evidence clustered around different boundaries, if the boxes stopped producing distinct operational decisions, or if the sequence repeatedly contradicted the work we were observing.

That rule eventually forced a decision we probably would have avoided if the framework had remained a branding exercise.

## Collaboration stopped behaving like a stage

The allocation evidence was the first major problem.

Sustained human-AI interaction worked very well in some settings. In others, selective automation or routing was competitive with routine direct assistance. Later meta-analytic evidence also showed that human+AI combinations could improve on humans alone without reliably beating whichever standalone actor was already stronger.

Once competent configurations can legitimately be human-only, AI-only, routed, selectively automated, or deeply interactive depending on the task, `Collaborate` no longer looks like a universal stage.

The more useful question became: who or what should do this part of the work, under what arrangement, and what result would make us change it?

Collaboration remained important. It stopped deserving a mandatory box.

## Ground and Compound leaked into each other

The next problem was state.

`Ground` was supposed to give the model the right information. `Compound` was supposed to preserve useful information and lessons across time. In a persistent project, those concerns overlap constantly.

A decision from three weeks ago can be both durable memory and current task context. A source can be correctly retained and still be stale. Relevant evidence can exist in the repository while the current workflow fails to use it. Prompt context, retrieved evidence, durable memory, source provenance, freshness, supersession, and intermediate artifacts are related without being one measured thing.

The old split was making that mess look cleaner than it was.

`Compound` also carried a second job: changing the workflow based on later outcomes. That is feedback and adaptation, not merely memory. One convenient box had accumulated two different ideas.

## Verification refused to stay at the end

The arrow created another problem.

Putting `Verify` late in a sequence implies something like: do the work, then check it.

Actual verification appeared throughout the process. A source may need checking before it enters context. A failed check may change allocation. A deterministic test may settle one property before a model is involved. A reviewer can surface a useful objection without establishing that the objection is correct.

The evidence also forced a separate distinction: **having a verifier is not the same as having a valid check for the property that matters**. A second model can share the first model's failure. A human can inspect the wrong thing. A deterministic test can execute perfectly while specifying too little.

Verification survived the autopsy. Its position at the end of a five-step arrow did not.

## The sequence stopped describing the work

By then, allocation could change after measurement, information and state mattered throughout the process, verification could happen almost anywhere, and deployment outcomes could change future configuration.

The work looked increasingly like feedback, changing state, checks, and revision rather than a clean march from left to right.

A sequential diagram can survive almost anything if the arrows are declared `conceptual`. At some point that defense becomes a warning: if the categories overlap and the order is not really an order, the diagram may still be memorable while explaining less.

Our framework reached that point.

## We retired it, then resisted the urge to replace it immediately

After the first supported claims were synthesized, we compared the five-part model with what those claims were actually saying. A separate blind critique saw the same frozen problem without the producer's proposed replacement. Both analyses found the same broad pressures: collaboration no longer deserved peer-stage status, `Compound` mixed state with feedback, verification was cross-cutting, and the sequence no longer matched the work.

Those were model-mediated analyses inside one project, so separate runs meant separate receipts rather than independent empirical confirmation. Their main value was procedural: the old framework had triggered the kill criteria we had already written.

So we retired it.

That created an immediate temptation to invent something cleaner. Allocate / State / Evaluate / Adapt sounded plausible. Allocate / Condition / Evaluate sounded plausible too. Choosing between them at that point would mostly have been framework design by aesthetic vote.

We left the replacement unsettled and later ran a framework-blind clustering test over a scrubbed version of the reviewed corpus. The technical mechanics belong in the methodology chapter. For the argument here, the important result is simple: the evidence did **not** regenerate the old five-verb chain or reveal one uniquely obvious compact replacement. It produced overlapping clusters, and the model judged a compact ontology ambiguous.

That did not prove that no useful framework can exist. It gave us no reason to canonize a new one yet.

## The failed diagram was still useful

The original framework was not wasted work.

It made our assumptions explicit enough to challenge. It generated hypotheses. It gave us something concrete to compare against new evidence. Because the categories were visible, we could tell when they stopped fitting instead of quietly rewriting them until they survived.

It also exposed a very human failure mode. I liked the five verbs. They made the project easier to explain. Every new result therefore arrived with a tempting secondary question: can I still fit this into what I already built?

The framework remains in the repository because that preference is part of the project's history. The current manuscript does not need the old diagram to have been foolish. It only needs to be honest about the point where the diagram stopped earning its authority.

The report still has editorial structure. That is unavoidable. What we stopped claiming is that the structure of the book is the natural ontology of AI-assisted work.

For now, that is enough.