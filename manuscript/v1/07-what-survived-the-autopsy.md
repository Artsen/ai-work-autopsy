# 7. What survived the autopsy

The reviewed corpus and this project's failures kept returning to four distinctions:

- what arrangement is doing the work;
- what information and state are controlling it;
- what a check can actually establish;
- what outcome the deployment really improved.

For practice, I use those as a **provisional, non-exhaustive checklist**. They are the recurring distinctions that proved most useful in this reviewed corpus, not a complete map of AI-assisted work.

There is one cross-cutting question: **what would make us change the local decision?** Revision is not another stage. It is the decision policy that consumes changed state, verification findings, outcome evidence, and process cost.

## A compact field guide

### What arrangement are we actually testing?

Who drafts, decides, approves, routes, or handles uncertain cases? What does each actor see? What plausible alternative are we comparing against?

`Human + AI` is rarely precise enough to answer those questions.

### What state is actually controlling the work?

Which source, requirement, or decision is current? What is historical? What happens when two pieces of state conflict? Can an important result be traced to the material that influenced it?

The machinery should match the problem. A spreadsheet may be enough. A codebase may already have version control. Some research workflows need source versions and claim provenance. The goal is legible control state, not imitation of this repository.

### What does each check establish?

Start with the failure. Malformed output may need a parser. Known code behavior may need a test. A research claim may need source comparison. An architectural assumption may need judgment.

The check earns its place by observing a property you care about.

### What outcome are we calling success?

Name the population, intervention, comparator, outcome, level, and horizon closely enough that somebody else can tell what the result applies to.

If goals conflict, say which one governs the decision. Faster output and durable learning can point in different directions. So can individual quality and collective diversity. `Productivity` will not settle that argument for you.

### What would make us change the decision?

A local choice should have some idea of what counts against it. Maybe review time eats the drafting gain. Maybe unsupported claims escape too often. Maybe a simpler configuration performs just as well. Maybe a local speed improvement disappears at the team level.

No universal cutoff falls out of the current evidence. The useful part is keeping the local choice revisable.

## One worked example

Suppose the workflow is:

> Give an AI a folder of approved sources, ask it to draft a research summary, then have a human approve it.

The checklist exposes several hidden choices.

**Arrangement:** the AI synthesizes and the human approves. An alternative might have the AI extract source-bound evidence first and leave synthesis to the human.

**State:** which source versions are current, and what tells the workflow when one has been superseded?

**Verification:** human approval is a role, not an oracle. Citation existence may be checked automatically; factual support may require source comparison; ambiguous synthesis may still need judgment.

**Outcome:** if the goal is faster summaries, measure turnaround time. If the goal is fewer unsupported claims, measure that separately. If analyst learning matters, assisted speed will not answer it.

**Revision:** change the arrangement if review time erases the savings, unsupported-claim escapes become unacceptable, or a simpler process performs just as well.

Nothing there requires our exact research machinery. It requires the assumptions to be visible enough to test.

## Use as much process as the problem earns

This project repeatedly created work for itself, which makes it a useful warning against maximal process.

For disposable brainstorming, ordinary judgment may be enough. For a medium-stakes summary, source links plus a focused factual check may be sufficient. For a high-consequence decision that must survive handoffs and later revision, stronger provenance and targeted review can earn their cost.

Those are examples, not maturity levels.

The standard is proportionality: does the extra process buy error control, inspectability, or revisability against a failure expensive enough to care about?

If a cheap valid check settles the property, use the cheap check.

That is what survived the autopsy: a set of useful questions, plus permission to use fewer of them when the work does not justify the overhead.