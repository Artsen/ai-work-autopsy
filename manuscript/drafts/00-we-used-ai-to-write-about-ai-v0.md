# 0. We used AI to write a report about using AI

Status: **prose pilot V1 — reader-facing draft, not final manuscript**

We used AI to research, critique, structure, test, and help write a report about competent AI-assisted work.

That is an obvious credibility problem.

If the report concludes that AI is useful, maybe the models talked us into it. If it concludes that AI is dangerous, maybe I spent months building an elaborate machine for confirming my own anxiety. If the prose sounds suspiciously clean, maybe a model wrote the argument I wanted and I became the carbon-based approval button.

There is no clever sentence that makes the circularity disappear. So the project kept enough of its working history to let a skeptical reader inspect how the conclusions changed.

A quick pronoun note before this gets confusing: **I** means the human author. **We** means the mixed project process when my decisions and model work are too entangled for either `the human did it` or `the AI did it` to be an accurate description.

## The finished argument is not enough

Most reports show the cleaned-up version. Dead ends vanish. Weak sources disappear. A framework gets renamed or quietly replaced. A reviewer comment that forced a major rewrite becomes a smooth paragraph with no scar tissue.

AI makes that cleanup unusually easy. A model can generate plausible synthesis quickly, including plausible justification for a synthesis I already like. Feed it a bad premise, three supportive examples, and enough confident context, and it may return a very elegant version of the mistake.

I have done versions of this. The model is not the only hallucination source in the room.

So the repository behind this report keeps a simple evidence chain visible:

```text
source -> evidence -> claim -> manuscript
```

It also keeps enough decisions, reviews, experiments, corrections, and failed ideas to explain why those links changed. The original five-part framework is still there even though the report no longer uses it as the organizing model. Later sections explain why it died; the important point here is that we did not delete the body after the autopsy.

## AI did real work here

There is no useful version of this story where I pretend the model was a fancy spellchecker.

AI helped search and organize research, extract evidence, propose and attack claims, write experiment and integrity tooling, draft prose, and review prose. Sometimes the same model family appeared on both sides of an argument. Those are separate observations, not magically independent confirmation.

My role was just as capable of contaminating the result. I chose the questions, supplied context, accepted and rejected suggestions, changed priorities, decided which objections mattered, and had preferences about which ideas I wanted to survive.

That mixed authorship is part of the reason the process matters. The interesting failure is often not `the model was wrong` or `the human was wrong`. It is that a human premise, model capability, accumulated state, and review process combined into something persuasive enough to keep moving.

## Receipts are not proof

A large repository can be an elaborate monument to being wrong.

Version control proves that bytes changed. Provenance tells you where an assertion came from. A validator can tell you whether a reference exists or a schema matches. A reviewer can expose a problem the producer missed. None of those facts makes the substantive conclusion true by itself.

Inspectability is a property of the process, not a certificate of correctness.

The wager is smaller: if the report is wrong, preserving the process should make more kinds of wrongness easier to locate. A reader can ask whether a source supports an evidence record, whether several apparently separate findings came from one study, whether a model review added genuinely different scrutiny, whether a recommendation is project policy dressed up as empirical law, or whether an appealing framework shaped what we searched for in the first place.

The repository gives those questions somewhere to land.

## Who this report is for

The main object here is **persistent or consequential AI-assisted knowledge work**: research, analysis, coding, writing, decision support, and other work that survives across sessions, accumulates state, feeds downstream decisions, or produces enough output that one person can no longer casually hold and inspect the whole thing.

A two-minute chatbot task usually does not need a provenance ledger, a blind review harness, or an epistemology seminar. Sometimes a decent prompt and ordinary judgment are enough.

The interesting problems begin when the work outlives the interaction that produced it.

That is why the next section moves outward from prompt craft toward the system around the prompt: what is doing the work, what information is controlling it, what can actually check it, and what outcome counts as success.

This is not a prompt guide. It is a report about what starts to matter after the prompt stops being a complete description of the work.