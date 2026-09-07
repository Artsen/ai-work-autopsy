# 7. What survived the autopsy

The original framework died. The practical questions did not.

Across the reviewed corpus and this project's own failures, four questions kept earning their place:

- what arrangement is doing the work;
- what information and state are controlling it;
- what a check can actually establish;
- what outcome the deployment really improved.

I use those as a **provisional field guide**. They are not stages and they are not a complete map of AI-assisted work. They are the questions that repeatedly changed decisions in this project.

There is one question cutting across all four:

> **What would make us change the local decision?**

Revision is how changed state, failed checks, outcome evidence, or process cost gets to matter instead of becoming another note nobody acts on.

## The field guide

### 1. What arrangement are we actually testing?

Who drafts, decides, approves, routes, or handles uncertain cases? What does each actor see? What plausible alternative are we comparing against?

`Human + AI` is rarely precise enough.

### 2. What state is actually controlling the work?

Which source, requirement, or decision is current? What is historical? What happens when two pieces of state conflict? Can an important result be traced to the material that influenced it?

The machinery should match the problem. A spreadsheet may be enough. A codebase may already have version control. Some research workflows need source versions and claim provenance.

The goal is not to imitate this repository. The goal is to know what state is in charge.

### 3. What does each check establish?

Start with the failure. Malformed output may need a parser. Known code behavior may need a test. A research claim may need source comparison. An architectural assumption may need judgment.

A check earns its place by observing a property you care about.

### 4. What outcome are we calling success?

Name the population, intervention, comparator, outcome, level, and horizon closely enough that somebody else can tell what the result applies to.

If goals conflict, say which one governs the decision. Faster output and durable learning can point in different directions. So can individual quality and collective diversity. `Productivity` will not settle that argument for you.

### 5. What would make us change the decision?

A local choice should have some idea of what counts against it. Maybe review time eats the drafting gain. Maybe unsupported claims escape too often. Maybe a simpler configuration performs just as well. Maybe a local speed improvement disappears at the team level.

A decision that cannot lose is not a hypothesis. It is a preference with paperwork.

## One worked example

Suppose the workflow is:

> Give an AI a folder of approved sources, ask it to draft a research summary, then have a human approve it.

That sounds specific until you ask the five questions.

**Arrangement:** the AI synthesizes and the human approves. An alternative might have the AI extract source-bound evidence first and leave synthesis to the human.

**State:** which source versions are current, and what tells the workflow when one has been superseded?

**Verification:** human approval is a role, not an oracle. Citation existence may be checked automatically; factual support may require source comparison; ambiguous synthesis may still need judgment.

**Outcome:** if the goal is faster summaries, measure turnaround time. If the goal is fewer unsupported claims, measure that separately. If analyst learning matters, assisted speed will not answer it.

**Revision:** change the arrangement if review time erases the savings, unsupported-claim escapes become unacceptable, or a simpler process performs just as well.

Nothing there requires our exact research machinery. It requires the hidden assumptions to become visible enough to test.

## Use as much process as the problem earns

This project repeatedly created work for itself, which makes it a useful warning against maximal process.

For disposable brainstorming, ordinary judgment may be enough. For a medium-stakes summary, source links plus a focused factual check may be sufficient. For a high-consequence decision that must survive handoffs and later revision, stronger provenance and targeted review can earn their cost.

The standard is proportionality: **does the extra process buy enough error control, inspectability, or revisability to justify what it costs?**

If a cheap valid check settles the property, use the cheap check.

What survived the autopsy was not another grand theory. It was a compact set of questions that make serious AI-assisted work easier to inspect and easier to change when reality disagrees with the plan.
