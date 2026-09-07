# AI Work Autopsy

## Opening sketch v0 — not canonical manuscript text

### Okay, what the hell did we just do?

Late in the weekend, after we had built enough research machinery to make a small compliance department feel underdressed, I asked ChatGPT a very simple question:

> **what has happened, what did we do, what did we learn, what did we change, what is left, and what is next**

That was not me being philosophical. I genuinely wanted to know.

By then the project had a GitHub repository full of sources, evidence records, claims, decisions, experiments, adversarial reviews, failed runs, integrity checks, and an increasingly elaborate record of why one thing was allowed to depend on another thing. We had killed the framework the project started with, discovered papers we had missed, built a controlled reviewer harness, argued with our own source schema, and somehow reached the point where a conversation about using AI had its own CI pipeline.

And the human steering it was asking the AI to explain what the fuck we had learned.

That is probably the cleanest place to begin.

This project started with a practical irritation. Everyone had advice about how to use AI. Prompt engineering. Context engineering. Agent engineering. Workflow engineering. Loop engineering. Somewhere, I assume, a LinkedIn post is being written right now announcing **Epistemic Vibe Orchestration Engineering** and offering a certification by Thursday.

Some of that advice is useful. A lot of it has the same basic problem: it keeps renaming a bigger piece of the workflow and then acting as though the new noun solved it.

I wanted to know what competent AI-assisted work looked like once the work stopped fitting inside one clever prompt. What happens when the job lasts long enough to accumulate sources, decisions, mistakes, revisions, tools, handoffs, and enough generated output that nobody can casually reread all of it before lunch?

Our first answer was neat:

> **Choose → Ground → Collaborate → Verify → Compound**

I liked it. It was memorable. It looked teachable. It had arrows, which is usually how you know a framework is about to start charging rent.

The framework did not survive the weekend.

But that is not actually the most interesting part of the story.

The more interesting part is **how the weekend worked at all**.

## I was not sitting there operating a research protocol

If you read the repository without the conversations that produced it, you can get a very flattering and very wrong impression of me.

The repo contains research briefs, claim ledgers, frozen review packets, adjudications, experiment manifests, source-state audits, and enough formal vocabulary to make it look as if I sat down Friday night and said:

> *First, I shall freeze a bounded research question and define its falsification conditions.*

No.

I chatted with ChatGPT.

I would ask what we should do next. I would throw it a paper. I would say something felt wrong. Sometimes I would say, more or less, **take the wheel**. The ChatGPT session would disappear into tools for a while and come back having inspected GitHub, updated work, designed an experiment, or decided the next step required something it could not do from the chat.

When that happened, it would give me the exact command to run or a prompt to hand to a local Codex/Astra session. I would execute the local piece, paste the ugly result back into chat, and the orchestrator would decide what changed next.

I named the long orchestrator chats **ADAM 1**, **ADAM 2**, and later **ADAM 3** because eventually it became useful to know which giant conversation had done what. ADAM is not a character in this book. It is just the label I gave the ChatGPT sessions doing the project-level sequencing.

The pronouns need a disclosure of their own. **I** means me when the decision, observation, mistake, or opinion was mine. **ADAM** means the orchestrator when an action is attributable to that session. **We** means the annoying but important category where the thing genuinely emerged from interaction: I noticed or constrained something, ADAM decomposed it, another tool might have executed a bounded piece, and the result came back into the loop for another decision.

That distinction matters because `AI helped` is nowhere near precise enough to describe what happened.

The repository formalized the work as it grew. The conversation became a research/build system before either of us had really decided to build one.

And then the system started auditing itself.

## We learned actual things

This report is not only a memoir about accidentally building an unnecessarily well-documented research project.

The research changed several things I would now refuse to casually collapse together.

A second AI review is **not automatically independent scrutiny** just because another model call happened.

`Human + AI` is **not one treatment**, and direct assistance is not automatically the best arrangement.

Information being present, retained, or retrieved is **not the same thing as the right information reliably controlling the current task**.

A test, judge, or reviewer only establishes the property it can actually observe; passing a check is not universal validation.

Better performance **while AI is available** does not by itself establish that the human performs better when the AI goes away.

A gain for an individual or local task does not by itself establish a gain for the collective or organization.

And strong positive effects in one task, population, assistance design, outcome, or time horizon do not automatically transfer to another.

Those are not seven new stages. I am not replacing the dead framework with **The Seven Sacred Not-Equals Signs™**.

They are boundaries that kept surviving when we tried to make the evidence cleaner than it was.

That is the substance of this report.

The weird weekend is how we got there.

## The snake is still eating its tail

There is an obvious credibility problem.

AI helped research a report about working with AI. AI helped build the infrastructure that audited the research. AI helped design experiments challenging the AI-assisted claims. AI helped write the manuscripts. Now AI is helping reconstruct the human-AI interaction after an AI-written manuscript misrepresented how that interaction actually worked.

I do not have a fancy disclosure statement that pulls the tail back out of the snake's mouth.

We are consuming our own tail.

The best thing I can offer instead is the body.

The repository preserves enough sources, evidence, claims, decisions, experiments, reviews, failures, and revisions that you do not have to take the polished version of this story on faith. The repo is not proof. Provenance is not truth. It just gives you somewhere to push when a sentence sounds too neat.

That includes this sentence.

Over the next chapters I am going to answer the question I asked ADAM at the end of the weekend:

**What happened? Who actually did what? What did the research teach us? What changed because of it? What would I do differently now?**

Then, if you think I am full of shit, the receipts are there.

That is what the autopsy table is for.

---

## Draft support / fact-check notes — remove from publication prose

- Restore ordinary reader-facing citations for each empirical conclusion before freezing V3.
- Validate exact weekend chronology against the Git-backed reconstruction.
- Preserve `ADAM` as a chat-label, not anthropomorphic identity.
- Keep human/orchestrator role observations as case evidence, not general empirical prescriptions.
- The raw chat excerpts remain private reconstruction material; exact excerpts require final publication curation.
- Do not re-expand this opening with Brain Swap, API-key, Astra-cost, or prior-art scenes; they now have dedicated chapters.
