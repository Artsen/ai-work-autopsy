# What I would actually do next time

*V3 chapter sketch v1 — not canonical manuscript text*

After all of that, here is the deeply inconvenient conclusion: you probably do **not** need a claim ledger, frozen adversarial packets, source-state assertions, a semantic dependency graph, a controlled API reviewer harness, three layers of provenance, and a repository that can explain why a sentence changed on Saturday at 4:12 p.m.

I needed some of that because the project itself became the specimen. You need enough structure to stop the failure you actually care about, which can be much smaller.

The most useful part of the old manuscript was a handful of questions. I am keeping them because, unlike the five-stage framework, they survived contact with both the evidence and the project. They are not stages and they are not complete; they are the things I would ask before trusting a consequential AI-assisted workflow.

## 1. What arrangement are we actually testing?

Do not tell me `human + AI`; tell me what happens. Who starts the task? Who generates the first substantive output? Who has authority to accept it? Who sees the source material? Who handles uncertainty? Does the AI advise, draft, route, automate, critique, summarize, search, or decide? What does the human actually do besides technically remaining `in the loop`, and what plausible alternative are we comparing against?

If you cannot describe the arrangement, you cannot tell whether a result transfers when the arrangement changes. Red flags include `human in the loop` being the entire design description, AI and human roles changing mid-project while the result is treated as one intervention, nobody being able to state the comparator, or review work quietly consuming the speed gain from generation.

The cheap version is one paragraph:

> Human does X. AI does Y. Uncertain cases go to Z. The alternative we are comparing against is Q.

That may be enough.

## 2. What information is actually controlling this run?

Do not ask only whether the model **has access** to the information. Ask what is active, current, and allowed to win. Which requirement is authoritative? Which source version is current? What is merely history? What happens when two sources disagree? If a previous decision was superseded, can the old one still leak into the next run? If you resume in a new chat tomorrow, what state survives outside the conversation?

Red flags include `it's somewhere in the chat`, a new document being uploaded while an old summary still controls the prompt, several versions of the same fact with no current one marked, a handoff being treated as more authoritative than the state it summarizes, or important sources existing in storage without ever entering the decision path.

The cheap version is equally boring: keep current requirements, important sources, and consequential decisions in one durable place. If something is replaced, mark the old thing replaced. For many projects, a normal document folder plus Git or another versioned work surface is enough; it does not need our research ontology.

## 3. What does each check actually establish?

Start with the failure, not the prestige of the checker. What are you worried will be wrong? Can a deterministic check see it? Does it require comparing the output with a source? Does it require domain judgment? Would another model plausibly see something the first one missed, or are you buying a second paragraph of confidence? What happens when the checker is uncertain?

Red flags include `a human reviewed it` being treated as proof, `another AI checked it` being treated as independence, a test passing while nobody can explain what behavior it covers, citation existence being confused with citation support, reviewer agreement being confused with correctness, or a reviewer identifying a problem followed by an edit that nobody evaluates as a finished artifact.

The cheap version is to use the cheapest valid check for the property. Parse syntax with a parser. Test deterministic behavior with tests. Check source claims against the source. Use human or model judgment where the property genuinely requires judgment. Do not convene a constitutional court to validate JSON.

## 4. What outcome are we calling success?

`Productivity` is not an answer. Faster at what? Better for whom? While the AI is present or after it is gone? Individual output or team result? Immediate quality or long-term maintenance? More content or fewer important errors? If two goals conflict, which one wins?

Red flags are the jumps we kept seeing in the literature and in our own writing: `time saved` becoming `organizational productivity`, assisted output becoming `learning`, individual quality becoming `collective improvement`, one benchmark becoming `AI capability`, or a short-term metric quietly becoming a long-term claim.

The cheap version is to complete one sentence before deployment:

> For **this population**, **this setup** should improve **this outcome** relative to **this comparator** over **this time horizon**.

If that sentence sounds embarrassingly narrow, good. Now you know what you are actually testing.

## 5. What would make us change the setup or conclusion?

This is the question I wish more AI projects asked before launch instead of after the dashboard has a favorite color. What result would make you stop using the current configuration? What error rate is unacceptable? What review burden would erase the speed gain? What new evidence would force a claim rewrite? What model or tool change would trigger retesting? What outcome would show that the local win did not roll up?

