# AI Work Autopsy

## A weekend of researching AI-assisted work with AI, and what survived when the project started checking itself

### Okay, what the hell did we just do?

Late in the weekend, after we had built enough research machinery to make a small compliance department feel underdressed, I asked ChatGPT a very simple question:

> **what has happened, what did we do, what did we learn, what did we change, what is left, and what is next**

That was not me being philosophical. I genuinely wanted to know.

By then the project had a GitHub repository full of sources, evidence records, claims, decisions, experiments, adversarial reviews, failed runs, integrity checks, and an increasingly elaborate record of why one thing was allowed to depend on another thing. We had killed the framework the project started with, built a controlled reviewer harness, attacked our own source model, handed work between giant ChatGPT sessions, and somehow reached the point where a conversation about using AI had its own CI pipeline.

And the human steering it was asking the AI to explain what the fuck we had learned.

That is probably the cleanest place to begin, because the first two manuscripts managed to hide the most interesting part of the project behind the machinery. They made it sound as if I had sat down with a formal research protocol, executed it carefully, and then documented the result. I did not. The core research transformation happened over one ridiculous weekend; the editing has already taken longer than the investigation.

This project began with a practical irritation. Everyone had advice about how to use AI: prompt engineering, context engineering, agent engineering, workflow engineering, loop engineering, and whatever compound noun is getting a conference track this week. Somewhere, I assume, a LinkedIn post is being written right now announcing **Epistemic Vibe Orchestration Engineering** and offering a certification by Thursday.

Some of that advice is useful. A lot of it keeps enlarging the thing being named and then acting as though the new noun solved the underlying problem. I wanted to know what competent AI-assisted work looked like once the job stopped fitting inside one clever prompt; once it lasted long enough to accumulate sources, decisions, mistakes, revisions, tools, handoffs, and enough generated output that nobody could casually reread all of it before lunch.

Our first answer was neat:

> **Choose → Ground → Collaborate → Verify → Compound**

I liked it. It was memorable, teachable, and had arrows, which is usually how you know a framework is about to start charging rent.

The framework did not survive the weekend. Its death matters, but it is not the main story. The more interesting thing is how the weekend worked at all, how the project became structured enough to look back at itself, and what that self-inspection changed.

### I was not sitting there operating a research protocol

If you read the repository without the conversations that produced it, you can get a very flattering and very wrong impression of me. The repo contains research briefs, claim ledgers, frozen review packets, adjudications, experiment manifests, source-state audits, deterministic checks, and enough formal vocabulary to make it look as if I sat down Friday night and said: *First, I shall freeze a bounded research question and define its falsification conditions.*

No. I chatted with ChatGPT.

I would ask what we should do next, throw it a paper, say something felt wrong, ask it to explain what it had just spent forty paragraphs formalizing, or simply say some variation of **take the wheel**. The ChatGPT session would disappear into tools for a while, sometimes for a long while, and then return after inspecting GitHub, editing files, opening or merging work, designing an experiment, reconciling project state, or deciding that the next step required something it could not do from the chat.

When local work was needed, it gave me an exact command or a prompt for a Codex/Astra session. I ran the local piece, pasted the result back, and the orchestrator decided what that result changed. I named those project-level ChatGPT sessions **ADAM 1**, **ADAM 2**, and later **ADAM 3** because eventually it became useful to know which giant conversation had done what. ADAM is not a fictional researcher I role-played with; it is just my label for the ChatGPT orchestrator chats.

The pronouns need a disclosure of their own. **I** means me when the observation, mistake, preference, or decision was mine. **ADAM** means the orchestrator when an action is attributable to that session. **We** is the irritating but necessary category where the result genuinely emerged from the interaction: I noticed or constrained something, ADAM turned it into an operational problem, another model or local tool may have executed a bounded piece, and the result came back into the loop for another decision.

That distinction matters because `AI helped` is nowhere near precise enough to describe what happened. I was not merely clicking Approve, but I also was not authoring the formal method line by line. A lot of my highest-impact contributions looked more like **this seems wrong**, **are we rebuilding shit somebody already made?**, **why are we paying Astra to do this?**, or **what the fuck did we actually learn?** ADAM did most of the decomposition, sequencing, formalization, GitHub state management, and experiment design that followed those interventions.

The repository became an exoskeleton for that conversation. It preserved enough project state that a later session could resume the work, enough failure history that we did not have to pretend every run succeeded, and enough claim/evidence structure that a manuscript sentence could eventually be traced backward instead of floating loose because it sounded plausible.

It also created a new danger: once the repository looked formal, we began telling the story as though the formal artifacts were the process we had consciously followed from the beginning. V2 was the cleanest example. I read it and realized that the book was accurately describing a lot of repository machinery while inaccurately describing how I had actually worked.

That failure is one reason this version exists.

### What this report can and cannot establish

There are two kinds of evidence in the chapters that follow. The external studies support bounded claims about human-AI configuration, context use, verification, learning, productivity, and outcomes. The repository and chat history are case evidence about what happened **in this project**. A weird thing that happened between me and ADAM can illustrate a research problem; it does not become a universal empirical law because it is funny and on-theme.

When I say a source or evidence record was `reviewed`, that status belongs to the project workflow and to the representation actually examined. It does not mean the paper is universally true, independently replicated, or immune to later correction. The repository exists to preserve that distinction, not to make it disappear.

There is also an obvious circularity problem. AI helped research a report about working with AI. AI helped design checks used to challenge the AI-assisted research. AI helped write code that preserved those checks. AI reviewed prose describing the process. Now AI is helping reconstruct the chat logs after an AI-written manuscript misrepresented how the AI-assisted process actually worked.

I do not have a fancy disclosure statement that pulls the tail back out of the snake's mouth. We are consuming our own tail.

The best thing I can offer instead is the body. The repository is not proof that the conclusions are right; provenance is not truth. It does give you somewhere to push when a sentence sounds too neat.

The rest of this report is my attempt to answer the question I asked ADAM late in the weekend: what happened, what did we actually learn, what changed because of it, and what would I do differently now?

---

# 1. The turn was bigger than the message

The first mistake I could make in explaining this project is to show you one of my prompts and one of ADAM's answers and call that the unit of work. That is how chat looks on screen; it is not how this project actually moved.

A lot of the time I would type something offensively small like:

> **Okay my dude, take a wheel**

and then nothing visible would happen for a while. Behind the answer box, the orchestrator would inspect GitHub, check CI, read issues, compare current state to the handoff, edit files, merge or open work, decide what dependency came next, and only then come back with a response explaining what it had already done.

In that particular `take a wheel` episode, ADAM finished the prior-art lane, merged the relevant pull request, closed its issue, opened the next source-state branch, rewrote the candidate decision, stopped before mutating the corpus, and handed me an exact prompt for the local run it had decided was now justified.

I supplied twenty-six characters of management wisdom; the system supplied a work breakdown structure.

That sounds like a good advertisement for autonomous agents until you look at the turns that came before it. ADAM knew what kind of work it was allowed to do because I had already spent the project throwing boundaries at it.

## The finished repository makes the human look much more methodical

A decision record has context, alternatives, evidence, caveats, reconsideration triggers, and review provenance. An experiment has a question, controls, validity rules, success conditions, kill conditions, and a run receipt. Once those artifacts exist, it is easy to read history backward and imagine somebody conceived the whole apparatus in that language.

Usually I did not. My side of the interaction was more like `this seems wrong`, `are we rebuilding shit somebody already made?`, `why are we using Astra for this? I have to pay for it`, `what the fuck did we actually learn?`, or `I didn't do any of that; I chatted with you and you worked your way through it`.

Those are not formal methods. They are boundary detections, and some were good, some were late, and some were wrong. What surprised me after reading the logs was how often one of those interventions changed what the orchestrator thought the next problem was.

One of the clearest examples came from our early adversarial-review work. We were trying to compare “blind” and “informed” AI reviewers by copying frozen packets into fresh ChatGPT windows. I eventually asked whether that was actually controlled enough. A fresh product window still has application-level context and behavior we do not fully reconstruct from the pasted prompt, so I suggested moving the reviewer experiment into the API. Then I added the more important constraint: before simply declaring the API cleaner and therefore better, shouldn't we test what the change actually buys us?

