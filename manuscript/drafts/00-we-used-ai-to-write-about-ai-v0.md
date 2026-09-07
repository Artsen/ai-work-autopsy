# 0. We used AI to write a report about using AI

Status: **prose pilot V0 — reader-facing draft, not final manuscript**

We used AI to research, critique, structure, test, and help write a report about competent AI-assisted work.

This is, on its face, a credibility problem.

If the report concludes that AI is useful, maybe the AI talked us into it. If the report concludes that AI is dangerous, maybe we spent months building an elaborate machine for confirming our own anxiety. If the prose sounds suspiciously clean, maybe the model wrote the argument we wanted and I became the carbon-based approval button.

There is no clever sentence that makes that circularity disappear.

So we did something less elegant.

We kept the receipts.

---

## The finished argument is not enough

Most reports show you the cleaned-up version.

The dead ends are gone. Weak sources disappear. The first framework gets renamed or quietly replaced. The reviewer comment that forced a major rewrite becomes a smooth paragraph with no scar tissue. The final claim looks as though it emerged naturally from the literature because nobody can see the three stronger versions that failed review.

That makes the report easier to read.

It also removes the part of the process I most wanted to inspect.

AI made this worse in an interesting way. Models can generate plausible synthesis very quickly. They can also generate plausible justification for a synthesis you already like. A human can feed the model a bad premise, three examples that support it, and a twelve-paragraph explanation of why it is obviously correct, then act surprised when the model produces an elegant argument in the same direction.

I have done versions of this.

The model is not the only hallucination source in the room.

If the project was going to make claims about verification, context, review, evidence, and human judgment, the process that produced those claims needed to remain attackable.

---

## The repository became the lab notebook

The repository behind this report keeps more than drafts.

It contains source records, atomic evidence extractions, claims, review receipts, decision records, experiments, failed experiments, research gaps, integrity checks, method-cost notes, and the original framework after we stopped believing it should organize the report.

The basic chain is simple:

```text
source -> evidence -> claim -> manuscript
```

The surrounding machinery is there because each arrow can fail.

A source can be misread.

An evidence record can overstate what the source measured.

Several evidence records can come from one paper and look more independent than they are.

A claim can quietly become broader than its support.

A reviewer can sound persuasive and still be wrong.

A later paper can change the synthesis without invalidating the historical record of how we got there.

And, occasionally, the project can build so much methodology that the methodology becomes its own bug farm.

We preserved that too.

---

## AI did a lot of the work

There is no useful version of this story where I pretend the model was a fancy spellchecker.

AI helped search and organize research. It extracted evidence. It proposed claims. It attacked those claims. It wrote code for experiments and integrity tooling. It drafted prose. It reviewed prose. It suggested frameworks, then helped explain why those frameworks should die.

Sometimes the same model family appeared on both sides of an argument.

That is not independent confirmation. It is one of the things the repository records explicitly.

The human role is not cleaner.

I chose questions, supplied context, accepted and rejected model suggestions, changed priorities, decided what counted as a serious objection, and repeatedly influenced the model before later asking another model to critique the result. I also liked some ideas more than others and therefore had incentives to preserve them.

The work is mixed enough that `AI wrote this` and `a human wrote this` are both bad descriptions.

The interesting object is the process that produced the artifact.

---

## We killed the framework instead of fixing the story

The project originally had a neat five-part framework:

> Choose -> Ground -> Collaborate -> Verify -> Compound

It was useful, memorable, and increasingly wrong as an organizing model.

We had written kill criteria in advance. When the evidence and later stress tests triggered them, we retired the framework rather than stretching the definitions until the diagram survived.

It is still in the repository.

Not because failed ideas deserve ceremonial respect. Because deleting it would make the final argument look more inevitable than it was.

The same principle applies throughout the project. Rejected claims, invalid experiments, model outputs that exhausted their token budget, awkward source-state designs, and review objections remain visible when they help explain what changed.

A polished narrative can still emerge later.

It just should not be allowed to rewrite its own history.

---

## The receipts do not prove the report is right

This distinction matters enough to put near the front.

A large repository can be an elaborate monument to being wrong.

Version control proves that bytes changed. A provenance record tells you where an assertion came from. A deterministic validator can tell you whether a reference exists or a schema matches. A blind reviewer can expose a problem the producer missed.

None of those facts makes the substantive conclusion true by itself.

Inspectability is a property of the process, not a certificate of correctness.

The wager is smaller:

> If the report is wrong, preserving the process should make more kinds of wrongness visible and easier to locate.

Maybe the source does not support the evidence record. Maybe several reviewers shared the same blind spot. Maybe the supposedly independent evidence came from one study. Maybe the framework shaped the search before the blind test ever happened. Maybe a recommendation is project engineering policy dressed up as empirical law.

The repository gives a skeptical reader somewhere to look.

That is all it can honestly promise.

---

## This is not a prompt guide

You will not find a magic incantation in the next chapter.

Prompt quality matters, but this project stopped treating the prompt as the main unit of competence once the work became larger than one exchange.

The questions that survived were messier.

Who should do which part of the work?

What information is actually controlling the decision?

What check can observe the failure we care about?

What outcome are we calling success?

What changed, and can we tell why?

Those questions led to a five-part framework, then killed it, then survived the funeral in different forms.

The rest of this report is the autopsy.

Some of the body is AI.

Some of it is human.

Most of the interesting damage happened in the interaction between the two.
