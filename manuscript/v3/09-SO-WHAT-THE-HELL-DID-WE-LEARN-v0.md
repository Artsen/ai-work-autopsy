# So what the hell did we learn?

*V3 ending sketch v0 — not canonical manuscript text*

At the beginning of this report I asked ADAM:

> **what has happened, what did we do, what did we learn, what did we change, what is left, and what is next**

I asked because, after one ridiculous weekend of research, code, papers, reviewer experiments, source audits, failed runs, framework surgery, local tools, API calls, and GitHub archaeology, the person steering the project could no longer summarize the project without help from the project.

That was funny.

It was also the manuscript problem in miniature.

We had built a system that was increasingly good at preserving **why** things changed and increasingly bad at telling a normal person **what the fuck the changes added up to**.

So here is the answer I wish the first manuscript had given me.

## What happened?

I started with a practical question about doing serious work with AI once the task becomes bigger than one prompt.

We came up with a neat five-stage framework.

Then the conversation started accumulating enough research and state that ChatGPT began building a repository around itself: sources, evidence records, claims, decisions, reviews, experiments, tests, failures, and handoffs.

The system became inspectable enough to challenge the framework that helped create it.

The framework failed.

We did not replace it immediately.

We attacked the evidence selection, found relevant material outside the reviewed corpus, expanded the research, changed the claims, and eventually wrote a manuscript explaining the whole thing as if I had consciously performed a formal protocol from the beginning.

I read that manuscript and said, essentially:

> **I did not do this. I talked to you and you worked your way through it.**

So the autopsy acquired another body.

The book itself.

That is what happened.

## What did we actually do?

The human part and the AI part were not cleanly separable, but they were not indistinguishable either.

I supplied the original goal, constraints, outside sources, taste, weird questions, occasional execution, and many of the moments where something simply smelled wrong.

ADAM did most of the project-level decomposition: reconciling current state, deciding what dependency came next, turning my complaints into bounded research or engineering problems, managing GitHub work, designing experiments, writing formal records, interpreting outputs, and deciding when the next step required something outside the chat.

Astra/Codex did local work when the task genuinely needed my filesystem, private artifacts, credentials, bulk processing, or mechanical execution.

Deep Research and reviewer configurations supplied bounded external observations.

Git preserved enough durable state that the project could survive a new chat window, reject stale handoffs, preserve failed work, and explain why the current answer differed from the old one.

That was the operating system.

It emerged. We did not sit down with a whiteboard and design it whole.

## What did the research teach us?

Seven current claims survived the evidence/review process, but I would not ask a reader to memorize seven IDs.

The useful conclusions are simpler.

**More AI is not automatically a better configuration.**

`Human + AI` hides the arrangement. Direct assistance can be excellent, useless, or worse than another allocation depending on the task and setup. Augmenting a human is not the same comparison as beating the better standalone actor. The form of assistance can matter as much as the fact that AI is present.

**More information is not automatically better state.**

Information can exist, be retrieved, and still fail to control the answer. Position, distractors, stale premises, unresolved conflicts, missing progression, and handoff gaps are different failures. For persistent work, what matters is not merely what the system can see but what state is actually allowed to govern the next decision.

**More review is not automatically more assurance.**

Another model call is another observation, not automatically another independent line of defense. Human, AI, and deterministic tests are checker categories, not validity guarantees. A check earns its place by being able to see the failure we care about.

**Better output is not automatically the outcome we meant.**

Assisted performance is not later unaided capability. Individual gain is not organizational gain. Faster does not automatically mean more productive. Higher-rated output does not answer diversity. A favorable metric can be completely real and still answer the wrong question.

**AI effects do not travel for free.**

Task, population, assistance design, comparator, outcome, and horizon can change the result. We found substantial positive effects and meaningful negative or null effects. The honest conclusion is not `AI works` or `AI doesn't work`. It is that the deployment itself is a hypothesis.

That is what the research taught us.

Not no conclusion.

Not `it depends` as an intellectual escape hatch.

**It depends on things we can name, observe, and sometimes change.**

That is much more useful.

## What did we change?

The biggest change is that I no longer think the prompt is the right unit for understanding serious AI-assisted work.

Prompt quality matters.

But the thing that fails may live outside the prompt:

- the wrong worker got the task;
- the right source never entered the synthesis;
- a stale decision outranked the current one;
- a reviewer repeated the producer's blind spot;
- a test checked the wrong property;
- the metric measured the wrong level;
- an edit responded to criticism without fixing the artifact;
- a project summary became stale while the project kept moving.

Once the work persists, the unit I care about more is the **decision path**: which arrangement acted, which state controlled it, what checks constrained it, what result was measured, and what could force it to change.

That is why the repo mattered.

Not because GitHub makes research true.

Because decisions that outlive the chat need somewhere to remain inspectable after everybody's context has moved on.

## What would I do differently now?

I would build less at the beginning.

That may be the most expensive lesson in this book.

I would not begin with a grand autonomous research stack.

I would begin with a durable current-state note, a small decision log, versioned important artifacts, and a handful of checks tied to actual failure modes.

