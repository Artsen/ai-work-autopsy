# AI Work Autopsy

## Opening sketch v1 — not canonical manuscript text

### Okay, what the hell did we just do?

Late in the weekend, after we had built enough research machinery to make a small compliance department feel underdressed, I asked ChatGPT a very simple question:

> **what has happened, what did we do, what did we learn, what did we change, what is left, and what is next**

That was not me being philosophical. I genuinely wanted to know. By then the project had a GitHub repository full of sources, evidence records, claims, decisions, experiments, adversarial reviews, failed runs, integrity checks, and an increasingly elaborate record of why one thing was allowed to depend on another thing. We had killed the framework the project started with, built a controlled reviewer harness, attacked our own source model, handed work between giant ChatGPT sessions, and somehow reached the point where a conversation about using AI had its own CI pipeline.

And the human steering it was asking the AI to explain what the fuck we had learned. That is probably the cleanest place to begin, because the first two manuscripts managed to hide the most interesting part of the project behind the machinery. They made it sound as if I had sat down with a formal research protocol, executed it carefully, and then documented the result. I did not. The core research transformation happened over one ridiculous weekend; the editing has already taken longer than the investigation.

This project began with a practical irritation. Everyone had advice about how to use AI: prompt engineering, context engineering, agent engineering, workflow engineering, loop engineering, and whatever compound noun is getting a conference track this week. Somewhere, I assume, a LinkedIn post is being written right now announcing **Epistemic Vibe Orchestration Engineering** and offering a certification by Thursday.

Some of that advice is useful. A lot of it keeps enlarging the thing being named and then acting as though the new noun solved the underlying problem. I wanted to know what competent AI-assisted work looked like once the job stopped fitting inside one clever prompt; once it lasted long enough to accumulate sources, decisions, mistakes, revisions, tools, handoffs, and enough generated output that nobody could casually reread all of it before lunch.

Our first answer was neat:

> **Choose → Ground → Collaborate → Verify → Compound**

I liked it. It was memorable, teachable, and had arrows, which is usually how you know a framework is about to start charging rent. The framework did not survive the weekend, but its death is not the main story. The more interesting thing is how the weekend worked at all, how the project became structured enough to look back at itself, and what that self-inspection changed.

## I was not sitting there operating a research protocol

If you read the repository without the conversations that produced it, you can get a very flattering and very wrong impression of me. The repo contains research briefs, claim ledgers, frozen review packets, adjudications, experiment manifests, source-state audits, deterministic checks, and enough formal vocabulary to make it look as if I sat down Friday night and said: *First, I shall freeze a bounded research question and define its falsification conditions.*

No. I chatted with ChatGPT.

I would ask what we should do next, throw it a paper, say something felt wrong, ask it to explain what it had just spent forty paragraphs formalizing, or simply say some variation of **take the wheel**. The ChatGPT session would disappear into tools for a while, sometimes for a long while, and then return after inspecting GitHub, editing files, opening or merging work, designing an experiment, reconciling project state, or deciding that the next step required something it could not do from the chat.

When local work was needed, it gave me the exact command or a prompt for a Codex/Astra session. I ran the local piece, pasted the result back, and the orchestrator decided what that result changed. I named those project-level ChatGPT sessions **ADAM 1**, **ADAM 2**, and later **ADAM 3** because eventually it became useful to know which giant conversation had done what. ADAM is not a fictional researcher I role-played with; it is just my label for the ChatGPT orchestrator chats.

The pronouns need a disclosure of their own. **I** means me when the observation, mistake, preference, or decision was mine. **ADAM** means the orchestrator when an action is attributable to that session. **We** is the irritating but necessary category where the result genuinely emerged from the interaction: I noticed or constrained something, ADAM turned it into an operational problem, another model or local tool may have executed a bounded piece, and the result came back into the loop for another decision.

That distinction matters because `AI helped` is nowhere near precise enough to describe what happened. I was not merely clicking Approve, but I also was not authoring the formal method line by line. A lot of my highest-impact contributions looked more like **this seems wrong**, **are we rebuilding shit somebody already made?**, **why are we paying Astra to do this?**, or **what the fuck did we actually learn?** ADAM did most of the decomposition, sequencing, formalization, GitHub state management, and experiment design that followed those interventions.

## The conversation grew an exoskeleton

