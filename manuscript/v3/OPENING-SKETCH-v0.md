# AI Work Autopsy

## Opening sketch v0 — not canonical manuscript text

### Okay, what the hell did we just do?

Late in the weekend, after we had built enough research machinery to make a small compliance department feel underdressed, I asked ChatGPT a very simple question:

> **what has happened, what did we do, what did we learn, what did we change, what is left, and what is next**

That was not me being philosophical. I genuinely wanted to know.

By then the project had a GitHub repository full of sources, evidence records, claims, decisions, experiments, adversarial reviews, failed runs, source fingerprints, integrity checks, and an increasingly elaborate record of why one thing was allowed to depend on another thing. We had killed the framework the project started with, discovered papers we had missed, built a controlled reviewer harness, argued with our own source schema, and somehow reached the point where a conversation about using AI had its own CI pipeline.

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

The repo contains things called research briefs, evidence records, claim ledgers, kill criteria, frozen review packets, adjudications, deterministic integrity checks, experiment manifests, decision records, and source-state audits. Read backward from the finished artifacts and it looks as if I sat down Friday night, cracked my knuckles, and said: *First, I shall freeze a bounded research question and define its falsification conditions.*

No.

I chatted with ChatGPT.

I would ask what we should do next. I would throw it a paper. I would tell it something felt wrong. I would ask it to dumb down whatever it had just spent forty paragraphs explaining. Sometimes I would say, more or less, **take the wheel**. The ChatGPT session would disappear into tools for a while, sometimes a long while, and then come back having inspected GitHub, updated files, opened or merged a pull request, designed an experiment, or decided that the next step required something it could not do from the chat.

When that happened, it would give me the exact command to run or a prompt to hand to a local Codex/Astra session. I would execute the local piece, paste the ugly terminal output back into chat, and the orchestrator would decide what the result meant and what changed next.

I named those orchestrator chats **ADAM 1**, **ADAM 2**, and later **ADAM 3** because eventually it became useful to know which giant conversation had done what. ADAM is not a character in this book and I am not going to pretend the model woke up wanting a research career. It is just the name I gave the ChatGPT sessions that were doing the project-level sequencing.

The pronouns need a little disclosure of their own. In this report, **I** means me when the decision, observation, mistake, or opinion was mine. **ADAM** means the ChatGPT orchestrator when the action is attributable to that session. **We** means the annoying but important category where the thing genuinely emerged from the interaction: I noticed or constrained something, the orchestrator turned it into an operational problem, another tool or model may have executed a bounded piece, and the result came back into the loop for another decision.

That distinction matters because “AI helped” is nowhere near precise enough to describe what happened.

## The conversation started growing an exoskeleton

The Git repository was created late Friday night. Within minutes, the conversation was already externalizing itself: publication rules, a project charter, a claim ledger, a README explaining that the eventual public repo should show how the sausage was made. A couple of hours later the research ledger had deterministic tests and CI.

I did not ask for “an executable epistemic state machine.” I wanted us to stop losing track of why we believed things.

That difference is worth holding onto.

The formal process grew because the conversation kept encountering failure modes that plain chat was bad at remembering. A paper could be found but not actually used. A claim could have supporting evidence listed without the evidence being in the right review state. A reviewer could be a second model call without being meaningfully independent. A historical audit could become “wrong” only because the live project had moved on. A model could confidently summarize a handoff that was already stale by the time the next session read it.

Every time one of those distinctions mattered, the project tended to grow another little bone around it.

That is how we ended up with a research system instead of a chat transcript.

And it is also how the project began turning back around and examining the thing that was building it.

## The human was not just clicking Approve

It would be easy to tell the opposite wrong story too: the AI did everything and I was a carbon-based USB cable shuttling commands between ChatGPT and PowerShell.

The logs do not support that either.

One of the most consequential branches started because I noticed that our “blind” and “informed” reviewer experiments were being done by copy-pasting prompts into ChatGPT windows. That meant we did not really control all of the application context the way an experiment should. I asked whether we should move those reviews into Python/API calls and, importantly, whether we should make *that decision* go through the same skeptical process we were applying to everything else.

ADAM turned that concern into the controlled reviewer harness.

Another branch started because I asked the embarrassing engineering question we should have asked earlier: **are we building a bunch of shit somebody else already solved?** That became a prior-art wheel audit across provenance standards, tracing systems, evaluation tooling, reproducibility practices, and adjacent research infrastructure.

Later, when the project started leaning on Astra for local work, I pointed out a more advanced scientific constraint: **I have to pay for that thing.** The allocation policy changed. Astra became the expensive local hands for work that actually required local files, credentials, bulk mechanical operations, or private artifacts; the orchestrator kept the work it could do directly.

None of those interventions required me to design the forty steps that followed. They mattered because they changed what problem the orchestrator decomposed next.

That turned out to be a recurring division of labor. I supplied a lot of the direction, constraints, taste, annoyance, anomaly detection, and “wait, that sounds like bullshit” pressure. The orchestrator supplied most of the decomposition, sequencing, formalization, GitHub state management, and experiment design. Specialized models and tools did bounded work. GitHub became the place where accepted, failed, disputed, and superseded state could survive all of us.

