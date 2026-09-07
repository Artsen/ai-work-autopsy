# What I would actually do next time

*V3 chapter sketch v0 — not canonical manuscript text*

After all of that, here is the deeply inconvenient conclusion:

You probably do **not** need a claim ledger, frozen adversarial packets, source-state assertions, a semantic dependency graph, a controlled API reviewer harness, three layers of provenance, and a repository that can explain why a sentence changed on Saturday at 4:12 p.m.

I needed some of that because the project itself became the specimen.

You need enough structure to stop the failure you actually care about.

That can be much smaller.

The most useful part of the old manuscript was a handful of questions. I am keeping them because, unlike the five-stage framework, they survived contact with both the evidence and the project.

They are not stages.

They are not complete.

They are the things I would ask before trusting a consequential AI-assisted workflow.

## 1. What arrangement are we actually testing?

Do not tell me `human + AI`.

Tell me what happens.

Who starts the task?

Who generates the first substantive output?

Who has authority to accept it?

Who sees the source material?

Who handles uncertainty?

Does the AI advise, draft, route, automate, critique, summarize, search, or decide?

What does the human actually do besides technically remaining `in the loop`?

And what is the plausible alternative?

If you cannot describe the arrangement, you cannot tell whether a result transfers when the arrangement changes.

### Red flags

- `human in the loop` is the entire design description;
- the AI and human roles change mid-project but the result is treated as one intervention;
- nobody can say what the comparator is;
- the most expensive or capable model is used for every step because it is the most expensive or capable model;
- review work quietly consumes the speed gain from generation.

### The cheap version

Write one paragraph that says:

> Human does X. AI does Y. Uncertain cases go to Z. The alternative we are comparing against is Q.

That may be enough.

## 2. What information is actually controlling this run?

Do not ask only whether the model **has access** to the information.

Ask what is active, current, and allowed to win.

Which requirement is authoritative?

Which source version is current?

What is merely old history?

What happens when two sources disagree?

If a previous decision was superseded, can the old one still leak into the next run?

If you resume in a new chat tomorrow, what state survives outside the conversation?

### Red flags

- `it's somewhere in the chat`;
- a new document is uploaded but an old summary still controls the prompt;
- the same fact exists in several versions with no current one marked;
- retrieval returns the update but the answer still assumes the stale premise;
- a handoff is treated as more authoritative than the state it summarizes;
- important sources exist in storage but never enter the decision path.

### The cheap version

Keep the current requirements, sources, and important decisions in one durable place.

If something is replaced, mark the old thing replaced.

For many projects, that is a normal document folder plus Git or another versioned work surface. It does not need our research ontology.

## 3. What does each check actually establish?

Start with the failure, not the prestige of the checker.

What are you worried will be wrong?

Can a deterministic check see it?

Does it require comparing the output with a source?

Does it require domain judgment?

Would another model plausibly see something the first one missed, or are you just buying a second paragraph of confidence?

What happens when the checker is uncertain?

### Red flags

- `a human reviewed it` is treated as proof;
- `another AI checked it` is treated as independence;
- a test passes but nobody can explain what behavior it covers;
- citation existence is confused with citation support;
- agreement among reviewers is confused with correctness;
- a reviewer identifies a problem, an edit occurs, and nobody checks whether the resulting artifact is actually better.

### The cheap version

Use the cheapest valid check for the property.

Parse syntax with a parser.

Test deterministic behavior with tests.

Check source claims against the source.

Use human/model judgment where the property genuinely requires judgment.

Do not convene a constitutional court to validate JSON.

## 4. What outcome are we calling success?

`Productivity` is not an answer.

Faster at what?

Better for whom?

While the AI is present or after it is gone?

Individual output or team result?

Immediate quality or long-term maintenance?

More content or fewer important errors?

If two goals conflict, which one wins?

### Red flags

- `time saved` becomes `organizational productivity`;
- assisted output becomes `learning`;
- individual quality becomes `collective improvement`;
- one benchmark becomes `AI capability`;
- a short-term metric silently becomes a long-term claim;
- a negative local result silently becomes a claim about workers or society.

### The cheap version

Complete this sentence before deployment:

> For **this population**, **this setup** should improve **this outcome** relative to **this comparator** over **this time horizon**.

If that sentence sounds embarrassingly narrow, good. Now you know what you are actually testing.

## 5. What would make us change the setup or conclusion?

This is the question I wish more AI projects asked before launch instead of after the dashboard has a favorite color.

What result would make you stop using the current configuration?

What error rate is unacceptable?

What review burden would erase the speed gain?

What new evidence would force a claim rewrite?

What model/tool change would trigger retesting?

What outcome would show that the local win did not roll up?

A decision that cannot lose is not a test.

It is a preference with analytics.

### Red flags

- every result can be explained as success;
- a failed run is silently repeated until it passes;
- a framework survives because its definitions expand after every objection;
- a deployment remains `successful` after the outcome that mattered stopped improving;
- the process itself becomes too expensive but nobody is allowed to remove controls.