I would make the human/AI/tool roles explicit early:

Who chooses the next problem?

Who can execute it?

What state survives?

Who decides what the result changes?

I would treat the first framework as temporary scaffolding and write its kill conditions before becoming attached to it.

I would use critics when they have a job, not because another reviewer looks rigorous.

I would separate source, evidence, claim, and prose earlier for work where those distinctions matter.

I would periodically challenge evidence selection at major synthesis boundaries instead of doing blind-review theater on every sentence.

I would measure human review/maintenance time before claiming the automation is cheap.

And I would make one person actually read the whole manuscript as a normal reader sooner.

That last one sounds obvious because it is.

The system was excellent at reviewing parts of itself. It still needed a human to say the whole thing was boring and wrong in a more basic way.

## What is left?

A lot.

The evidence base is not the final literature on AI-assisted work.

Models, interfaces, agent systems, and workplace adoption are moving too quickly for that fantasy.

We still do not know how to prospectively choose the best human/AI configuration across open-ended tasks.

We do not have a good general measure of marginal reviewer value across realistic professional artifacts.

We do not know the right amount of durable external state for every kind of work.

We do not have enough long-horizon evidence about how assistance changes unaided human capability, organizational design, or collective output.

We do not know where the review bottleneck moves when AI can generate far more work than humans can inspect.

And we definitely did not prove that this methodology has positive net ROI.

Those are open questions, not bugs in the ending.

A real conclusion should make the unknowns smaller and sharper, not pretend they disappeared.

## What is next?

For the manuscript: fewer internals, better citations, external readers, and another attempt to see whether a person who did not live inside the repo can reconstruct the same story and the same practical conclusions.

For the research: keep the claims bounded, update them when the evidence changes, and use heavyweight challenge only where the failure surface earns it.

For the software: continue testing whether the semantic state model can make this kind of work resumable and selectively revisable without turning into an enterprise workflow platform nobody asked for.

For me: use the lessons on work that has nothing to do with writing a report about AI.

That is the actual test.

If the only place AI Work Autopsy is useful is AI Work Autopsy, we have built a very ornate method for producing a book-shaped README.

## The thing I am keeping

I started this project looking for a framework.

What I ended up trusting was a set of distinctions.

**Another model call is not automatically another defense.**

**Having information is not the same as using the right information.**

**Human + AI is not one treatment.**

**A passing check is not a universal certificate.**

**Better with the tool is not the same measurement as better after it is gone.**

**A local win is not an organizational win.**

And underneath all of them:

> **If a decision matters, make it possible for reality to change it.**

That is the part I would carry into another project.

Not the dead framework.

Not every field in the ledger.

Not the thirty-dollar weekend fever dream.

The ability to say what we think is happening, preserve enough evidence to challenge it, and change the work when the challenge wins.

## The circularity never went away

There is still a snake eating its own tail here.

AI helped research AI-assisted work.

AI helped build the infrastructure that audited the research.

AI helped design experiments challenging the AI-assisted claims.

AI helped write the manuscripts.

Then the human rejected one of those manuscripts, and AI helped reconstruct the human-AI interaction that the AI-written manuscript had misrepresented.

I do not have a disclosure sentence that makes that circularity disappear.

The best I can do is keep the tail visible.

That is what the repository is for.

Not proof.

Receipts.

You can inspect the claim records. Follow them to evidence. Follow the evidence to the source representation we reviewed. Read the failed experiments. Look at the dead framework. Look at the revisions. Look at the places where the method created its own problems. Look at the old manuscript and decide whether V3 actually fixed what I complained about or just wrote a more charming explanation of the same defect.

Please do that last one.

We have learned not to trust the phrase **addressed reviewer feedback**.

## Final answer

So what the hell did we do?

We started talking about how to work with AI.

The conversation grew a research system around itself.

The system became structured enough to attack its own framework, evidence selection, review methods, state model, costs, and eventually its own explanation of what had happened.

What survived was not a recipe for maximum AI.

It was a better way to ask what the AI, the human, the information, the checks, and the measurement are actually doing in the work.

That is less neat than the diagram we started with.

Good.

The diagram was the first thing the autopsy killed.

---

## Draft support / revision notes — remove before publication

- This ending deliberately answers the cold-open questions directly. Do not replace with another repo-navigation ending.
- Verify current open-question inventory against `research/research-gaps.md` and newest project state before canonical publication.
- `under $30` remains rough author estimate, not formal measured total.
- The seven summarized conclusions must stay aligned with canonical CLM-0001..0007 wording/scope; rhetoric should not widen them.
- `decision path` is explanatory prose, not a new canonical construct unless separately justified.
- The final `if a decision matters...` line is practitioner synthesis/author conclusion, not a literature-established theorem.
- Keep circularity disclosure strong; do not claim the repo removes circularity or proves independence.
- Consider whether `book-shaped README` and `thirty-dollar weekend fever dream` are the right final-draft voice after human read; currently they preserve the intended irreverence.
- External readers should specifically be asked whether the ending resolves what the opening promised and whether they can state the substantive findings without consulting the claim ledger.