The repository was created late Friday night. Within minutes, the conversation was already externalizing itself: publication rules, a project charter, a claim ledger, and a public-facing idea that the eventual repo should show how the sausage was made. A couple of hours later the research ledger had deterministic tests and CI. I had not asked for an executable epistemic state machine; I wanted us to stop losing track of why we believed things.

The formal process grew because the conversation kept running into failures that plain chat handled badly. A paper could be found but never enter the evidence path that mattered. A claim could point to evidence in the wrong review state. A second model call could look like independent scrutiny without actually establishing independent failure coverage. A historical summary could become stale while the repository kept moving. A reviewer could correctly identify a manuscript problem and the edit could still fail to fix the manuscript.

Every time one of those distinctions mattered, the project tended to grow another little bone around it. That is how we ended up with a research system instead of a chat transcript; it is also how the project started turning around and examining the thing that was building it.

That self-inspection changed the substance. We ended up with seven bounded claims, but the reader does not need seven IDs to understand the payoff. The research kept forcing us to separate things that AI discourse casually collapses: another model call is not automatically another line of defense; `human + AI` is not one treatment; information existing somewhere is not the same as the right information controlling the task; a passing check is not an all-purpose certificate; a favorable result in one configuration does not automatically travel to another; better assisted performance is not the same measurement as better later unaided performance; and a local win does not, by itself, establish a collective or organizational win.

Those are not seven new stages. I am not replacing the dead framework with **The Seven Sacred Not-Equals Signs™**. They are boundaries that survived because the evidence kept punishing us whenever we tried to erase them.

## The project was useful partly because it could embarrass us

Preserving the process also meant preserving undignified failures. While building the controlled API-review harness, for example, we went through increasingly elaborate technical explanations for a series of HTTP 400 errors. We investigated request shapes, model IDs, SDK behavior, raw HTTP, environment variables, project routing, and several hypotheses that sounded much smarter than the eventual cause.

The eventual cause was me pasting the API key wrong.

That incident does not prove some grand theory about human oversight. It proves that I can paste a key incorrectly. What mattered was that the project could keep the failed probes, distinguish useful diagnostics from explanations that turned out not to be causal, and continue without rewriting history so everybody looked clairvoyant. The same distinction later mattered in less funny places: detecting a bug is not verifying the repair; finding a paper is not using it; retrieving an update is not letting it win; producing another review is not automatically adding new assurance.

This is where the word **autopsy** became more than a title. We were not just collecting good practices. We were preserving enough failed and superseded state to see what had broken, why it had broken, and whether the repair actually changed the thing we cared about.

## The snake is still eating its tail

There is an obvious credibility problem here. AI helped research a report about working with AI. AI helped design checks used to challenge the AI-assisted research. AI helped write code that preserved those checks. AI reviewed prose describing the process. Now AI is helping reconstruct the chat logs after an AI-written manuscript misrepresented how the AI-assisted process actually worked.

I do not have a fancy disclosure statement that pulls the tail back out of the snake's mouth. We are consuming our own tail.

The best thing I can offer instead is the body. The repository preserves enough of the sources, evidence, claims, decisions, experiments, reviews, failures, and revisions that you do not have to take the polished version of this story on faith. The repo is not proof that the conclusions are right; provenance is not truth. It does give you somewhere to push when a sentence sounds too neat.

Over the next chapters I am going to answer the question I asked ADAM late in the weekend: **what happened, what did we actually learn, what changed because of it, and what would I do differently now?** The story starts with the operating loop between the human and the orchestrator, then follows the places where the research changed what we thought about review, state, configuration, verification, outcomes, and process itself.

Then, if you think I am full of shit, the receipts are there. That is what the autopsy table is for.

---

## Draft support / fact-check notes — remove from publication prose

- restore ordinary reader-facing citations for each empirical conclusion;
- link claim boundaries to CLM-0001 through CLM-0007 without exposing ledger IDs in every sentence;
- validate exact repository counts/timing against `ORCHESTRATOR-WEEKEND-CHRONOLOGY.md`;
- preserve `ADAM` as chat-label terminology, not anthropomorphic identity;
- ensure the API-key quote or paraphrase is publication-approved before finalization;
- do not turn the observed human-orchestrator allocation into a general empirical prescription;
- retain the distinction between durable project state, task state, and operating context;
- keep Cui out of the opening unless it later earns a concrete downstream role.