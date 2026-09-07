# 7. What survived the autopsy

Status: **prose pilot V0 — reader-facing synthesis, not final manuscript**

By this point the report has killed a framework, complicated the phrase `human + AI`, made context windows less comforting, demoted the second opinion from magic, and spent an entire chapter asking what the word `success` is hiding.

A practitioner is allowed to want something useful at the end of that.

The uncomfortable part is that the evidence did not hand us a clean replacement diagram.

What survived is closer to a set of questions I now ask when AI-assisted work gets complicated enough that a good prompt is no longer the main reliability mechanism.

They are not exhaustive. They do not have a required order. A two-minute chatbot task may need none of them beyond ordinary judgment. A long-running research, coding, analysis, or decision workflow may need all of them in different forms.

The point is to make important assumptions visible before they quietly turn into the result.

---

## What arrangement are we actually testing?

Start by describing what `human + AI` means in the workflow in front of you.

Who drafts? Who decides? What gets automated? What gets routed? What information does the human see? What does the model see? Does the human approve AI output, critique it, supply private information, or only handle uncertain cases?

This sounds like implementation detail until two configurations with the same model produce different outcomes.

The evidence gives us several versions of that problem. Direct assistance worked very well in some bounded professional tasks. In other settings, selective automation or conditional routing matched or beat more interactive arrangements. Across the Vaccaro meta-analysis, human+AI combinations improved humans on average without reliably outperforming the stronger standalone actor.

So do not compare `AI` with `no AI` if the real intervention is more specific.

Write down the arrangement.

Then name at least one plausible alternative when the stakes justify comparison.

The practical value is not that every project must run an allocation experiment. It is that a result from one arrangement should remain a result about that arrangement until you have evidence for something broader.

---

## What information is actually controlling the work?

A system can have the right information and still use the wrong state.

Section 4 showed several ways this happens: relevant information can be used unevenly inside long context, plausible distractors can degrade reasoning, agentic workflows can struggle under noisy conditions, and memory systems can retrieve newer evidence while still accepting stale premises.

The repository produced its own stupidly perfect example when EXP-0009 surfaced a paper that was already in the source ledger but had never progressed into reviewed evidence.

So `the model had access to it` is a weak debugging statement.

For persistent work, ask what should be current and what should be historical. If two sources or decisions conflict, can the workflow tell which one has authority for the present task? If a conclusion changes, can you trace what changed underneath it?

You do not need our exact source ledger to care about those questions.

A spreadsheet with a current-version column may be enough. A codebase may already have version control and tests. A research workflow may need explicit source versions and claim provenance. The machinery should fit the failure surface.

The important thing is knowing whether state is merely present or actually in control.

---

## What does each check really establish?

Adding checks feels like safety because it creates visible activity.

A second model reviews the draft. Tests go green. A human signs off. The workflow now has three layers of reassurance.

That description says almost nothing about failure coverage.

A useful check needs an observable target.

If the risk is malformed output, use a parser or schema.

If the risk is a broken behavior with a known oracle, use an executable test.

If the risk is a research claim drifting away from its source, compare the claim with the source.

If the risk is an architectural assumption nobody encoded in a test, use judgment capable of inspecting that assumption.

AI reviewers are useful here as cheap detectors, especially when they bring different evidence, framing, or failure sensitivity. They are still detectors. Reviewer count and model count do not tell you how much new coverage you gained.

This is why the question is about what the check establishes rather than which verifier category sounds most authoritative.

---

## What outcome are we calling success?

The easiest AI win to oversell is a real one.

A worker becomes faster. A student performs better while assisted. A writer produces higher-rated output. An employee spends less time in email.

Those results can matter a great deal.

They also have boundaries.

If you care about later unaided capability, measure later unaided capability.

If you care about organization-level change, measure something at the organization level rather than promoting a local time saving into transformation by grammar.

If you care about the best-performing system, compare against plausible alternative configurations rather than only against the unaided human.

And if you say `productivity`, specify the outcome hiding inside the word.