It was less like giving an assistant a checklist and more like arguing with a project manager who could also write the checklist, update the lab notebook, run half the lab, and occasionally need me to tell it that the lab had disappeared up its own ass.

## It got weird enough to survive replacing the brain

At some point the first orchestrator conversation got too large to be the only place the project lived. We handed the work to a successor session.

ADAM 2 opened with this:

> **Brain swapped. I checked Git before trusting the handoff, and the handoff was already slightly stale.**

That is a funny sentence, but it also captures one of the things the project had accidentally learned.

The written handoff said one thing. GitHub showed that work had already advanced beyond it. The new orchestrator trusted the durable project state, reconstructed what had actually happened, and continued from there.

Then I had to correct *it* because, although it had recovered the project state, it still did not fully understand the operating arrangement between ChatGPT, Astra, local commands, and me.

So the handoff exposed two different problems at once.

**What has happened?** Git was better at answering that.

**How are we supposed to work together from here?** The human still had to restore some of that.

This is a much more mundane version of “AI memory” than the usual sci-fi treatment. No consciousness transfer. No digital soul. Just a practical question: when the current window no longer contains the whole job, what information has to survive somewhere else for the work to continue without quietly becoming a different project?

## We learned actual things about AI too

This report is not only a story about building an unnecessarily well-documented research project.

The research changed several things I would now refuse to casually collapse together.

A second AI review is **not automatically independent scrutiny** just because another model call happened. Human plus AI is **not automatically the best arrangement** merely because it sounds collaborative. Information being present, retained, or retrieved is **not the same thing as the right information reliably controlling the current task**. A test, judge, or reviewer is only useful for the property it can actually observe; passing a check does not magically validate everything around it.

And some of the most important distinctions appeared later. Better performance **while AI is available** does not by itself establish that the human became better when the AI goes away. A gain for an individual or a local task does not by itself establish a gain for the team, organization, or collective outcome you actually care about. Strong positive effects are real in some settings; slowdowns and reversals are real in others. “AI productivity” is often a sentence trying to hide several different questions inside one trench coat.

Those are not seven new steps. I am not replacing the dead framework with **The Seven Sacred Not-Equals Signs™**.

They are boundaries that kept surviving when we tried to make the evidence cleaner than it was.

That is the substance of this report.

The weird weekend is how we got there.

## And yes, the system caught us being idiots

One of the joys of preserving the process is that you do not get to keep only the dignified failures.

While building the controlled API-review harness, we hit a baffling series of HTTP 400 errors. We investigated request envelopes, SDK behavior, model IDs, raw HTTP, environment variables, project routing, service tiers, and increasingly specific hypotheses about how the API might be rejecting us.

Then I reported:

> **so embarrassingly, it was me that fucked the pooch, i couldnt paste my api key with ctrl+v so i tried right click instead lol**

I had pasted the key wrong.

There is probably a management-book version of this story where I say the incident taught us the profound importance of human-in-the-loop observability.

What it actually taught me first was to paste the fucking key correctly.

But the process around the mistake mattered. We could preserve the failed probes, separate changes that were genuinely useful from explanations that turned out not to be causal, and continue without rewriting the history to make ourselves look clairvoyant.

That became a recurring theme. The useful system was not the one where neither participant made stupid mistakes. It was the one where an ordinary mistake did not have to silently corrupt everything downstream.

## The snake is eating its own tail

There is an obvious credibility problem in all of this.

AI helped research a report about working with AI. AI helped design the checks used to challenge the AI-assisted research. AI helped write the code that preserved the checks. AI reviewed the prose describing the process. Now AI is helping reconstruct the chat logs after the first AI-written version of the manuscript misrepresented how the AI-assisted process actually worked.

I do not have a fancy disclosure statement that pulls the tail back out of the snake's mouth.

We are consuming our own tail.

The best thing I can offer instead is the body.

The repository preserves enough of the sources, evidence, claims, decisions, experiments, reviews, failures, and revisions that you do not have to take the polished version of this story on faith. The repo is not proof that the conclusions are right. Provenance is not truth. But it gives you somewhere to push when a sentence sounds too neat.

That includes this one.

Over the next sections I am going to answer the question I asked ADAM at the end of the weekend: **what happened, what did we actually learn, what changed because of it, and what would I do differently now?**

Then, if you think I am full of shit, the receipts are there.

That is what the autopsy table is for.

---

## Draft support / fact-check notes — remove from publication prose

This opening intentionally mixes project-case narrative with external empirical conclusions. Before promotion into canonical V3 prose:

- restore ordinary reader-facing citations for each empirical conclusion;
- link claim boundaries to CLM-0001 through CLM-0007 without exposing ledger IDs in every sentence;
- validate exact repository counts/timing against `ORCHESTRATOR-WEEKEND-CHRONOLOGY.md`;
- preserve `ADAM` as chat-label terminology, not anthropomorphic identity;
- confirm whether the sentence about the first orchestrator becoming `too large` should be phrased more narrowly as a handoff/context-management need;
- ensure the API-key quote and other chat excerpts are explicitly approved for publication before finalization;
- do not turn the human-orchestrator allocation observed in this case into a general empirical prescription;
- retain the distinction between Git state recovery and operating-context recovery;
- keep Cui out of the opening unless it later earns a concrete downstream role.