ADAM turned that complaint into a calibration experiment. The eventual harness froze the reviewer packet, recorded the exact application-supplied context and model configuration, preserved raw attempts, and separated execution control from any claim that the resulting reviewers had become epistemically independent. I did not design all those steps; I detected the smell. ADAM built the plumbing required to find out whether the smell came from a gas leak or somebody microwaving fish.

The prior-art audit started the same way. We had become very good at building machinery around sources, provenance, reviews, and claims, and I finally asked the engineering question that should usually come before another week of architecture: **has somebody already built this shit?** That question became a bounded wheel audit across existing provenance standards, tracing systems, evaluation tooling, reproducibility practices, and adjacent research infrastructure. Again, one casual human question changed the next branch because the orchestrator could turn it into a sequence of narrower tasks.

## Short prompts were not small tasks

The ADAM 2 export is sequential enough to quantify the shape of this without pretending word count equals intellectual contribution. Across 32 human-to-ADAM turn pairs, the median human turn was 58 words and the median visible ADAM response was 757 words. Twelve of the 32 human turns were 25 words or fewer; several were things like `Great! Now what?`, `Sounds good, please continue`, `nice lets keep going!`, and `Okay my dude, take a wheel`.

A coarse exploratory coding put 13 of those 32 human turns in `returning a local/execution receipt` and seven in `continue/delegate/approve`. That does not mean the human did some calculable minority of the thinking. The rare correction turns were often more consequential than the common transport turns, and token share is a terrible proxy for who changed the branch.

The useful observation is that the visible human message was often a steering or transport interface to a much larger orchestrated work interval. Prompt-by-prompt storytelling therefore misrepresents the project. A better attribution asks four separate questions: who noticed or introduced the problem, who decomposed it into executable pieces, who executed each piece, and who decided what the result changed?

Those answers often belonged to different actors. I might notice that reviewer context was uncontrolled. ADAM might design the experiment. A local worker might execute the harness. I might return the receipt. ADAM might adjudicate the result. I could then keep going, redirect, or tell it the whole interpretation still felt wrong.

Calling all of that `the AI did it` is lazy; calling it `human supervised AI` is not much better. The task moved.

## Astra was a worker, not an oracle

Some jobs genuinely needed the local machine: private PDFs, hashes, bulk transformations, scripts, tests, credentials, or filesystem state the chat did not have. ADAM would stop at that boundary, give me an exact command or Astra/Codex prompt, and I would return the result. Then the result still had to be interpreted.

When a read-only source-state dry run reported that 49 of 77 sources did not map safely to a proposed new schema, the research conclusion was not `Astra says no`. ADAM looked at **why** the mappings failed and concluded that the neat replacement schema had repeated the scope-collapse problem we were trying to fix. The policy changed before the corpus did.

Execution and adjudication were separate jobs. That matters whenever people compare agents by counting the files they changed.

It also mattered for cost. At one point I gave ADAM what may be the most relatable methodological constraint in the entire project:

> **lets make sure we only use astra when we need to (i gotta pay to use it :'( )**

That changed routing. ADAM kept GitHub-side reasoning, sequencing, adjudication, and safe edits where it could; Astra became the expensive local hands for work that actually required my checkout, credentials, private files, or heavy mechanical execution. Nobody ran an experiment proving that arrangement optimal. A resource constraint changed who did what.

## Sometimes my highest-value contribution was being annoying

The API-harness debugging episode is the purest example. We wanted to validate the controlled-review harness, but the API kept throwing bare 400s. ADAM isolated SDK behavior, endpoint behavior, model IDs, request shapes, service tiers, environment variables, project routing, raw HTTPS, and other increasingly credible suspects. Local tooling built diagnostics; I ran them; we generated a respectable pile of failure receipts.

Then I wrote:

> **so embarrassingly, it was me that fucked the pooch, i couldnt paste my api key with ctrl+v so i tried right click instead lol**

I had entered the key wrong.

The lesson is not `humans are the weak link`, and it is not that the methodology heroically solved human error. The smaller, more useful lesson is that the workflow had to survive an ordinary operator mistake. Once the cause was known, we still had to distinguish diagnostics that remained useful controls from hypotheses that turned out not to explain the failure.

That same distinction showed up later in more serious places. A review can correctly identify a manuscript defect without the edit fixing it. A paper can exist in the repository without being active in the synthesis that needs it. A handoff can summarize yesterday accurately and still be stale today. A test can pass while testing the wrong property.

The project became more useful when it stopped treating `something happened` and `the thing we needed happened` as synonyms.

## The human could reject the decomposition too

The loop did not run only one direction. ADAM would sometimes build a beautiful formal object and I would respond, approximately, **what the fuck are you talking about?** Late in the weekend I asked it to explain what had happened, what we had learned, what had changed, what was left, and what came next because the repository had become more legible to a validator than the investigation had become to me.

Auditability and intelligibility are different properties. The first two manuscripts did a pretty good job proving that.

The biggest correction came when V2 described the formal protocol as though I had consciously executed it. I rejected the premise, not the punctuation. That forced us back into the raw interaction and Git history.

So who broke down the task? Usually ADAM broke the work into formal substeps, but its decomposition was repeatedly redirected by constraints, corrections, and failure detections from me. The observed loop was roughly: I notice, want, reject, constrain, misunderstand, or return something; ADAM checks project state and turns that signal into the next operational problem; it works directly or routes a bounded task; I return local receipts where needed; ADAM adjudicates what changes; Git preserves the accepted, failed, or superseded state; I steer again.

I am not putting arrows around that and selling **The Recursive Eightfold Human-Agent Productivity Helix**. It is a description of this case, not a universal framework.

What I would carry forward is much smaller: make explicit who decides the next problem, who can execute it, what state must survive after the turn, and who decides what the result means. Once work spans many decisions and tool intervals, the prompt is no longer the whole unit of analysis. Sometimes the meaningful unit is the decision that survived three prompts, two model instances, one local run, a failed test, and a Git commit.

Sometimes it is twenty-six characters.

> **Okay my dude, take a wheel**

---

# 2. Another AI is not another line of defense

The first time we tried to make the project more trustworthy, we did the most obvious thing possible: we asked another AI to review it. If one model can make a mistake, have a second model check the first one. Use a fresh chat if you are feeling rigorous; use a different model if you are feeling fancy; put three agents in a room, call it a council, and add a diagram with arrows if you are posting on LinkedIn.

The problem is not that these things never help. The problem is that the existence of another model call tells you almost nothing about what new failure coverage you bought.

That became personal because our research process was using AI critics to review AI-produced claims about AI-assisted work. If there was ever a setup capable of becoming a circular little bullshit refinery, this was it.

## We made the reviewer part of the experiment

Moving the review harness into the API gave us much better control over the context **we supplied**. We could record the developer message, user packet, model, reasoning configuration, retries, persistence, usage, and raw output. What it did not give us was a magic `independent=true` switch. Stateless execution reduces one source of ambiguity; it does not manufacture epistemic independence.

The claim that survived review is deliberately narrower: a separate AI review should not be assumed to provide independent scrutiny or improved accuracy merely because it is another model call.

The external literature pushed in the same direction. Zhang and colleagues evaluated five multi-agent-debate methods across nine benchmarks and four foundation models and found that many debate setups failed to outperform strong simpler single-agent baselines despite using more inference compute; heterogeneous model configurations helped several methods, but not universally (Zhang et al., 2025). That does not prove debate is useless. It kills the lazy inference that more agents necessarily buy more assurance.

Other work in our corpus showed different limits: self-review can carry a model's preference for its own output into the review process; critique and generation are not the same capability; judge calls can be unstable; and auditor effectiveness can vary with the failure being audited. At the same time, we found positive cases. Adversarial review can help when it exposes useful evidence the decision maker did not otherwise have. Repeated sampling can reveal variance. Calibrated judges can abstain or escalate rather than bluff through every uncertain case (Jung et al., 2024).

So the useful question changed from **Did we use another reviewer?** to **What did this reviewer add that the existing checks were likely to miss?**

## Artifact count is not failure coverage

This project became extremely good at producing things that look like rigor: review packet, reviewer output, second reviewer output, blind condition, informed condition, different model, fresh session, API run, adjudication. It is a very impressive pile.

Five review artifacts from the same model family are five provenance-distinct observations. They may be useful. They are not automatically five independent confirmations. If three critics repeat the same objection, maybe the objection is robust to sampling; maybe they share a blind spot; maybe the prompt steered them toward the same easy criticism. The count does not settle the interpretation.

That is why later review records preserve model/configuration/session provenance and refuse to call ten role-conditioned outputs from one model `ten independent reviewers`. The paperwork should not be allowed to launder similarity into independence.

## A passing test can still answer the wrong question

I like deterministic tests. They are cheap, repeatable, unpersuadable, and refreshingly uninterested in whether the prose around them sounds confident. JSON parses or it does not; a hash matches the bytes or it does not.

But a test only establishes the property it actually checks.

Yu and colleagues' UTBoost work gives a concrete software example. They examined erroneous SWE-Bench patches that still passed the benchmark's original tests. The tests executed correctly; the problem was that the suite did not fully specify the intended requirement, allowing some bad patches through (Yu et al., 2025).

The same distinction appears outside software. A citation checker can verify that a citation exists without telling you whether the paper supports the sentence. A source hash can tell you which bytes were reviewed without proving we interpreted them fairly. A schema validator can prove that a supported claim points to a reviewed evidence record without deciding whether the evidence is substantively sufficient.

And a manuscript review can correctly identify a writing defect without the subsequent edit fixing the manuscript.

That last one happened to us. Earlier reviewers identified repetitive caveats, formulaic paragraph structures, defensive prose, and a weak ending. We edited in response. Then I read V2 and complained about repetitive AI-written rhythm, overformalized explanation, weak narrative progression, and a weak ending.

The critic had detected the problem. The edit had happened. The defect was still there.

That is the verification lesson I trust more than any grand theory: detecting a problem and checking that the repair actually fixed the artifact are separate jobs.

## Start with the failure, not the prestige of the checker

The project sometimes summarizes its engineering policy as `verification is routing, not a staircase`. I do not mean the literature proved a universal verification architecture. The narrower lesson is that verifier type does not determine verifier validity.

If the risk is malformed JSON, parse the JSON. If the risk is a sentence misrepresenting a paper, compare the sentence with the paper or reviewed representation. If the risk is behavior the current test suite never encoded, rerunning the same suite gives you a stable answer to the wrong question. If the failure is interpretive or architectural, a model critic may be useful, but now the critic has a failure surface of its own.

Wang and colleagues provide one bounded example: in their Chain-of-Models setting, auditor effectiveness varied by failure category, and selecting among auditors using known bias types could outperform the best fixed auditor (Wang et al., 2026). That does not hand us a universal router. It does show that `strongest reviewer` and `best reviewer for this failure` need not be the same idea.

By the end of the weekend we had become stingier about extra model calls. We stopped rerunning critics because a verdict was inconvenient, stopped treating fresh sessions as automatically independent, and stopped adding conditions unless they answered a distinct question. Failed or invalid runs stayed visible. Same-model repetitions were useful for observing variation, not manufacturing consensus.

Before I ask for “another AI review” now, I want to know what failure I am trying to catch, why this reviewer should be able to see it, what it adds beyond existing checks, and what happens when it is uncertain or disagrees. If I cannot answer those, another review may still be useful; I should just call it another observation rather than another line of defense.

---

# 3. Git knew more than the handoff

The cleanest state-management failure in this project did not happen in a benchmark. It happened when we replaced the chat running the project.

I called the handoff **Brain Swap** because apparently `new orchestrator session` was not dramatic enough for me. ADAM 2 opened with:

> **Brain swapped. I checked Git before trusting the handoff, and the handoff was already slightly stale.**

The handoff was not garbage. It described the project, the active research lane, what had been decided, and what was supposed to happen next. It was also already behind reality. Review outputs had landed and the relevant branch had advanced, so the successor session found newer durable state in GitHub and continued from that instead of faithfully replaying yesterday's instructions.

That is a wonderfully boring version of AI memory. No synthetic childhood memories, no consciousness upload; the summary was stale, so check the thing the summary is about.

Then I found the other half of the problem. ADAM 2 had recovered the project state but still did not completely understand the operating arrangement: when it should work directly, when I should run something locally, when Astra was justified, and which things should not be treated as independent evidence simply because another model touched them. I had to restore that context conversationally.

The handoff exposed two different failures at once. Git could answer **What has actually happened?** It could not, by itself, fully answer **What matters for this task right now?** or **How are we supposed to work together?**

Those are different state problems.

## `Context` is doing too much work as a word

AI people use `context` the way normal people use `stuff`: prompt context, long context, retrieved context, memory context, project context, agent context, context engineering. Some distinctions matter; the umbrella word makes them look more interchangeable than they are.

In this project I eventually needed at least three separate questions: what state exists, what state is active for this task, and what happens when active state conflicts. The research gave us empirical reasons not to collapse those questions, while the project gave us embarrassing examples.

Liu and colleagues' *Lost in the Middle* study tested earlier long-context language models and found that performance on several tasks varied depending on where relevant information appeared in the input (Liu et al., 2024). I would not project the exact positional pattern from those models onto every frontier model in 2026, but the underlying warning remains useful: accepting a large amount of input is not the same thing as reliably using every relevant part of it.

A model accepting 100,000 tokens does not mean token 87,432 has been granted a tiny union card and equal voting rights.

Sometimes more context is exactly right because missing information cannot help you. Sometimes you just build a larger haystack around the needle and congratulate yourself on haystack capacity.

NoisyBench pushes the problem further. Lee and colleagues tested reasoning models with irrelevant documents, noisy chat history, and misleading contextual distractors and found material degradation under noise; tool- or agent-style workflows that helped in cleaner settings could also deteriorate as the information environment became messier (Lee et al., 2026). The useful lesson is not a dramatic single percentage from one benchmark condition. It is that plausible irrelevant information can compete with the information you wanted used.

Persistent memory adds another failure. The STALE benchmark created scenarios where newer observations invalidated older information. Evaluated memory systems could retrieve newer evidence and still accept stale premises in downstream reasoning (Chao et al., 2026). That separates **finding the update** from **letting the update win**. Retrieval is not resolution.

## Git was authority for one kind of state, not magical memory

Brain Swap makes this concrete without turning GitHub into a cognitive religion. Git did one job very well: it gave the successor session a durable record of which project artifacts actually existed and which versions were current. That was enough to outrank a stale textual handoff on questions like whether a review had already run, what commit was on the branch, whether a decision changed, and which result was current.

The handoff still served another purpose. It compressed intention, rationale, unresolved questions, and operating guidance into something a new session could absorb without rereading the whole repo. Then I had to supply some operating guidance the handoff had missed.

So the hierarchy was never `Git good, chat bad`. For durable project facts, current records should outrank a stale summary. For operating arrangements, current explicit instructions should outrank old assumptions. For task relevance, neither storage location settles the question by itself.

That is less sexy than `external memory architecture`, which is probably why I trust it more.

## The paper that was already there

V2 tried to make one incident carry far too much drama. A framework-blind discovery run surfaced a software-developer paper by Cui and colleagues. We checked the repository and found that the paper already had a source record.

The fresh discovery condition did not have the full project progression state, so it surfaced a relevant paper that the broader repository already knew about. The source existed, but it had not progressed into the reviewed-evidence path controlling the relevant synthesis.

That is a real workflow miss and also an ordinary one. The useful question is not `how could our glorious memory system forget the paper?` It is whether the project reached a substantive conclusion while relevant known material had not entered the evidence path that conclusion depended on.

The later evidence intake did create real claim pressure, but Cui was one paper inside a broader omitted-literature batch. The wider intake helped sharpen the project's treatment of conditional AI effects, assisted versus later unaided performance, and individual versus higher-level outcomes. The right story is modest: **the file existed; the workflow had not made it matter yet.**

Several failures can therefore look identical from far away. Information can be unavailable, not retrieved, lost across sessions, present but drowned in distractors, stale and unresolved, or sitting in storage without ever entering the decision path. Calling all of that `context failure` is convenient and not very diagnostic.

The practical lesson I took from the state work is neither `use less context` nor `put everything in Git`. It is that persistent work needs an answer to a boring question: which state is allowed to control the next decision? Sometimes the repair is retrieval; sometimes supersession; sometimes trimming distractors; sometimes checking the source instead of trusting the summary; sometimes asking the human because the operating rule was never written down.

And sometimes the answer is simply: **check Git before trusting the handoff.**

---

# 4. `Human + AI` is not a treatment

At some point during the weekend I gave ADAM one of the most important practical constraints in the project:

> **lets make sure we only use astra when we need to (i gotta pay to use it :'( )**

There it is: the cutting edge of human-AI systems research. Money.

Astra could inspect my local checkout, private files, hashes, scripts, credentials, and the mechanical work the chat could not perform. It was also the wrong worker for a bunch of tasks ADAM could do directly, and I was paying for it. So our arrangement changed.

That mundane decision mirrors a larger problem in the literature. `Human + AI` is not one intervention. The human might draft while the AI critiques, the AI might draft while the human approves, a model might route uncertain cases to people, or the system might summarize, highlight, retrieve, predict, coach, automate, or decide. Those arrangements change who has information, who has authority, which errors can propagate, how much inspection burden remains, and what outcome the system is optimizing.

Calling all of that `human + AI` is like evaluating transportation under the treatment **person + vehicle**. Bicycle? Forklift? City bus? Is the person driving or standing in front of it?

The reviewed evidence does not support a simple rule that direct human-AI assistance is always best.

## Helping a human and building the best-performing system are different comparisons

Vaccaro, Almaatouq, and Malone's systematic review and meta-analysis is especially useful because it distinguishes **augmentation** from **synergy**. Augmentation asks whether a human does better with AI than without it. Synergy asks whether the combination beats whichever standalone actor was already better.

Across 106 experiments reported in the literature they reviewed from January 2020 through June 2023, human+AI combinations improved on humans alone on average. Against the better standalone actor, however, the pooled result did not show synergy; the combination underperformed that stronger standalone benchmark on average. Some combinations did achieve synergy, and results varied with task type and the relative capabilities of humans and AI (Vaccaro et al., 2024).

That is awkward if your product strategy is simply **put an AI next to every employee and call the result collaboration**. It is not an argument for AI-only work. If the goal is helping a person perform better, augmentation matters. If the goal is maximum system accuracy, comparison with the better standalone actor matters. If the goal is learning, job quality, speed, risk reduction, or organizational throughput, now you have different objectives again.

The configuration that wins one comparison can lose another.

## A strong component does not guarantee a strong combination

A radiology experiment in our corpus makes that concrete. The AI predictions were more accurate than most participating radiologists, yet simply displaying the AI prediction did not improve average diagnostic quality. Clinical-history information helped, and the paper's estimated decision environment favored conditional assignment among human, AI, and assisted-human configurations for many cases rather than blanket presentation of the AI prediction (Agarwal et al., 2023/2026).

That does not mean `routing solves radiology`. It means a strong component can sit inside a combination that fails to capture its strength.

A fact-checking experiment by Agarwal, Moehring, and Wolitzky points the same way from another direction. Their estimated policy automated confident AI cases and routed uncertain cases to humans; in that setting, direct AI assistance to routed humans added negligible incremental value beyond selective automation (Agarwal et al., 2025/2026). Again, not `never show humans AI predictions`. The point is that **AI-assisted fact checking** would be too coarse a label for the thing being tested.

Direct assistance can also work extremely well. In the *Cybernetic Teammate* field experiment with Procter & Gamble professionals, individuals working with generative AI produced product-innovation solutions whose quality was comparable to two-person human teams without AI in the studied environment, while assistance also affected functional knowledge boundaries (Dell'Acqua et al., 2025). Other studies in the corpus report substantial gains in customer support, writing, and legal tasks.

Then the experienced open-source developer experiment went the other direction. Sixteen experienced developers working on real issues in familiar mature repositories were slower with early-2025 AI tools despite expecting the tools to help (Becker et al., 2025). That does not establish that AI slows developers generally. It does make `AI makes work faster` fail as a portable assumption.

## Sometimes the interface is the experiment

A legal-work study makes the same point without a grand agent architecture. Nielsen and colleagues studied 206 law students using AI-generated highlighting, summaries, and combinations of the two. Highlighting improved performance where summaries alone did not; the combined condition had its own efficiency profile (Nielsen et al., 2024).

Every condition could be summarized lazily as `people used AI for legal work`, and that summary would erase the independent variable. The form of assistance was the point.

The same warning appears in other studies. Guardrailed tutoring and unrestricted GPT did not produce the same later-learning result. Just-in-time feedback is not the same intervention as having a model write the message. Showing a prediction is not the same as delegating a case. Sometimes the interface is not decoration around the treatment; it is part of the treatment.

This is one reason the original framework started bleeding internally. `Choose` was supposed to decide who should do what, while `Collaborate` described joint work. But if direct assistance is only one possible allocation among delegation, routing, automation, critique, and escalation, `Collaborate` is not naturally a mandatory stage after `Choose`. And if the best arrangement changes after measurement, `Choose` is not something you necessarily do once and leave behind.

The underlying question survived even when the box did not: **Who should do this part, under this setup, for the outcome we actually care about?**

Before I accept a claim that `AI improved performance` now, I want the missing nouns: which AI, which people, which task, what the AI actually did, what the human still did, what information each side saw, who had authority, what the comparator was, what outcome moved, and over what horizon.

That can sound like caveat spam if every sentence is followed by a legal disclaimer. The better move is to describe the system accurately once. `Human in the loop` is not a system description; it is a placeholder.

---

# 5. We fired the framework

The original framework lasted about as long as some seasonal retail jobs. Late Friday night, when the project was still small enough to fit in a normal human brain, the answer looked clean:

> **Choose → Ground → Collaborate → Verify → Compound**

It was a good framework in all the ways that make frameworks dangerous: five words, clear order, easy to remember, every box sounding important, and a diagram you could imagine immediately. The underlying intuition was sensible too. Decide where AI belongs, give it the right information, work with it appropriately, check what it does, and preserve what you learn so the next round improves.

I still think all five concerns matter. That is exactly why killing the framework was harder than discovering a typo. The problem was not that the words became stupid; the problem was that the evidence stopped supporting the claim that these five things were peer stages in this order.

By Saturday evening the framework was retired as the project's organizing model. Not renamed, not `v2'd` into six verbs; retired.

## The boxes started stealing each other's jobs

Collaboration was the first obvious fracture. Our evidence review had already pushed us away from treating direct human-AI assistance as something that naturally happens after choosing and grounding. Sometimes the relevant design was delegation, selective automation, routing, critique, escalation, or a configuration where the AI never interacted with the human after initial task definition.

So where did `Choose` end and `Collaborate` begin? Increasingly, the answer looked like **wherever the diagram needed them to**.

State had the same problem. `Ground` sounded like supplying relevant information before work began, but persistent memory, stale assumptions, source updates, supersession, and handoffs happen throughout long-running work. Brain Swap did not fail because we forgot to Ground correctly at step two; project state kept changing after step two because time continued to exist.

`Compound` had absorbed some of that durable-state story, plus learning, feedback, persistence, and whatever else sounded like `make the next round better`. Verification also refused to stay near the end. We were checking sources during intake, review packets before execution, API harnesses before trusting their outputs, migrations before touching canonical data, claims before publication, and prose after editing.

The arrows were becoming decorative.

## Kill criteria stopped us from saving the framework by redefining it

A framework is nearly impossible to falsify if every counterexample earns a more generous definition. `Collaborate includes delegation.` `Ground includes long-term memory.` `Verify includes evaluating deployed outcomes.` `Compound includes whatever we forgot.` Congratulations, the framework now explains the observable universe.

We had written kill criteria earlier, and they forced a different question: at what point are we preserving the labels rather than preserving useful distinctions? The project-side autopsy concluded that we had crossed that point. We then froze the relevant evidence/claim packet and gave a separate critic a chance to disagree without seeing the producer's replacement proposal. The critic did not rescue the sequence either.

Those were not magically independent lines of evidence. They were separate review conditions with recorded provenance. They converged on the same practical decision: the original five peer stages were no longer a defensible top-level organizing model. DEC-0009 records exactly what died: the ontology/sequence claim, not the underlying concerns.

We fired the org chart. The employees stayed.

## Then we nearly invented Framework 2.0 before dinner

Replacement candidates appeared almost immediately. Producer-side synthesis liked something roughly like Allocate / State / Evaluate / Adapt. A blind critic produced another compact organization. Both were plausible. Neither had earned the right to become the new logo.

The disagreement was useful because it suggested we had identified recurring control problems without establishing one uniquely good way to partition them. DEC-0009 therefore did the least satisfying thing a framework project can do: it left the replacement blank.

That restraint mattered later.

Killing a framework after collecting evidence under that framework leaves an obvious loophole. Maybe the framework lost fairly, or maybe it had already shaped what we searched for, which studies became evidence, which gaps looked important, and how the corpus was organized. A critic can only attack the packet it receives; it cannot object to a paper that never entered the packet.

So EXP-0009 attacked two different failure surfaces. One condition asked what structure emerged from the reviewed corpus when the model was not shown our framework, replacement ontology, canonical claims, or framework autopsy. Another started from the research question and searched outward for relevant literature our reviewed corpus might have missed.

The clustering result did not regenerate the five verbs and did not hand us a superior compact replacement. It produced fifteen clusters, cross-cutting relations, forced-fit warnings, and an `ambiguous` judgment about whether one compact ontology was warranted. One blind clustering run is not the True Natural Taxonomy of Human-AI Work. The project kept the ambiguity.

The discovery condition hurt more. It found materially relevant studies outside the reviewed evidence corpus. Priority candidates were checked against primary or first-party artifacts, then moved through a separate evidence-intake lane rather than being promoted from search hit to conclusion. That later intake broadened and sharpened several claims and helped create explicit distinctions between assisted performance and later unaided capability, and between individual/local gains and higher-level outcomes.

The lesson is not `blind search is superior`. We ran one frozen discovery condition. The safer conclusion is that a mature internal corpus can become very good at answering questions about itself while remaining blind to what never entered it.

That is why the framework's death matters less than what came afterward. The project did not replace one diagram with another; it moved from a compact sequence toward several overlapping claims and design questions that could survive without sharing one top-level box.

If I started again, I would still use an early framework. I would treat it as a searchlight rather than a constitution, give it kill criteria, and make sure the evidence can survive the framework that happened to organize its discovery. Most importantly, when the framework loses, I would resist the urge to invent another one before dinner.

---

# 6. Better at what, exactly?

There is a fantastic way to prove an AI deployment worked: measure the thing it improved, stop measuring, and write `productivity` in the slide deck.

I am being unfair, but only slightly.

The literature we reviewed was not measuring one thing called **AI productivity**. Researchers measured completion time, throughput, evaluator-rated quality, correctness, diagnostic quality, assisted practice, later unassisted performance, email time, creative similarity, allocation-policy performance, and other outcomes that can move in different directions.

That sounds like a boring measurement caveat until you find studies where the outcomes actually **do** move in different directions. Then it becomes the plot.

## Better with the tool is not the same as better afterward

Bastani and colleagues' mathematics experiment is one of the cleanest examples. High-school students practiced mathematics under different conditions. Students using an unrestricted GPT-based system performed substantially better during assisted practice, and students using a teacher-designed guardrailed tutor also performed well.

If the evaluation ended there, the headline would be easy: **AI improved student performance.** Then the assistance went away.

On the later unassisted exam, the unrestricted-GPT group performed worse than control. The guardrailed tutor avoided the same penalty, but the study did **not** detect improvement over control on the later unassisted exam (Bastani et al., 2025). Earlier drafts of this manuscript came close to turning `avoided the penalty` into `improved durable learning`. That is exactly the kind of promotion this project is supposed to stop.

So the claim we kept is intentionally plain: better performance while assistance is present does not by itself establish better later unaided performance.

The customer-support evidence prevents an easy anti-AI story. In the Brynjolfsson, Li, and Raymond deployment, workers who had previously used the assistant remained above their pre-AI productivity baseline during assistant outages, which the authors interpreted as suggestive evidence that some useful behaviors may have persisted (Brynjolfsson et al., 2023). It is a different domain and design, which is the point. If you care about what people can do **after** the tool is removed, measure that rather than borrowing the assisted score and hoping it means the same thing.

## An individual win can coexist with a different collective result

Doshi and Hauser found that writers given GPT-generated story ideas produced stories rated more highly on average, while the set of AI-assisted stories also became more similar to one another than human-only stories (Doshi & Hauser, 2024).

I do not need to tell you whether greater similarity is good or bad. Individual quality and collective diversity are simply different measurements. Improving one does not answer the other.

The enterprise Copilot evidence gives us a workplace version. Dillon and colleagues found that users spent less time on email during the later part of the experiment and reduced work outside normal hours, while the study did not detect a broad change in measured task quantity or composition over the horizon they examined (Dillon et al., 2025). The local time saving is real; it does not automatically tell us that the organization reorganized work, increased output, improved coordination, or transformed itself into one of those glowing future-of-work stock photos where everyone has an invisible dashboard.

That became another bounded claim: individual or local gains do not by themselves establish collective or organizational improvement.

## Claims love changing level in the middle of a sentence

Once I started noticing this, a lot of AI discussion became structurally funny. A study measures faster completion on a short task; the summary says **knowledge-worker productivity**; the press release says **the future of work**; the CEO quote says **transformation**; by the time the result reaches LinkedIn, somebody's grandchild has a four-day workweek.

The original experiment may be perfectly good. The claim has simply traveled through several levels of analysis without buying a ticket.

We were guilty of milder versions in our own drafts. `Better with AI` wanted to become `better workflow`. `Less email time` wanted to become `organizational productivity`. `Better practice` wanted to become `learning`. `Higher-rated stories` wanted to become `more creativity`. Every jump sounds plausible because the neighboring concepts are related. Related is not identical.

Dell'Acqua and colleagues' Jagged Frontier work makes another dimension visible: within a related professional workflow, AI could substantially improve performance on tasks inside its capability frontier and hurt performance on tasks outside it (Dell'Acqua et al., 2026). The experienced-developer experiment gives a negative time result in a population that expected the opposite. Otis and colleagues' later entrepreneurship experiment adds another reminder that worker baseline and setting can change who benefits (Otis et al., 2026).

There is no honest one-dimensional axis where all of those line up from `AI bad` to `AI good`.

The broader conclusion is not a shrug. It is that favorable effects should not be assumed to transfer uniformly across tasks, populations, assistance designs, outcomes, comparators, or time horizons.

## Scope does not have to sound terrified

One of the manuscript's recurring style failures was taking a strong result and immediately surrounding it with sandbags until the reader could no longer see it. The research machinery was good at finding ways a sentence could overreach, and the prose reacted by sounding afraid of its own nouns.

The better move is to put the boundary into the result itself. `AI improves learning` is too broad. A paragraph beginning `In one bounded randomized high-school mathematics experiment, under conditions not necessarily representative of...` is accurate and unreadable. The useful sentence is: **In the Bastani mathematics experiment, unrestricted GPT improved assisted practice but the same group did worse than control on the later unassisted exam.**

Now the result is strong and its boundary is visible. You do not need to rebuild the fence after every sentence.

Positive and negative findings deserve the same discipline. The experienced-developer slowdown does not mean AI makes programmers slower. The customer-support gain does not mean AI makes workers more productive in general. The mathematics penalty does not mean AI causes deskilling. The P&G result does not mean one person plus AI replaces teams. The creativity result does not mean AI destroys culture.

Each finding is interesting enough without promoting it.

Before calling an AI result a success now, I want one sentence that survives after every marketing adjective disappears: **For this population, this assistance design changed this outcome relative to this comparator over this time horizon.** Then ask whether that is the outcome the decision actually cares about.

The question sounds childish: **Better at what, exactly?**

We should have asked it earlier.

---

# 7. Did the autopsy earn its keep?

By this point there is an obvious objection to the entire project:

> **John, you have built an absurd amount of machinery to discover that AI works differently on different tasks and that people should check important outputs. Congratulations on inventing management.**

Fair.

One outside review described the danger as **building the Large Hadron Collider to rediscover LinkedIn**. The joke hit because the failure mode is real: methodology can become so elaborate that it stops serving the work and starts serving the methodology.

Did that happen here? In places, yes.

Some controls caught things I would want caught again. Some mostly caught problems created by the controls themselves. Some produced value we can describe but cannot price honestly because we failed to measure the human burden. The best argument for the method is not that every piece earned its keep; it is that the project eventually became willing to remove or reject pieces that did not.

## The cheap boring stuff won

The easiest controls to defend are also the least impressive to demo. A source is not an evidence statement. An evidence statement is not a claim. A claim is not a manuscript sentence. A current artifact is not a superseded artifact. A failed run is not a successful run that merely had an awkward childhood.

Once those distinctions existed, a handful of deterministic checks became cheap and valuable. Broken references could fail CI. A claim marked `supported` could be required to point to qualifying reviewed evidence. Derived indexes could be checked against canonical records. Historical artifacts could remain frozen while current state moved on.

None of those checks decides whether the research is correct. They stop us from becoming mechanically inconsistent with our own stated research state.

That is less glamorous than AI judging AI with an adversarial debate council. It is also the part I would keep without much hesitation.

## The source schema failed before it rewrote the data

We started with one overloaded source `status` field, then realized labels such as `reviewed` and `canonical` were carrying several unrelated meanings. Reviewed for identity? For one evidence extraction? Independently checked? Published? Pinned locally? Current version? Safe to redistribute?

So we designed a cleaner replacement with separate dimensions for review, version, artifact availability, publication, and rights. Very tidy.

Then we tested the proposed migration without actually mutating the canonical corpus. Astra ran a read-only dry run across the live sources, and 49 of 77 still required adjudication. The important part was not the number. The unresolved cases showed that the replacement was still putting facts at the wrong scope: review can attach to a representation or evidence set rather than an abstract source object; a pinned local snapshot can coexist with a mutable upstream object; custody is not availability; publication type and maturity are not one enum; rights depend on the artifact and intended use.

We had replaced one dumb box with five smarter dumb boxes, so we did not migrate. We redesigned again.

That is a failure mode I want a research system to permit: the test breaks the proposed structure before the structure rewrites the data.

## The methodology created its own bugs

EXP-0009 is the best example. The framework-blind stress test produced useful pressure, but preparing it also created a comedy of self-inflicted complexity.

Before the live run we caught that the supposedly blind corpus still exposed project identifiers and interpretive structure. One discovery prompt told the researcher not to infer a hidden framework, which is a pretty efficient way to announce that there is a hidden framework. The original reproducibility receipt depended on mutable Git HEAD, meaning a frozen artifact would fail its own reproduction check after later commits. A validity rule also treated output JSON formatting too much like the scientific result.

Those were not four heroic saves. They were methodology defects caused by building the methodology.

That accounting rule matters. If I build a machine with twelve new failure modes and proudly detect eleven of them, I have not created eleven units of free reliability. I have created maintenance.

## Green does not mean the property was tested

The manuscript was one example. The semantic-ledger implementation later supplied another.

AUTO-0002 initially had green CI, but a fresh takeover audit found two real holes. One allowed an exhausted or failed run to move toward completion without preserving the terminal cause clearly enough. Another exposed that the transaction abstraction was not actually atomic because inner mutators could commit independently, allowing a compound operation to partially persist after failure.

Both defects were fixed and regression-tested. The important part is what the original green state did and did not establish. It proved that the existing checks passed. It did not prove that the two properties we later discovered were missing had somehow been tested by implication.

The same thing happened with prose. Earlier readers detected formulaic writing and a weak ending. Edits were recorded. V2 still had formulaic writing and a weak ending. The review had been useful; the repair had not been verified as a finished artifact.

This is one reason I no longer accept `addressed reviewer feedback` or `CI green` as end states by themselves. The changed thing has to be looked at again as the thing.

## Failed runs stayed failed

Another bit of fussiness I would keep for consequential work is preserving invalid execution. At one point a planned model review exhausted its output budget before producing a valid result. The tempting move was obvious: raise the limit, rerun it, keep the clean answer, forget Attempt #1 ever existed.

Instead the failure remained in the record and a replacement attempt was separately authorized. That sounds like laboratory cosplay until the run itself bears on reliability, retries, cost, or reviewer stability. In those cases silently replacing failure with success rewrites the evidence.

The same principle later became an engineering invariant: `budget_exhausted`, `iteration_exhausted`, `execution_error`, and similar outcomes must not quietly become `complete` because somebody wants a green dashboard.

## The model calls were cheap; the surrounding work was not

EXP-0009 gives the cleanest bounded cost receipt. Two planned API conditions completed with no automatic replacement calls, and using the published pricing captured at the time, the direct API list-price estimate was about **$1.48 total**. The active human command bridge around those live calls was timed at **4.5 seconds**.

If I stopped there, I could advertise a wildly efficient research protocol. That would be bullshit.

We did not prospectively time the human reading and adjudication. We did not have a provider charge for every Astra operation. ChatGPT product/tool usage was not converted into fake API-equivalent dollars. The experiment required setup, corpus construction, debugging, synchronization, interpretation, and later evidence intake. The model call was the cheap part; human attention was largely unmeasured.

So the formal record says **unknown** where it should say unknown.

My rough author estimate for direct model/Astra/run spending across the weekend is under $30. That is useful context and nothing more. It is not the total cost of the project. Human time dominates the side of the ledger we measured badly.

## What earned the burden

I cannot give you a clean ROI calculation for the methodology, and I am not going to invent one. I can tell you what I would keep.

Low-burden controls with clear targets did well: version control, explicit separation between source/evidence/claim/prose, deterministic integrity checks, preserved failure and supersession state, and kill criteria for ideas we were likely to defend too long.

Heavier tools were useful at a few boundaries: framework-blind discovery, reclustering, provenance-rich comparison experiments, and frozen review conditions when selection bias or methodological validity genuinely mattered. They do not need to run on every paragraph.

The suspect category is ceremony that produces artifacts without changing decisions: redundant critics, metadata nobody consumes, confidence scores with no calibration, diagrams that merely rename the current explanation, and controls whose maintenance burden exceeds any plausible failure they catch.

At the beginning I was attracted to maximal inspectability. Now I would ask a different question first: **What failure becomes meaningfully easier to catch or recover from if we add this process, and is the burden proportionate to that failure?**

If the answer is unclear, start smaller.

---

# 8. What I would actually do next time

After all of that, here is the inconvenient conclusion: you probably do **not** need a claim ledger, frozen adversarial packets, source-state assertions, a semantic dependency graph, a controlled API reviewer harness, three layers of provenance, and a repository that can explain why a sentence changed on Saturday at 4:12 p.m.

I needed some of that because the project itself became the specimen. You need enough structure to stop the failure you actually care about, which can be much smaller.

The most useful practical residue is five questions. They are not stages, they are not ordered, and they are not complete. If a reader turns them into **Framework 2: We Promise It Isn't A Framework This Time™**, I have failed to present them clearly enough.

## What arrangement are we actually using?

Do not tell me `human + AI`; tell me what happens. Who starts the task? Who generates the first substantive output? Who has authority to accept it? Who sees the source material? Who handles uncertainty? Does the AI advise, draft, route, automate, critique, summarize, search, or decide? What does the human actually do besides technically remaining `in the loop`, and what plausible alternative are we comparing against?

For many projects, one paragraph is enough:

> Human does X. AI does Y. Uncertain cases go to Z. The alternative we are comparing against is Q.

If you cannot write that paragraph, you probably cannot tell whether a result transfers when the arrangement changes.

## What information is actually controlling this run?

Do not ask only whether the model **has access** to the information. Ask what is current, active, authoritative, and allowed to win. Which source version controls the task? What is merely history? What happens when two instructions disagree? If a decision was superseded, can the old one still leak into the next run? If you resume in another chat tomorrow, what important state survives outside the conversation?

The cheap implementation is boring: keep current requirements, important sources, and consequential decisions in one durable place. Mark replaced things as replaced. For many long-running projects, a normal versioned folder and a current-state note are enough.

## What does each check actually establish?

Start with the failure, not the prestige of the checker. What are you worried will be wrong? Can a deterministic check see it? Does it require comparing an output with a source? Does it require domain judgment? Would another model plausibly see something the first one missed, or are you buying another paragraph of confidence? What happens when the checker is uncertain?

Use the cheapest valid check for the property. Parse syntax with a parser. Test deterministic behavior with tests. Compare source claims with the source. Use human or model judgment where the property genuinely requires judgment. Do not convene a constitutional court to validate JSON.

And after a repair, inspect the repaired artifact rather than merely checking that somebody changed a file.

## What outcome are we calling success?

`Productivity` is not an answer. Faster at what? Better for whom? While AI is present or after it is gone? Individual output or team result? Immediate quality or long-term maintenance? More content or fewer important errors?

A useful sentence to write before deployment is:

> For **this population**, **this setup** should improve **this outcome** relative to **this comparator** over **this time horizon**.

If it sounds embarrassingly narrow, good. You now know what you are actually testing.

## What would make us change the setup or conclusion?

What result would make you stop using the current configuration? What error rate is unacceptable? What review burden would erase the speed gain? What new evidence would force a claim rewrite? What model or tool change would trigger retesting? What would show that the local win did not roll up to the outcome you actually care about?

A decision that cannot lose is not much of a test. Write two or three stop or change conditions before you become emotionally attached to the setup.

## A normal-person example

Suppose you want AI to produce a weekly research brief from a folder of approved reports. You could build an autonomous multi-agent evidence platform with long-term memory, citation verification, a judge ensemble, workflow traces, and a dashboard that looks like NORAD.

Or you could start with this:

**Arrangement:** AI drafts from the approved folder. A human owns final approval. Important claims include the exact source passage or table they rely on.

**State:** the folder has versioned source files and one current requirements document. Replaced sources stay archived but are marked superseded.

**Checks:** links and files must resolve. Quantitative claims are compared with the cited passage or table. The human focuses review on claims that affect the decision instead of rereading every sentence with equal intensity.

**Outcome:** reduce drafting time without increasing unsupported material claims. If analyst learning also matters, measure that separately; drafting speed will not answer it.

**Change condition:** if verification time erases most of the drafting gain, unsupported material claims become unacceptable, or a simpler workflow performs just as well, change the arrangement.

You can run that with a shared folder, a document template, and a checklist. The point is not to copy this repo; the point is to expose enough hidden assumptions that the workflow can lose.

## Start with four boring artifacts, not an agent framework

If I had one afternoon and wanted to make a serious AI-assisted project less fragile, I would start with a current-state file, a small decision log, a versioned source/artifact folder, and a checklist of the few failures that matter enough to check. Then I would let the workflow earn additional machinery by failing.

This is almost the opposite of how AI Work Autopsy grew, which is another reason I trust the recommendation.

Prompting still matters. A bad prompt can ruin a task and a good prompt can materially improve it. But the best prompt in the world cannot make a stale requirement current, make an unreviewed source reviewed, make a weak test cover behavior it never encoded, make individual speed equal organizational output, make another model call independent, or recover a decision that existed only in a dead chat unless the relevant information is supplied again.

So yes, prompt engineer.

Then keep going. The work did.

If you keep only five questions from this project, keep these:

> **What setup are we actually using?**  
> **What information is actually in control?**  
> **What can the checks actually establish?**  
> **What outcome actually got better?**  
> **What would make us change our mind?**

No arrows. No maturity ladder. No certification by Thursday.

---

# 9. So what the hell did we learn?

At the beginning of this report I asked ADAM what had happened, what we had done, what we had learned, what we had changed, what was left, and what came next. I asked because, after one ridiculous weekend of research, code, papers, reviewer experiments, source audits, failed runs, framework surgery, local tools, API calls, and GitHub archaeology, the person steering the project could no longer summarize the project without help from the project.

That was funny. It was also the manuscript problem in miniature.

We had built a system that was increasingly good at preserving **why** things changed and increasingly bad at telling a normal person **what the fuck the changes added up to**.

Here is the answer I wish the first manuscript had given me.

I started with a practical question about doing serious work with AI once the task becomes bigger than one prompt. We came up with a neat five-stage framework. Then the conversation accumulated enough research and state that ChatGPT began building a repository around itself: sources, evidence records, claims, decisions, reviews, experiments, tests, failures, and handoffs.

That system became inspectable enough to challenge the framework that helped create it. The framework failed. We attacked the evidence selection too, found relevant material outside the reviewed corpus, expanded the research, changed the claims, and eventually wrote a manuscript that described the resulting formal machinery as though I had consciously executed it from the beginning.

I read that manuscript and said, essentially:

> **I did not do this. I talked to you and you worked your way through it.**

So the autopsy acquired another body: the book itself.

The human and AI contributions were neither cleanly separable nor interchangeable. I supplied the original goal, outside sources, constraints, taste, weird questions, local execution when needed, and many of the moments where something simply smelled wrong. ADAM did most of the project-level decomposition, sequencing, formalization, GitHub work, experiment design, and adjudication. Astra/Codex handled bounded local work. Deep Research and reviewer configurations supplied other bounded observations. Git preserved enough durable state for the work to survive giant chat transitions and for failures or superseded decisions to remain challengeable later.

That operating arrangement emerged. We did not design it whole in advance.

The research itself taught us several things I now refuse to collapse together.

**More AI is not automatically a better configuration.** `Human + AI` hides the arrangement. Direct assistance can be excellent, useless, or worse than another allocation depending on the task and setup. The form of assistance can matter as much as the fact that AI is present.

**More information is not automatically better state.** Information can exist, be retrieved, and still fail to control the answer. Distractors, stale premises, unresolved conflicts, and workflow gaps are different failures. Persistent work needs a way to decide what information is current and authoritative for the decision in front of it.

**More review is not automatically more assurance.** Another model call is another observation, not automatically another independent line of defense. Human reviewers, AI reviewers, and deterministic tests are checker categories, not validity guarantees. A check earns its place by seeing the failure we care about.

**Better output is not automatically the outcome we meant.** Assisted performance is not later unaided capability. Individual gain is not organizational gain. Faster does not automatically mean more productive. A favorable metric can be completely real and still answer the wrong question.

And **AI effects do not travel for free**. Task, population, assistance design, comparator, outcome, and horizon can change the result. We found substantial positive effects and meaningful negative or null effects. The honest conclusion is not `AI works` or `AI does not work`; it is that a deployment is a configuration to be tested rather than a universal treatment to be assumed.

That is not `it depends` as an intellectual escape hatch. It depends on things we can often name, observe, and change.

The biggest change in my own thinking is that I no longer think the prompt is the right unit for understanding serious AI-assisted work. Prompt quality matters, but the failure may live elsewhere: the wrong worker got the task, the right source never entered the synthesis, a stale decision outranked the current one, a reviewer repeated the producer's blind spot, a test checked the wrong property, the metric measured the wrong level, an edit responded to criticism without fixing the artifact.

For work that persists, I care more about the decision path: which arrangement acted, which state controlled it, what checks constrained it, what outcome was measured, and what could force the decision to change.

If I started again, I would build less at the beginning. I would begin with a durable current-state note, a small decision log, versioned important artifacts, and a few checks tied to actual failure modes. I would make human/AI/tool roles explicit early. I would treat the first framework as temporary scaffolding and write its kill conditions before becoming attached to it. I would use critics when they have a job, not because another reviewer looks rigorous. I would measure human review and maintenance time before telling myself the automation is cheap.

And I would make one person actually read the whole manuscript as a normal reader sooner.

That last one sounds obvious because it is. The system was excellent at reviewing parts of itself. It still needed a human to say the whole thing was boring and wrong in a more basic way.

There is plenty left unresolved. We still do not know how to prospectively choose the best human-AI configuration across open-ended tasks. We do not have a general measure of marginal reviewer value across realistic professional artifacts. We do not know the right amount of durable external state for every kind of work. We need more long-horizon evidence about unaided human capability, organizational redesign, collective outcomes, and the review bottleneck created when AI can generate far more than humans can inspect.

We also did not prove that this methodology has positive net ROI. A real conclusion should make the unknowns smaller and sharper, not pretend they disappeared.

The thing I am keeping is not the original framework. It is a set of distinctions and a habit of making important decisions capable of losing.

Another model call is not automatically another defense. Having information is not the same as using the right information. `Human + AI` is not one treatment. A passing check is not a universal certificate. Better with the tool is not the same measurement as better after it is gone. A local win is not automatically an organizational win.

Underneath all of that is the practitioner conclusion I care about most:

> **If a decision matters, make it possible for reality to change it.**

The circularity never went away. AI helped research AI-assisted work, build the infrastructure that audited the research, design experiments challenging the claims, and write the manuscripts. Then the human rejected one of those manuscripts, and AI helped reconstruct the interaction that the AI-written manuscript had misrepresented.

I cannot make that circularity disappear with a disclosure paragraph. I can keep the tail visible.

That is what the repository is for: not proof, receipts. You can follow claims to evidence, evidence to reviewed source representations, current decisions to superseded ones, successful runs to failures, and this manuscript back to the drafts that did not work. You can decide whether V3 actually fixed what I complained about or merely wrote a more charming explanation of the same defect.

Please do that last one. We have learned not to trust the phrase **addressed reviewer feedback**.

So what the hell did we do?

We started talking about how to work with AI. The conversation grew a research system around itself. The system became structured enough to attack its own framework, evidence selection, review methods, state model, costs, software assumptions, and eventually its own explanation of what had happened.

What survived was not a recipe for maximum AI. It was a better way to ask what the AI, the human, the information, the checks, and the measurement are actually doing in the work.

That is less neat than the diagram we started with.

Good.

The diagram was the first thing the autopsy killed.

---

# References

Agarwal, N., Moehring, A., Rajpurkar, P., & Salz, T. (2023; revised 2026). **Combining Human Expertise with Artificial Intelligence: Experimental Evidence from Radiology.** NBER Working Paper 31422. DOI: 10.3386/w31422.

Agarwal, N., Moehring, A., & Wolitzky, A. (2025; revised 2026). **Designing Human-AI Collaboration: A Sufficient-Statistic Approach.** NBER Working Paper 33949. DOI: 10.3386/w33949.

Bastani, H., Bastani, O., Sungu, A., Ge, H., Kabakcı, Ö., & Mariman, R. (2025). **Generative AI without guardrails can harm learning: Evidence from high school mathematics.** *Proceedings of the National Academy of Sciences*, 122(26). DOI: 10.1073/pnas.2422633122.

Becker, J., Rush, N., Barnes, B., & Rein, D. (2025). **Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity.** METR.

Brynjolfsson, E., Li, D., & Raymond, L. R. (2023). **Generative AI at Work.** NBER Working Paper 31161. DOI: 10.3386/w31161.

Chao, H., Bai, Y., Sheng, R., Li, T., & Sun, Y. (2026). **STALE: Can LLM Agents Know When Their Memories Are No Longer Valid?** arXiv:2605.06527.

Cui, K. Z., Demirer, M., Jaffe, S., Musolff, L., Peng, S., & Salz, T. (2026). **The Effects of Generative AI on High-Skilled Work: Evidence from Three Field Experiments with Software Developers.** *Management Science*. DOI: 10.1287/mnsc.2025.00535.

Dell'Acqua, F., Ayoubi, C., Lifshitz, H., Sadun, R., Mollick, E., Mollick, L., Han, Y., Goldman, J., Nair, H., Taub, S., & Lakhani, K. R. (2025). **The Cybernetic Teammate: A Field Experiment on Generative AI Reshaping Teamwork and Expertise.** NBER Working Paper 33641. DOI: 10.3386/w33641.

Dell'Acqua, F., McFowland III, E., Mollick, E., Lifshitz, H., Kellogg, K. C., Rajendran, S., Krayer, L., Candelon, F., & Lakhani, K. R. (2026). **Navigating the Jagged Technological Frontier: Field Experimental Evidence of the Effects of Artificial Intelligence on Knowledge Worker Productivity and Quality.** *Organization Science*. DOI: 10.1287/orsc.2025.21838.

Dillon, E. W., Jaffe, S., Immorlica, N., & Stanton, C. T. (2025). **Shifting Work Patterns with Generative AI.** NBER Working Paper 33795. DOI: 10.3386/w33795.

Doshi, A. R., & Hauser, O. P. (2024). **Generative AI enhances individual creativity but reduces the collective diversity of novel content.** *Science Advances*, 10(28), eadn5290. DOI: 10.1126/sciadv.adn5290.

Jung, J., Brahman, F., & Choi, Y. (2024). **Trust or Escalate: LLM Judges with Provable Guarantees for Human Agreement.** arXiv:2407.18370.

Lee, S., Jo, Y., Seo, M., Lee, M., & Seo, M. (2026). **Lost in the Noise: How Reasoning Models Fail with Contextual Distractors.** arXiv:2601.07226.

Liu, N. F., Lin, K., Hewitt, J., Paranjape, A., Bevilacqua, M., Petroni, F., & Liang, P. (2024). **Lost in the Middle: How Language Models Use Long Contexts.** *Transactions of the Association for Computational Linguistics*. DOI: 10.1162/tacl_a_00638.

Nielsen, A., Skylaki, S., Norkute, M., & Stremitzer, A. (2024). **Building a Better Lawyer: Experimental Evidence That Artificial Intelligence Can Increase Legal Work Efficiency.** *Journal of Empirical Legal Studies*, 21(4), 979–1022. DOI: 10.1111/jels.12396.

Otis, N. G., Clarke, R., Delecourt, S., Holtz, D., & Koning, R. (2026). **The Uneven Impact of Generative Artificial Intelligence on Entrepreneurial Performance: Evidence from a Field Experiment in Kenya.** *Management Science*. DOI: 10.1287/mnsc.2024.06909.

Vaccaro, M., Almaatouq, A., & Malone, T. (2024). **When combinations of humans and AI are useful: A systematic review and meta-analysis.** *Nature Human Behaviour*, 8, 2293–2303. DOI: 10.1038/s41562-024-02024-1.

Wang, Q., Lou, Z., Tang, Z., Chen, N., & He, B. (2026). **Chain-of-Models: Cross-Model Auditing for Bias-Robust LLM Judges.** arXiv:2607.28636.

Yu, B., Zhu, Y., He, P., & Kang, D. (2025). **UTBoost: Rigorous Evaluation of Coding Agents on SWE-Bench.** *Proceedings of ACL 2025*. DOI: 10.18653/v1/2025.acl-long.189.

Zhang, H., Cui, Z., Chen, J., Wang, X., Zhang, Q., Wang, Z., Wu, D., & Hu, S. (2025). **Stop Overvaluing Multi-Agent Debate—We Must Rethink Evaluation and Embrace Model Heterogeneity.** arXiv:2502.08788. DOI: 10.48550/arXiv.2502.08788.

## Project records

The manuscript also relies on the AI Work Autopsy repository as case evidence about this project. The most relevant audit trail includes the claim and evidence ledgers under `research/`, framework retirement decision `DEC-0009`, controlled-review decision `DEC-0010`, experiments `EXP-0008` and `EXP-0009`, manuscript review records including `REV-0019` through `REV-0022`, the AUTO-0002 semantic-ledger result, and the orchestrator reconstruction audits under `research/audits/`.

The private ADAM 1 and ADAM 2 conversation exports are used for process reconstruction. ADAM 1's export has known ordering problems, so dialogue chronology is corroborated against repository events rather than inferred from raw adjacency alone.