A useful success statement usually makes the population, intervention, comparator, outcome, level, and time horizon visible enough that someone else can tell what the result applies to.

That discipline works in both directions. Negative AI results need the same boundaries. A bad metric does not become a theory of harm any more easily than a good metric becomes a theory of transformation.

---

## What would make us change the local result?

This may be the most important question because it keeps `it depends` from becoming an excuse.

The evidence in this report is full of conditionality. Task matters. Population matters. Assistance design matters. Outcome matters. Time horizon matters.

A lazy version of that conclusion is:

> everything depends on context, therefore nobody can say anything.

That is useless.

A better use of conditionality is to make the local claim falsifiable.

If you deploy one configuration because it is faster, what result would make you switch?

If a model reviewer is supposed to catch unsupported claims, how many useful catches does it add, and how much adjudication noise does it create?

If a memory system is supposed to preserve current state, what kind of stale-state failure tells you the process needs revision?

If the workflow saves time but produces more defects later, which outcome wins?

A local result becomes more useful when it carries its own revision conditions.

---

## A small worked example

Take a hypothetical research-summary workflow. This is an illustration, not evidence that the workflow below is best.

Suppose the initial plan is:

> Give an AI a folder of approved sources, ask it to write a summary, then have a human approve the final draft.

That is already more specific than `use AI for research`, but the surviving questions expose several hidden choices.

**Arrangement.** The AI is doing synthesis and the human is doing final approval. An alternative might have the AI extract source-bound evidence first and leave synthesis to the human, or route only disputed sections to a reviewer.

**State.** Which source versions are current? If a paper was replaced or a requirement changed, does the workflow know which version should control the answer? Can the final paragraph be traced to the material it used?

**Verification.** Human approval is a role, not an oracle. Maybe citation existence can be checked automatically, factual support requires source comparison, and ambiguous synthesis still needs human judgment. Another model review is useful only if it adds coverage worth its cost.

**Outcome.** If the goal is faster summaries, measure turnaround time. If the goal is fewer unsupported claims, measure that separately. If the organization cares about whether analysts retain domain understanding, a speed metric while AI is present will not answer the question.

**Revision.** Decide in advance what would make the workflow change. Perhaps unsupported-claim escapes exceed an acceptable rate. Perhaps review time erases the drafting savings. Perhaps a simpler configuration performs just as well.

Nothing in that example requires our repository's exact machinery.

The value comes from making the hidden assumptions testable.

---

## Use as much machinery as the problem earns

This project is an unusually bad advertisement for maximal process because we kept discovering new ways to create work for ourselves.

Provenance helped. Atomic evidence helped. Blind reviews helped. Deterministic integrity checks helped.

We also built source-state machinery that became overcomplicated, created historical-audit bugs because our own tests confused frozen and live state, and spent time validating controls that would be ridiculous for a disposable task.

That history matters because the practitioner advice can otherwise slide toward `serious AI work requires an elaborate research operating system`.

It does not.

The machinery earns its keep when it resolves a failure expensive enough to care about.

If a valid cheap check settles the property, use the cheap check.

If the task is low-stakes and disposable, let it be disposable.

If direct assistance works well and the relevant outcome is clear, you do not need to route around it just to demonstrate methodological sophistication.

Process should buy error control, inspectability, or revisability. Otherwise it is paperwork with excellent branding.

---

## What survived is a discipline of explicitness

The original framework promised a memorable sequence.

The surviving material offers something less tidy: make the arrangement explicit, make relevant state inspectable, make checks accountable to the failures they can observe, make success claims bounded, and make local conclusions revisable.

That sentence is practitioner synthesis built from the seven supported claims. It is not a new empirical claim that these concerns are exhaustive or sufficient.

I am comfortable leaving it there for now.

The project became more useful when it stopped trying to make the evidence fit a diagram.

The practical replacement for the diagram is not another diagram.

It is knowing what you need to make explicit before the work becomes too complicated to remember why you trusted it in the first place.