A decision that cannot lose is not a test; it is a preference with analytics. Red flags are familiar: every result can be explained as success, a failed run is silently repeated until it passes, a framework survives because its definitions expand after every objection, or the process itself becomes too expensive but nobody is allowed to remove controls.

The cheap version is to write two or three failure or stop conditions before you become attached to the setup. That is enough to make changing your mind a planned outcome instead of a humiliation.

## A normal-person example

Suppose you want to use AI to produce a weekly research brief from a folder of approved reports. You could build an autonomous multi-agent evidence platform with long-term memory, citation verification, a judge ensemble, workflow traces, and a dashboard that looks like NORAD. Or you could start here.

**Arrangement:** AI drafts from the approved folder; a human owns final approval; important claims include the exact source passage they rely on.

**State:** the approved folder has versioned source files and one current requirements document; replaced sources stay archived but are marked superseded.

**Checks:** links and files must resolve; quantitative claims are compared against the cited passage or table; the human spot-checks claims that affect the decision instead of rereading every sentence with equal intensity.

**Outcome:** reduce drafting time **without increasing unsupported material claims**. If analyst learning also matters, measure that separately; drafting speed will not answer it.

**Change condition:** if verification time erases most of the drafting gain, unsupported claims exceed the agreed threshold, or a simpler workflow performs just as well, change the arrangement.

You can run that with a shared folder, a document template, and a checklist. The point is not to copy this repo; the point is to expose enough hidden assumptions that the workflow can lose.

## How much machinery should you use?

I would think about three rough levels, but not as maturity stages.

**Light:** low-stakes, reversible work. Keep the source/input, keep the output, state what success means, do one focused check on the failure that matters, and preserve a meaningful correction if you might need it later. This is probably where most ordinary AI work belongs.

**Medium:** work that persists, affects other people, or needs later explanation. Version important inputs and decisions, separate source material from synthesis, record a few load-bearing claims or assumptions, use deterministic checks where available, preserve review/correction history, and define what would trigger revision. This is where Git starts becoming useful even for work that is not software.

**Heavy:** high-consequence work, research, regulated decisions, expensive experiments, or systems where the process itself is under examination. Freeze exact experimental or review inputs, preserve model/tool configuration and raw outputs, distinguish failed execution from failed hypothesis, keep source/evidence/claim/decision state separate, test evidence selection instead of only downstream reasoning, preserve supersession and selective invalidation, measure process cost prospectively, and use heterogeneous review only where you can explain what complementarity is supposed to buy.

Parts of AI Work Autopsy live in the heavy category. Heavy is not `better`; it is expensive and has more places to break. Use it when the failure surface earns it.

## What I would build first for a long-running AI project

If I had one afternoon and wanted to make a serious AI-assisted project less fragile, I would not start by installing an agent framework. I would create four boring things: a current-state file saying what we are doing, what decisions are current, and what comes next; a decision log containing only consequential choices and why they changed; a versioned source or artifact folder sufficient to recover what important outputs were based on; and a small checklist saying which failures matter and how they are checked.

Then I would let the workflow earn additional machinery by failing. This is almost the opposite of how we built AI Work Autopsy, which is another reason I trust the recommendation.

## What about prompting?

Prompting still matters. A bad prompt can ruin a task and a good prompt can materially improve it. But once the project lasts longer than one exchange, prompt quality becomes one input among several.

The best prompt in the world cannot make a stale requirement current, make an unreviewed source reviewed, make a weak test cover missing behavior, make individual speed equal organizational output, make another model call independent, or recover a decision that existed only in a dead chat unless the relevant information is supplied again.

So yes, prompt engineer. Then keep going. The work did.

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

That is not the new five-stage framework. There is no order implied, the questions overlap, and they are incomplete. They are simply the five questions I would rather be caught without an answer to.

The project began by trying to give AI-assisted work a clean map. What survived was closer to a flashlight, and that is enough to get to the ending.

---

## Draft support / revision notes — remove before publication

- Keep this as a practitioner field guide, not a canonical ontology, stage model, or complete list.
- Light/medium/heavy are proportionality examples, not validated maturity tiers.
- Threshold language in the example is hypothetical; do not imply a universal acceptable unsupported-claim rate.
- `current-state file / decision log / source folder / checklist` is case-derived advice, not direct empirical finding.
- Keep exact GitHub/ChatGPT implementation details for a possible companion guide rather than this manuscript.
- If later readers still find this too method-heavy, retain the five questions and cut most implementation detail.