### The cheap version

Write two or three failure/stop conditions before you become attached to the setup.

That is enough to make changing your mind a planned outcome instead of a humiliation.

## A normal-person example

Suppose you want to use AI to produce a weekly research brief from a folder of approved reports.

You could build an autonomous multi-agent evidence platform with long-term memory, citation verification, a judge ensemble, workflow traces, and a dashboard that looks like NORAD.

Or you could start here.

**Arrangement:** AI drafts from the approved folder. Human owns final approval. For important claims, the AI must include the exact source passage it relied on.

**State:** the approved folder has versioned source files and one current requirements document. Replaced sources stay archived but are marked superseded.

**Checks:** links/files must resolve. Quantitative claims are compared against the cited passage/table. The human spot-checks the claims that affect the decision rather than rereading every sentence with equal intensity.

**Outcome:** target a reduction in drafting time **without increasing unsupported material claims**. If analyst learning also matters, measure that separately; drafting speed will not answer it.

**Change condition:** if verification time erases most of the drafting gain, unsupported claims exceed the agreed threshold, or a simpler workflow performs just as well, change the arrangement.

You can run that with a shared folder, a document template, and a checklist.

The point is not to copy this repo.

The point is to expose enough hidden assumptions that the workflow can lose.

## How much machinery should you use?

I would think about three rough levels, but do not turn them into maturity stages.

### Light

For low-stakes, reversible work:

- keep the source/input;
- keep the output;
- state what success means;
- do one focused check on the failure that matters;
- preserve a meaningful correction if you might need it later.

This is probably where most ordinary AI work belongs.

### Medium

For work that persists, affects other people, or needs later explanation:

- version important inputs and decisions;
- separate source material from your synthesis;
- record a few load-bearing claims/assumptions;
- use deterministic checks where available;
- preserve review/correction history;
- define what would trigger revision.

This is where Git starts becoming useful even for work that is not software.

### Heavy

For high-consequence work, research, regulated decisions, expensive experiments, or systems where the process itself is under examination:

- freeze exact experimental/review inputs;
- preserve model/tool configuration and raw outputs;
- distinguish failed execution from failed hypothesis;
- keep source/evidence/claim/decision state separate;
- test evidence selection, not just downstream reasoning;
- preserve supersession and selective invalidation;
- measure process cost prospectively;
- use independent/heterogeneous review only where you can explain what independence or complementarity is supposed to buy.

This is where parts of AI Work Autopsy live.

Heavy is not `better`.

Heavy is expensive and has more places to break.

Use it when the failure surface earns it.

## What I would build first for a long-running AI project

If I had one afternoon and wanted to make a serious AI-assisted project less fragile, I would not start by installing an agent framework.

I would create four boring things:

**A current-state file.** What are we doing, what decisions are current, what is next?

**A decision log.** Only the consequential choices and why they changed.

**A source/artifact folder with versions.** Enough to recover what important outputs were based on.

**A small check list.** Which failures matter and how are they checked?

Then I would let the workflow earn additional machinery by failing.

This is almost the opposite of how we built AI Work Autopsy, which is another reason I trust the recommendation.

## What about prompting?

Prompting still matters.

A bad prompt can absolutely ruin a task.

A good prompt can materially improve it.

But once the project lasts longer than one exchange, prompt quality becomes one input among several.

The best prompt in the world cannot make a stale requirement current.

It cannot make an unreviewed source reviewed.

It cannot make a weak test cover a missing behavior.

It cannot make individual speed equal organizational output.

It cannot make another model call independent.

It cannot recover a decision that existed only in a dead chat unless the relevant information is supplied again.

So yes, prompt engineer.

Then keep going.

The work did.

## The version I would put on a sticky note

If the rest of this book disappears into the same hole as every productivity framework I have ever bookmarked, keep this:

> **What setup are we actually using?**
>
> **What information is actually in control?**
>
> **What can the checks actually prove?**
>
> **What outcome actually got better?**
>
> **What would make us change our mind?**

That is not the new five-stage framework.

There is no order implied.

The questions overlap.

They are incomplete.

They are just the five questions I would rather be caught without an answer to.

The project began by trying to give AI-assisted work a clean map.

What survived was closer to a flashlight.

That is enough to get to the ending.

---

## Draft support / revision notes — remove before publication

- Explicitly keep this as a practitioner field guide, not a canonical ontology/stage model/complete list.
- The light/medium/heavy levels are proportionality examples, not validated maturity tiers.
- Threshold language in the example is hypothetical; do not imply the project established a universal acceptable unsupported-claim rate.
- `current-state file / decision log / source folder / checklist` is case-derived advice, not direct empirical finding.
- Consider companion guide later for exact GitHub/ChatGPT implementation; keep this manuscript tool-agnostic enough to survive product changes.
- Do not overload the final sticky-note version with caveats; put the non-framework disclaimer once nearby and move on.
- If user feedback says this is still too method-y, retain the five questions and cut most implementation detail into the companion guide.