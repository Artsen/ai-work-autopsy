# 7. What survived the autopsy

Status: **prose pilot V1 — reader-facing synthesis, not final manuscript**

By this point the report has pulled apart four different questions that often get compressed into `use AI well`:

- what arrangement is doing the work;
- what information and state are controlling it;
- what a check can actually establish;
- what outcome the deployment really improved.

For practice, I use those as a **provisional, non-exhaustive checklist**. They are not ordered, and a small disposable task may need almost none of this beyond ordinary judgment. The checklist becomes more useful as work persists, accumulates state, carries more downstream consequence, or becomes too large to inspect casually.

There is also one question that cuts across all four: **what would make us change the local decision?**

That matters because `it depends` is useful only when the dependency can eventually affect what you do.

## Four questions worth making explicit

### What arrangement are we actually testing?

`Human + AI` hides a lot of system design.

Who drafts? Who decides? What gets automated or routed? What information does the human see? What does the model see? Does a person approve output, critique it, supply private context, or only handle uncertain cases?

Different arrangements can produce different outcomes even when the underlying model is the same. So describe the intervention at the level that could plausibly change the result, and name an alternative when comparison is worth the cost.

### What information is actually controlling the work?

A system can contain the right fact and still act on the wrong state.

For persistent work, the useful questions are practical: which source or decision is current, which one is historical, what happens when two pieces of state conflict, and whether an important result can be traced back to the material that influenced it.

The machinery can be humble. A spreadsheet with a current-version column may be enough. A codebase may already have version control. A research workflow may need source versions and claim provenance. The goal is not to reproduce this repository; it is to know whether state is merely present or actually in control.

### What does each check really establish?

A second model, a unit test, and a human reviewer are not interchangeable, and none is authoritative by category alone.

Start with the failure. Malformed output may need a parser. A known code behavior may need a test. A research claim may need source comparison. An architectural assumption may need targeted judgment.

The check earns its place by observing a property you care about, not by making the workflow look thoroughly reviewed.

### What outcome are we calling success?

A worker becoming faster, a student performing better while assisted, a writer producing a higher-rated draft, and an organization improving are different outcomes.

Name the population, intervention, comparator, outcome, level, and time horizon closely enough that somebody else can tell what the result applies to. Do the same for negative results. A local harm metric does not automatically become a theory of AI harm any more than a local gain becomes organizational transformation.

When goals conflict, there is no generic tie-breaker hiding in the evidence. If the fastest configuration weakens later learning, or stronger review erases the time savings, the workflow has to say which outcome governs the decision and which outcomes are constraints. That is a management judgment, not something the word `productivity` can settle for you.

## Across all four: what would make us change the decision?

Conditional evidence becomes useless if every result can be defended forever with `well, context matters`.

A deployment decision should have some idea of what would count against it. Maybe review time eats the drafting gain. Maybe unsupported claims escape too often. Maybe a simpler configuration performs just as well. Maybe the local speed improvement disappears when measured at the team level.

The threshold will depend on the task and stakes; the current evidence does not supply one universal cutoff. The discipline is simply to keep the local result revisable.

## A small worked example

Take a hypothetical research-summary workflow:

> Give an AI a folder of approved sources, ask it to draft a summary, then have a human approve the result.

That sounds reasonable. The checklist makes the hidden choices visible.

**Arrangement.** The AI synthesizes; the human approves. An alternative might have the AI extract source-bound evidence first and leave synthesis to the human, or route only disputed sections to a reviewer.

**State.** Which source versions are current? If a paper or requirement changed, what tells the workflow which version should control the answer? Can the final paragraph be traced to the material it used?

**Verification.** Human approval is a role, not an oracle. Citation existence may be checked automatically. Factual support may require source comparison. Ambiguous synthesis may still need judgment. Another model is useful only if the added coverage is worth its cost.

**Outcome.** If the goal is faster summaries, measure turnaround time. If the goal is fewer unsupported claims, measure that separately. If analyst learning matters, a speed metric while AI is present will not answer the question.

**Revision condition.** Decide what would make the arrangement change. Perhaps unsupported-claim escapes exceed an acceptable local rate. Perhaps review time erases the savings. Perhaps a simpler process performs just as well.

Nothing in that example requires our repository's exact machinery. The useful move is making the assumptions testable.

## Use as much process as the problem earns

This project is an unusually good warning against maximal process because we repeatedly created work for ourselves.

Provenance helped. Atomic evidence helped. Blind reviews helped. Deterministic integrity checks helped. We also built source-state machinery that became overcomplicated and wrote tests that confused frozen historical audits with live corpus state.

The lesson I take from that history is proportionality.

For a disposable brainstorming task, the correct amount of process may be almost none. For a medium-stakes summary that will be circulated internally, source links plus a focused factual check may be enough. For a high-consequence decision whose assumptions must survive handoffs and later revision, stronger provenance and targeted review can earn their cost.

Those are examples, not maturity levels. The useful criterion is whether the process buys error control, inspectability, or revisability against a failure expensive enough to care about.

If a cheap valid check settles the property, use the cheap check.

## What survived

The five-verb framework promised a memorable sequence. The evidence did not preserve that sequence.

What I kept is less tidy and more useful to me in practice: make the arrangement explicit, know what state is controlling the work, match checks to observable failures, define the outcome closely enough to measure it, and keep local decisions open to revision.

Call that a checklist, a set of planning prompts, or just decent engineering hygiene. The label is not the important part. Its current status is provisional and non-exhaustive.

The important part is that serious AI-assisted work becomes easier to inspect when its hidden assumptions stop hiding.