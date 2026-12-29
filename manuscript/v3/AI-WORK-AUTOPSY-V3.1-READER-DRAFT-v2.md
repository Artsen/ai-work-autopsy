# AI Work Autopsy

## A weekend of researching AI-assisted work with AI, and what survived when the project started checking itself

### Okay, what the hell did we just do?

Late in the weekend, after we had built enough research machinery to make a small compliance department feel underdressed, I asked ChatGPT a very simple question:

> **what has happened, what did we do, what did we learn, what did we change, what is left, and what is next**

That was not me being philosophical. I genuinely wanted to know. By then the project had a GitHub repository full of papers, evidence records, claims, decisions, experiments, adversarial reviews, failed runs, and automated checks that reran whenever important project files changed. We had killed the framework the project started with, built a controlled reviewer harness, attacked our own evidence selection, handed the work between giant ChatGPT sessions, and somehow reached the point where a conversation about using AI had its own software-style validation pipeline.

The human steering it was asking the AI to explain what the fuck we had learned. That is the best place to begin, because the first two versions of this book managed to hide the most interesting part behind the machinery. They made it sound as if I had designed a formal research protocol, executed it carefully, and documented the result. I had not. I had chatted with ChatGPT until the conversation grew a research system around itself.

A couple of days before that late-weekend question, I had started with something much less serious:

> **if i were to write a book about AI useage based on how you and i work together what would it be about?**

ChatGPT gave me a pretty good answer, which turned out to be the first problem. It said the interesting thing was not prompt tricks but the larger system around the prompt: context, evidence, iteration, tools, constraints, memory, multiple perspectives, and human judgment. It proposed pillars. It proposed a maturity model. It proposed a title like *Beyond Prompting*. I could already see the PDF.

There is a whole genre of AI advice where somebody uses the tool constantly, becomes unusually good at making it do what they want, and eventually decides that personal compatibility with a stochastic software product has qualified them to name a methodology. I was standing suspiciously close to that genre myself, so my next response was:

> **fair, its very possible my own useage of AI is fucked and should improve**

That sentence changed the project. I did not want a book explaining why my habits were secretly brilliant. I wanted to know which parts of them survived contact with outside evidence. I wanted to know what researchers had already learned, which things I was overconfident about, which apparently sophisticated practices were ordinary advice with a better haircut, and whether we were about to spend a weekend rediscovering `give the model context` and acting like we had split the atom.

The question changed from *Here is how I use AI well* into something nastier: *I use AI constantly. I think I have gotten pretty good at it. Which parts of what I am doing are actually any good?* That gave us permission to use my workflow as a specimen instead of a success story. If something I liked turned out to be dumb, good. If a technique worked only under narrow conditions, that was more useful than another universal rule. If somebody else had already solved a problem we were congratulating ourselves for noticing, I wanted that in the record too.

The first research pass immediately made the original answer worse in the useful way. Some broad intuitions held up: task choice mattered, real evidence mattered, verification mattered, iteration mattered. But the studies also started throwing rocks at the easy story. AI could produce large gains on one task and a loss on an adjacent one. Experienced developers could expect and perceive a speedup while objective timing showed a slowdown. Large context windows did not guarantee reliable use of everything inside them. And the deeper we looked, the less convincing `human + AI` became as a description of one stable way of working.

So we revised the answer. That is where the five verbs came from:

> **Choose → Ground → Collaborate → Verify → Compound**

The framework was not the naive answer we started with. It felt like the **fixed** answer. `Choose` captured the evidence that AI performance was uneven and that deciding where the model belonged mattered. `Ground` captured the need for real information without pretending an enormous context window made information selection disappear. `Collaborate` matched the way I actually worked with these systems: iterative back-and-forth rather than one-shot prompting. `Verify` became more important as the research separated polished output from reliable output. `Compound` captured the long-project problem we kept running into: stop relearning the same context, decisions, corrections, and failures every Tuesday.

Five words and one arrow chain. It was annoyingly good, so we built a repository around it.

### The conversation grew an exoskeleton

The private GitHub repo began as a second brain. The ChatGPT Project could hold conversations and a curated set of documents, but the work was already threatening to become larger than any one chat could reliably carry. I wanted a place to version the manuscript, preserve sources and decisions, keep important quotes somewhere durable, and eventually make enough of the process public that a reader could inspect how the thing had been made.

I was unusually enthusiastic about that last part because I did not want the final disclosure to be `AI was used in the preparation of this document`, which tells you almost nothing. I wanted somebody to be able to inspect the commits, rejected ideas, reviews, sources, experiments, changes of mind, and places where either the AI or I had confidently done something stupid. The book could tell you what survived; the repo could show you the bodies.

That publication goal changed the project surprisingly early. If the repository might eventually become public, failures became worth preserving. A rejected idea was not clutter if it later explained why the surviving version looked the way it did. Source identity mattered because a reader should be able to tell what we had actually inspected rather than accepting a citation-shaped gesture toward authority. A decision record became useful not because decision records are inherently holy, but because we kept changing our minds and needed to know why.

I also gave the project a tonal reference that had very little to do with modern AI publishing. I grew up liking old hacker and phreak zines: ugly text files, bad ASCII art, juvenile jokes, and articles that nevertheless respected the reader enough to show the mechanism. That was closer to what I wanted than a corporate whitepaper: technical when precision matters, informal when it does not, skeptical of bullshit, willing to implicate itself, and useful enough that somebody else can open the hood.

The repository grew fast. Sources became separate from the evidence we extracted from them. Evidence became separate from the larger claims we were willing to make. Consequential decisions got their own records. Failed or superseded paths increasingly stayed visible instead of disappearing into chat history. I remember telling ADAM that I particularly liked the decision system and just hoped we actually used it.

We did, far more than I expected. Within the same weekend those records helped us stop a bad source migration, narrow overconfident claims, kill a fake confidence scale, preserve invalid runs, question whether another AI reviewer was actually adding a new line of defense, and eventually retire the five-verb framework itself. The framework was not a cynical branding exercise; it was our best answer after the first round of evidence.

**We killed the answer we already thought we had fixed.**

### I was not sitting there operating a research protocol

If you read the finished repository without the conversations that produced it, you can get a very flattering and very wrong impression of me. The repo contains claim ledgers, decision records, frozen review packets, experiment manifests, source-state audits, exact software checks, and enough formal vocabulary to make it look as if I sat down Friday night and said:

> First, I shall freeze a bounded research question and define its falsification conditions.

I did not. I chatted with ChatGPT. I would ask what we should do next, throw it a paper, say something smelled wrong, ask whether we were rebuilding shit somebody else had already made, complain about paying Astra to do work ChatGPT could do itself, paste back the result of a local command, or simply say some variation of **take the wheel**.

Then the ChatGPT session would disappear into tools for a while. It might inspect GitHub, compare current state with a handoff, edit files, open or merge work, design a test, check whether a claim actually had the support we thought it did, or stop because the next step required my local machine. When local work was needed, it gave me a bounded command or a prompt for Codex/Astra. I ran it and brought back the receipt. The orchestrator then decided what that result changed.

I eventually named the giant project-level ChatGPT conversations **ADAM 1**, **ADAM 2**, and **ADAM 3** because we needed a way to distinguish them. ADAM is not a fictional scientist I role-played with; it is just the label for the orchestrator chats.

The pronouns need a disclosure of their own. **I** means me when the observation, mistake, preference, or decision was mine. **ADAM** means the orchestrator when an action is attributable to that session. **We** is the irritating middle category where the result genuinely emerged from the interaction: I noticed or constrained something; ADAM decomposed it into work; a local tool or another model may have executed a bounded piece; the result returned; and then one of us decided what changed.

That distinction matters because `AI helped` is nowhere near precise enough to describe what happened. I was not merely clicking Approve, but I also was not authoring the formal method line by line. A lot of my highest-impact contributions were sparse interruptions: `this seems wrong`, `are we rebuilding shit somebody already made?`, `why are we paying for this?`, `what the fuck did we actually learn?`

ADAM did much of the decomposition, sequencing, formalization, GitHub state management, and experiment design that followed those interventions. That arrangement worked surprisingly well, and it failed in exactly the places this book eventually had to confront. A paper could exist in the repository without entering the synthesis that needed it. A handoff could be accurate yesterday and stale today. A second model call could look like independent scrutiny without adding a different failure detector. An automated test could pass while the property we cared about had never been tested. A reviewer could correctly identify a writing problem, an edit could be made, and the finished book could still have the same problem.

The first two manuscripts were the most personal example. They described the formal machinery accurately enough while telling the lived process wrong. They made the repository look like the protocol I had consciously followed rather than the structure that had emerged around the conversation. I read V2 and rejected the premise, not the punctuation. That forced us back into the full chat exports and Git history you are reading about now.

### What this report can actually claim

There are two kinds of evidence in the chapters that follow. The external studies support bounded claims about human-AI configuration, information use, verification, learning, productivity, and outcomes. The repository and conversation history are case evidence about **this project**. Something weird happening between me and ADAM can illustrate a problem; it does not become a universal law because it happened to be funny and on-theme.

When the repo says an evidence record was `reviewed`, that means it passed the project's bounded review process for the particular source representation we inspected. It does not mean the source is universally true, independently replicated, or magically settled. `Supported` means the current evidence warrants a bounded claim as written; it does not mean we discovered a high-confidence law of nature.

There is also an obvious circularity problem that never goes away. AI helped research a report about working with AI. AI helped design checks used to challenge that research. AI helped write code that preserved those checks. AI reviewed prose about the process. Then I rejected an AI-written manuscript for misrepresenting the AI-assisted process, and AI helped reconstruct the conversations needed to fix it.

I do not have a disclosure paragraph that pulls the tail back out of the snake's mouth. We are consuming our own tail. The best thing I can offer instead is the body: the repository is not proof that the conclusions are right, and provenance is not truth, but it gives you somewhere to push when a sentence sounds too neat.

The rest of this book is my attempt to answer the question I asked ADAM late in the weekend: **what happened, what did we actually learn, what changed because of it, and what would I do differently now?**

---

# 1. The turn was bigger than the message

The first mistake I could make in explaining this project is to show you one of my prompts and one of ADAM's answers and call that the unit of work. That is how chat looks on screen; it is not how this project actually moved.

A lot of the time I would type something offensively small like:

> **Okay my dude, take a wheel**

and then nothing visible would happen for a while. Behind the answer box, the orchestrator might inspect GitHub, check issues, compare current state with a handoff, edit files, open or merge work, decide what dependency came next, and only then return with a response explaining what it had already done.

In that particular episode, ADAM finished a prior-art lane, merged the relevant pull request, closed its issue, opened the next source-state branch, revised a candidate decision, stopped before changing the real evidence collection, and handed me the next bounded local task. My visible contribution to that interval was twenty-six characters of management wisdom.

That sounds like a wonderful advertisement for autonomous agents until you look at the turns before and after it. ADAM knew what kind of work it was allowed to do because I had already spent the project throwing constraints at it, and I would sometimes reject the result after the machinery had done exactly what it was told.

## The finished repository makes the human look much more methodical

A decision record has context, alternatives, evidence, caveats, reconsideration triggers, and review provenance. An experiment has a question, controls, validity rules, success conditions, kill conditions, and a run receipt. Once those artifacts exist, it is easy to read history backward and imagine somebody conceived the whole apparatus in that language.

Usually I did not. My side of the interaction was more like `this seems wrong`, `are we rebuilding shit somebody already made?`, `why are we paying for this?`, `what the fuck did we actually learn?`, or `I didn't do any of that; I chatted with you and you worked your way through it`. Those are not formal methods. They are requests, constraints, corrections, misunderstandings, and boundary detections. Some were good, some were late, and some were wrong.

What surprised me after reading the full exports was how often one short intervention changed what the orchestrator thought the next problem was.

One of the clearest examples came from our early adversarial-review work. We were comparing supposedly blind and informed AI reviews by copying frozen packets into fresh ChatGPT windows. I eventually asked whether that was actually controlled enough. A fresh product window still has application-level state and behavior we cannot reconstruct from a pasted packet alone, so I suggested moving the experiment into the API. Then I added the more important constraint: before declaring the API more scientific, shouldn't we test what that change actually buys us?

ADAM turned that complaint into a calibration experiment. The eventual harness froze the packet, recorded the exact context we supplied and model configuration, preserved raw attempts, and separated execution control from the much stronger claim that the reviewers had become independent in the way we actually cared about: likely to bring different reasons, evidence, or failure detection. In plain English, the API let us know much more precisely what **we** put into the reviewer. It did not prove that the reviewer suddenly had different blind spots.

I did not sit down and specify all those steps. I pointed at a control problem and the orchestrator decomposed it.

The prior-art audit began similarly. We had become very good at building machinery around sources, provenance, reviews, and claims, and I finally asked the engineering question that should usually come before more architecture: **has somebody already built this shit?** That became a bounded search across provenance standards, tracing systems, evaluation tooling, reproducibility practices, and adjacent research infrastructure. Again, a casual human question changed the next branch because the orchestrator could turn it into smaller tasks.

## Short prompts were not small tasks

The ADAM 2 export is sequential enough to quantify the shape of this without pretending word count equals intellectual contribution. Across 32 human-to-ADAM turn pairs, the median human turn was 58 words and the median visible ADAM response was 757 words. Twelve of the 32 human turns were 25 words or fewer; several were things like `Great! Now what?`, `Sounds good, please continue`, `nice lets keep going!`, and `Okay my dude, take a wheel`.

A coarse exploratory coding put 13 of those 32 human turns in `returning a local/execution receipt` and seven in `continue/delegate/approve`. That does not mean the human did some calculable minority of the thinking. The rare correction turns were often more consequential than the common transport turns, and token share is a terrible proxy for who changed the branch.

The useful observation is that the visible human message was often a steering or transport interface to a much larger work interval. A better attribution asks four separate questions: who noticed or introduced the problem, who decomposed it into executable pieces, who executed each piece, and who decided what the result changed?

Those answers often belonged to different actors. I might notice that reviewer context was uncontrolled. ADAM might design the experiment. A local worker might execute the harness. I might return the receipt. ADAM might decide what the result changed. I could then keep going, redirect, or tell it the whole interpretation still felt wrong.

Calling all of that `the AI did it` is too crude; calling it `human supervised AI` is not much better. The work moved between actors.

## Sometimes my highest-value contribution was being annoying

The API-harness debugging episode is the purest example. We wanted to validate the controlled-review harness, but the API kept throwing bare 400 errors. ADAM isolated SDK behavior, endpoint behavior, model IDs, request shapes, service tiers, environment variables, project routing, raw HTTPS, and other increasingly credible suspects. Local tooling built diagnostics; I ran them; we generated a respectable little pile of failure receipts.

Then I wrote:

> **so embarrassingly, it was me that fucked the pooch, i couldnt paste my api key with ctrl+v so i tried right click instead lol**

I had entered the key wrong.

There are two dumb morals available here: `humans are the weak link`, or `the methodology worked because it eventually found the human error`. Neither is earned. The useful lesson is smaller. The workflow had to survive an ordinary operator mistake, and once the cause was known we had to separate diagnostics that remained useful controls from hypotheses that turned out not to explain the failure.

That distinction later mattered in less funny places. A review can correctly identify a manuscript defect without the edit fixing it. A paper can exist in the repository without being active in the synthesis that needs it. A handoff can summarize yesterday accurately and still be stale today. A test can pass while testing the wrong property. `Something happened` and `the thing we needed happened` are different statements.

## The human could reject the decomposition too

The loop did not run only one direction. ADAM would sometimes build a beautiful formal object and I would respond, approximately, **what the fuck are you talking about?** Late in the weekend I asked it to explain what had happened, what we had learned, what had changed, what was left, and what came next because the repository had become more legible to a validator than the investigation had become to me.

Auditability and intelligibility are different properties. The first two manuscripts proved that more clearly than I would have liked.

The biggest correction came when V2 described the formal protocol as though I had consciously executed it. I rejected the premise, not the punctuation. That forced us back into the raw interaction and Git history. Human oversight in this project therefore often looked less like approving every step and more like periodically saying: **No. That is not what happened. That is not what I meant. That is not worth the cost. That is not understandable. That is not actually fixed.**

Sparse oversight can miss things. Ours did. It is still a more accurate description than pretending I was the meticulous protocol operator the repository makes me look like.

So who broke down the task? Usually ADAM broke the work into formal substeps, but its decomposition was repeatedly redirected by constraints, corrections, and failure detections from me. The observed loop was roughly: I notice, want, reject, constrain, misunderstand, or return something; ADAM checks project state and turns that signal into the next operational problem; it works directly or routes a bounded task; I return local receipts where needed; ADAM decides what the result changes; Git preserves accepted, failed, or superseded state; I steer again.

I am not putting arrows around that and selling **The Recursive Eightfold Human-Agent Productivity Helix**. It is a description of this case, not a universal framework. What I would carry forward is much smaller: make explicit who decides the next problem, who can execute it, what state must survive after the turn, and who decides what the result means. Once work spans many decisions and tool intervals, the prompt is no longer the whole unit of analysis. Sometimes the meaningful unit is the decision that survived three prompts, two model instances, one local run, a failed test, and a Git commit; sometimes it is twenty-six characters: **Okay my dude, take a wheel.**

---

# 2. Another AI is not another line of defense

The first time we tried to make the project more trustworthy, we did the obvious thing: we asked another AI to review it. If one model can make a mistake, have a second model check the first one. Use a fresh chat if you are feeling rigorous; use a different model if you are feeling fancy; put three agents in a room and call it a council if you have recently discovered arrows in PowerPoint.

The problem is not that extra reviews never help. The problem is that the existence of another model call tells you almost nothing by itself about what **new kinds of failure** the review can catch. That distinction became personal quickly because our own research process was using AI critics to review AI-produced claims about AI-assisted work.

## A cleaner execution environment did not create independence

Our early adversarial-review process was manual. We froze a claim packet, opened a fresh ChatGPT window, pasted the packet in, collected the critique, and compared it with other reviews. That was useful as a first pass. A fresh window at least stopped the critic from inheriting the visible conversation that had produced the claim.

Then came the API objection from Chapter 1. Moving the experiment into the API improved our control over what we supplied: the prompt, packet, model, reasoning settings, retries, persistence, and raw output could all be recorded. We could repeat a condition without pretending one answer represented the entire model configuration.

What the API did **not** provide was an `independent=true` switch. Different calls can still share training influences, model-family tendencies, prompt-induced biases, and the same easiest-to-notice criticisms. A cleaner execution environment makes provenance clearer; it does not automatically create a reviewer with a genuinely different failure surface.

That became one of the project's current claims: **a separate AI review should not be assumed to provide independent scrutiny or improved accuracy merely because it is another model call.** The claim does not say second reviews are useless. It says artifact count and failure coverage are different things.

## More agents can still buy very little

Zhang and colleagues evaluated five representative multi-agent-debate methods across nine benchmarks and four foundation models. Many of those debate methods failed to outperform strong simpler single-agent baselines despite using more agents and more inference-time computation; heterogeneous model configurations helped some setups but not all (Zhang et al., 2025).

That does not prove debate is bad. It kills the lazy inference that **more agents must mean more assurance**.

Self-review has its own problem. Xu and colleagues tested self-evaluation and self-refinement across six model families and found that models systematically favored their own generations; iterative refinement could improve some surface qualities while amplifying self-bias rather than improving the intended task metric (Xu et al., 2024). That does not make self-review useless, but it gives us a concrete reason not to treat `the model checked its own answer` as equivalent to an outside challenge.

Cross-model review is not automatically simple either. Wang and colleagues found that auditor effectiveness varied by the failure category being audited; no single auditor dominated across the tested bias types, and a selector calibrated to the known failure type outperformed the strongest fixed auditor in their setting (Wang et al., 2026). The practical question therefore changed from *Did we use another reviewer?* to *What did this reviewer add that the existing checks were likely to miss?*

That is a harder question, which is probably why people prefer the first one.

## A test can be perfectly objective and still be incomplete

I like exact software tests because they are cheap, repeatable, and refreshingly uninterested in whether the prose around them sounds confident. JSON either parses or it does not. A hash either matches the bytes or it does not. A unit test either sees the behavior it was written to see or it does not.

The catch is in that last sentence.

UTBoost audited the executable tests used by SWE-Bench and found 345 erroneous patches that had been incorrectly accepted by the original benchmark tests across 36 task instances (Yu et al., 2025). The tests were not hallucinating. They executed exactly as written. The problem was that the original tests did not fully specify the intended behavior, so bad patches could fit through the uncovered space.

This matters far beyond software. A citation checker can verify that a citation exists without telling you whether the paper supports the sentence. A source hash can prove which bytes were reviewed without proving we interpreted them fairly. A schema validator can prove that a claim points to an evidence record without deciding whether the evidence is substantively sufficient. A human editor can verify that every reviewer comment received an edit and still fail to notice that the revised manuscript is boring as shit.

That last one happened to us. Earlier manuscript reviews correctly identified repetitive caveats, formulaic paragraph structures, overdefensive prose, and a weak ending. We made edits in response. Later, I read V2 and complained about repetitive AI-written rhythm, overformalized explanation, weak narrative progression, and a weak ending. The review had detected the bug; our editing process had not adequately verified the repair.

## Start with the failure you care about

The project sometimes summarizes its policy as `verification is routing, not a staircase`. That is our engineering shorthand, not a universal theorem from the literature. The simpler idea is that **the type of checker does not determine whether it is valid for the property you care about**.

If the risk is malformed JSON, parse the JSON; do not convene an adversarial panel. If the risk is that a sentence misrepresents a paper, compare the sentence with the paper representation you actually reviewed. If the risk is that a code patch violates behavior the test suite never encoded, running the same suite again gives you a wonderfully stable answer to the wrong question. If the risk is interpretive or architectural, a model critic may be useful as a detector, but now you need to understand the critic's own failure surface.

Trust or Escalate adds another practical move: a judge can be calibrated to abstain or escalate uncertain cases instead of forcing every item through a binary verdict (Jung et al., 2024). That does not make an LLM judge universally trustworthy. It gives us permission to treat **I don't know** as a legitimate system state.

By the end of the weekend, the project had become much stingier about additional model calls. We stopped rerunning critics because a verdict was inconvenient, stopped treating a fresh session as automatically independent, and stopped adding another review condition unless it could answer a distinct question. Failed or invalid runs stayed visible instead of being quietly replaced with cleaner-looking ones. Same-model repetitions were treated as repeated observations of one configuration, not as a committee of independent experts.

Before I add another reviewer now, I want to know four things: what failure am I trying to catch, why should this checker be able to see it, what does it add beyond what I already have, and what happens when it is uncertain or disagrees? If I cannot answer those, the review may still be worth trying, but I should call it what it is: **another observation**, not another line of defense by default.

---

# 3. Git knew more than the handoff

The cleanest state-management failure in this project did not happen in a benchmark. It happened when we replaced the ChatGPT conversation running the project.

I called the handoff **Brain Swap** because apparently `new orchestrator session` was not dramatic enough for me. ADAM 2 opened with:

> **Brain swapped. I checked Git before trusting the handoff, and the handoff was already slightly stale.**

The handoff was not garbage. It described the project, the active research lane, what had been decided, and what was supposed to happen next. It was also already behind reality. While that summary existed, the repository had moved: review outputs had landed and the relevant branch had advanced. The successor session found newer durable state in GitHub and continued from that instead of faithfully replaying yesterday's instructions.

That is a wonderfully boring version of AI memory. No synthetic childhood, no consciousness upload; the summary was stale, so check the thing the summary is about.

Then I found the other half of the problem. ADAM 2 had recovered the project state but still did not completely understand the operating arrangement: when it should work directly, when I should run something locally, when Astra was justified, and which outputs should not be treated as independent evidence merely because another model touched them. I had to restore that context conversationally.

Brain Swap therefore exposed two different state problems at once. Git could answer **What has actually happened?** It could not, by itself, fully answer **What matters for this task right now?** or **How are we supposed to work together?**

## `Context` is doing too much work as a word

AI people use `context` the way normal people use `stuff`: prompt context, long context, retrieved context, memory context, project context, agent context, context engineering. Some of those distinctions matter; the umbrella word makes them look more interchangeable than they are.

In this project I eventually needed at least three separate questions: **what state exists, what state is active for this task, and what happens when active state conflicts?** The research gave us empirical reasons not to collapse those questions; the project gave us embarrassing examples.

Liu and colleagues tested long-context models and found that performance on several tasks varied depending on where relevant information appeared in the input (Liu et al., 2024). The evaluated models are older than today's frontier systems, so I am not projecting their exact positional curves onto 2026 models. The useful distinction survives: **capacity is not reliable use**.

A model accepting a very large context window does not guarantee equal use of every token inside it. Sometimes adding more context is exactly right because missing relevant information cannot help. Sometimes you build a larger haystack around the needle and congratulate yourself on haystack capacity.

Lee and colleagues make the next failure more concrete. In NoisyBench, reasoning models were tested across eleven datasets with contextual distractors such as irrelevant documents, chat-history noise, and misleading material. Performance degraded under noise, and several tool- or agent-style workflows that helped in cleaner conditions could still deteriorate when the information environment became messy (Lee et al., 2026). The useful result does not need the benchmark's largest reported degradation number: plausible irrelevant information can compete with what you wanted used.

Persistent memory adds another version of the same problem. The STALE benchmark created 400 expert-validated conflict scenarios in which newer observations invalidated older information, then asked downstream questions that depended on the update. Evaluated memory systems could retrieve newer evidence and still continue to accept stale premises (Chao et al., 2026).

That separates two operations people often merge: **finding the update** and **letting the update win**. Retrieval is not resolution. If old and new state coexist, something has to decide which one controls the next answer.

## Git was authority for one kind of state, not magical memory

Brain Swap is not an advertisement for GitHub-as-cognitive-architecture. Git did one job extremely well: it gave the successor session a durable record of what project artifacts actually existed and which version was current.

That was enough to outrank a stale textual handoff on questions like whether a review had already run, what commit was on a branch, whether a decision changed, whether a pull request was merged, and which result was current. The handoff remained useful for another job: compressing intention, rationale, unresolved questions, and operating guidance into something a new session could absorb without rereading the entire repository.

Then I still had to supply operating guidance the handoff had missed. So the hierarchy was never `Git good, chat bad`. For durable project facts, current records should outrank a stale summary. For operating arrangements, current explicit instructions should outrank old assumptions. For task relevance, neither storage location settles the question by itself.

## The paper that was already there

A later framework-blind discovery run surfaced a software-developer paper by Cui and colleagues. We checked the repository and found that the paper already had a source record.

The fresh discovery condition did not have the full project progression state, so it surfaced a relevant paper the broader repository already knew about. The source existed but had not moved into the reviewed-evidence path that controlled the relevant synthesis. In normal language, **we had the paper, but the part of the project making the conclusion was not yet using reviewed evidence from it**.

Cui and colleagues reported three randomized company field experiments with 4,867 developers. Their pooled analysis reported a 26.08% increase in completed tasks among developers using the AI tool, with noisy and varying experiment-level effects and larger adoption/gains among less-experienced developers in that setting (Cui et al., 2026). The headline is easy to misuse: access was randomized but adoption was incomplete, completed tasks are not long-run code quality, and the study does not make a universal novice-benefit rule.

It mattered to us because it was a useful counterweight to any temptation to turn METR's experienced-developer slowdown into `AI slows developers`. The later omitted-evidence intake changed the claim ledger more broadly than Cui alone. It added evidence about assisted practice versus later unaided performance, individual versus collective outcomes, augmentation versus synergy, interface design, and positive productivity results that prevented the synthesis from becoming a scrapbook of AI failures.

The scene is better when it stays ordinary: **the file existed; the workflow had not made it matter yet.**

When somebody now says `the AI had the information`, I want to know what that means. Was the information available at all? Was it retrieved? Did it persist across sessions? When old and new state conflicted, which version won? Had the information entered the workflow stage whose decisions were supposed to depend on it?

Those questions point to different failures. The Cui incident is mostly a progression problem. Lost in the Middle is a use/position problem under long input. NoisyBench is a competition/distraction problem. STALE is a conflict-resolution problem. Brain Swap includes a stale-summary problem plus an operating-context gap. Calling all of these `context failure` is convenient and not very useful.

The practical lesson is smaller than a memory architecture and larger than a prompt trick: **for persistent AI-assisted work, decide which state is allowed to control the next decision.** Sometimes that means trimming distractors; sometimes retrieving something missing; sometimes marking an old decision superseded; sometimes checking the source instead of trusting the summary; sometimes asking the human because the operating rule was never written down; and sometimes it simply means checking Git before trusting the handoff.

---

# 4. `Human + AI` is not a treatment

At some point during the weekend I gave ADAM one of the most important practical constraints in the project:

> **lets make sure we only use astra when we need to (i gotta pay to use it :'( )**

Astra was useful. It had access to my local checkout, private files, hashes, scripts, credentials, and mechanical work the chat could not perform. It was also the wrong worker for tasks ADAM could do directly, and I was paying for it. So the orchestration changed: ADAM kept GitHub-side reasoning, sequencing, deciding what results meant, and safe edits whenever it could; Astra became the local hands for work that actually required local or private execution; I became the bridge when the environments could not talk directly.

Nobody ran an A/B test proving that arrangement globally optimal. We changed the configuration because task requirements and resource constraints changed. That sounds painfully ordinary, and it is much closer to what the research says than the phrase **human in the loop**.

## The plus sign hides the system

A huge amount of AI discussion treats `human + AI` as though it were a treatment. It is not. The human might draft while the AI critiques; the AI might draft while the human approves; the model might rank cases and send uncertain ones to a person; the system might summarize, highlight, retrieve, predict, generate options, check formatting, automate easy cases, coach the human, or do most of a task and ask for help when it gets weird.

Those are not cosmetic variations. They change who has information, who has authority, which mistakes can propagate, how much work the human has to inspect, and what the system is optimizing. Calling all of that `human + AI` is like evaluating transportation under the experimental condition **person + vehicle**. Bicycle? Forklift? City bus? Is the person driving or standing in front of it? The plus sign is doing heroic amounts of concealment.

The bounded claim we kept is that routine direct human-AI assistance was not uniformly superior to alternative arrangements in the reviewed evidence. That is not an argument for removing humans. It is an argument for describing the arrangement before declaring it good.

## Helping the human is not the same as building the best system

Vaccaro, Almaatouq, and Malone gave us vocabulary that cleaned up a lot of sloppy thinking. Their systematic review and meta-analysis had a plan registered before the results were assembled and covered 106 experiments and 370 effect sizes from work published between January 2020 and June 2023. They distinguished **augmentation**, where the human does better with AI than without it, from **synergy**, where the human+AI combination beats whichever standalone actor was already better (Vaccaro et al., 2024).

Across the included literature, human+AI combinations improved on humans alone on average. Against the better standalone actor, however, the pooled result was negative on average. Results also varied substantially: task type and the relative standalone capability of humans and AI mattered a lot.

Those are different comparison questions. If the goal is to help a person perform better, augmentation matters. If the goal is maximum system accuracy, beating the better standalone actor matters. If the goal is learning, job quality, speed, risk reduction, organizational throughput, or keeping a human decision maker meaningfully involved, now we have more objectives again. The configuration that wins one comparison can lose another.

## A strong component can sit inside a weak combination

The radiology evidence made this concrete. Agarwal and colleagues recruited 227 professional radiologists. The AI predictions were more accurate than 78% of participating radiologists, but average diagnostic quality did not improve merely because the AI prediction was displayed. Additional clinical-history information helped, and under the estimated environment the authors found that conditional assignment among human, AI, and assisted-human configurations could outperform a blanket policy of showing AI output to everyone (Agarwal et al., 2023/2026).

The conclusion is not `routing solves radiology`. The setting is specialized and structured. The useful result is smaller: **a strong component does not guarantee a strong combination.** Integration is part of the system.

A fact-checking experiment from the same research program points the same way from another direction. A policy that selectively automated confident AI cases and sent uncertain cases to humans performed approximately as well whether those routed humans were shown the AI prediction or not. In that setup, extra direct assistance added little incremental value beyond the allocation policy (Agarwal et al., 2025/2026). Again, not `never show the human the prediction`; it means the label `AI-assisted fact checking` would erase the thing the experiment was actually testing.

## Direct assistance can also be excellent

This book would be easy to dismiss if every chapter were a story about AI failing. The evidence does not cooperate with that either.

In the Cybernetic Teammate field experiment, 776 Procter & Gamble professionals were assigned to individual or two-person-team conditions, with or without generative AI, on real product-innovation challenges. Individuals with AI produced solution quality comparable to two-person human teams without AI in that studied environment, and AI use changed how participants crossed functional knowledge boundaries (Dell'Acqua et al., 2025).

Then METR's experienced open-source developer study went the other way. Sixteen experienced developers worked on 246 real issues in mature repositories they knew well. With early-2025 AI tools allowed, completion time was 19% slower on average even though participants had expected and later perceived a speedup (Becker et al., 2025). That does **not** establish that AI slows software developers generally; the population, repositories, tasks, and tools were unusually specific. It makes `AI makes work faster` fail as a portable assumption.

The broader claim is that AI effects should not be assumed to transfer uniformly across tasks, populations, assistance designs, outcomes, or time horizons. That is not a shrug. It is a demand that we stop using the word `AI` as if it names one intervention.

## Sometimes the interface is part of the treatment

Nielsen and colleagues provide a useful example because the AI role sounds almost trivial. The participants were 206 law students, not practicing lawyers. The study compared AI-generated highlighting, summaries, and combinations of the two while participants performed a bounded legal task. Highlighting reduced completion time by roughly 30% without a detected decline in the study's measured quality indicators; summaries alone produced no reported performance change; combining summaries with highlighting was less efficient than highlighting alone, though still better than no assistance on efficiency (Nielsen et al., 2024).

Every condition could be lazily summarized as `people used AI for legal work`, and that summary would destroy the independent variable. The form of assistance was the point.

The same warning shows up elsewhere. Guardrailed tutoring and unrestricted GPT did not produce the same later-learning result in mathematics. Showing a prediction is not the same as delegating a case. Summarizing a source is not the same as highlighting the relevant passage. Sometimes the interface is not merely a wrapper around the treatment; the interface is part of the treatment.

This is where the original framework started bleeding. `Choose` was supposed to answer who should do what, while `Collaborate` described human-AI joint work. If direct assistance is only one possible allocation, `Collaborate` is not a mandatory stage; it is one configuration choice among delegation, automation, routing, critique, escalation, and other arrangements. And if the best arrangement changes with task, population, interface, comparison, objective, model, cost, and time horizon, `Choose` is not something you do once at the beginning and get out of the way.

The underlying question survived perfectly well: **Who should do this part, under this setup, for the outcome we actually care about?** Useful question; bad box. That set us up for the framework's actual funeral.

---

# 5. We fired the framework

The original framework did not fail because all five ideas became stupid. Decide where AI belongs, give it useful information, collaborate appropriately, check the result, and preserve what you learn: all of that still sounds sensible.

The problem was more specific and more damaging. The evidence stopped supporting the claim that **Choose, Ground, Collaborate, Verify, and Compound were five peer stages in that order.** By Saturday evening the framework was retired as the project's organizing model. Not renamed, not expanded to six verbs, not quietly redrawn with curved arrows; retired.

## The boxes started stealing each other's jobs

The first big fracture was collaboration. Direct human-AI assistance was only one possible allocation. Sometimes the relevant choice was delegation, selective automation, routing, critique, escalation, or a configuration where the AI did not interact with the human after the task was defined. Where did `Choose` end and `Collaborate` begin? Increasingly, the answer was wherever the diagram needed them to.

State had the same problem. `Ground` sounded like the place where you supply relevant information before work begins, but persistent memory, stale assumptions, source updates, supersession, and handoffs happen throughout long-running work. Brain Swap did not fail because we forgot to `Ground` correctly at step two; project state kept changing after step two because time continued to exist.

`Compound` had absorbed some of that durable-state story, plus learning, feedback, persistence, and whatever else sounded like `make the next round better`. Verification refused to stay near the end too. We were verifying sources during intake, review packets before execution, API harnesses before trusting their outputs, migrations before touching current project records, claims before publication, and prose after editing.

The arrows were becoming decorative.

## Kill criteria stopped us from redefining everything until it fit

Earlier in the project we had written explicit **kill criteria**: conditions under which we agreed the framework should lose rather than be redefined until it could never be wrong. That mattered because a framework is almost impossible to falsify if every counterexample earns a broader definition. `Collaborate includes delegation.` `Ground includes long-term memory.` `Verify includes deployment measurement.` `Compound includes whatever we forgot.` Keep doing that and the framework eventually explains the entire observable universe.

The kill criteria forced a different question: **At what point are we preserving the labels rather than preserving useful distinctions?** The project-side autopsy concluded that we had crossed that point. Then we froze the relevant evidence and claim packet and gave a critic the chance to disagree without seeing the producer's replacement proposal. The critic did not rescue the five-stage sequence either.

Those paths were not magically independent evidence, and the blind critic did not become an oracle because it was blind. They were separate review conditions with recorded provenance that converged on the same project decision: the original sequence was no longer a defensible top-level organizing model.

The important part of that decision is what it **did not** say. It did not say collaboration, grounding, durable state, verification, or allocation were useless.

We fired the org chart. The employees stayed.

## Then we nearly replaced it immediately

Once we killed the five verbs, replacement candidates appeared almost immediately. The producer-side synthesis liked something roughly like `Allocate / State / Evaluate / Adapt`. A blind critic produced a competing organization closer to `Allocate / Condition / Evaluate`.

Both were plausible. Neither had earned the right to become the new logo. The disagreement suggested that the project had probably identified recurring control problems without establishing one uniquely good way to group them. So the decision did the least satisfying thing a framework project can do: it left the replacement blank.

That restraint mattered because the next test made the uncertainty larger, not smaller.

## We attacked the evidence organization next

Killing a framework after looking at evidence collected under that framework leaves a nasty loophole. Maybe the framework lost fairly, or maybe it had already influenced what we searched for, which studies became evidence, which gaps looked important, and how the evidence collection was organized. A critic can only challenge the evidence it receives; it cannot object to a paper that never entered the packet.

That became the **framework-blind experiment**. We created two separate questions instead of one vague `does a fresh AI agree with us?` ritual. The first asked what structure emerged from our reviewed evidence collection—the **corpus**—when the model was not shown our framework, any proposed replacement map, current claim names, or our earlier framework autopsy. The second started from the research question and searched outward for relevant literature the reviewed collection might have missed.

Those are different failure surfaces. One asks, *Given the evidence we already selected, how does it organize without our labels?* The other asks, *What relevant evidence might never have entered the project in the first place?*

The clustering condition received 98 reviewed evidence records mapped into 73 anonymous source families. It produced fifteen clusters, ten cross-cutting relationships, six forced-fit warnings, no orphaned records, and an explicit `ambiguous` judgment on whether one compact top-level map was warranted. In other words, the blind result did not regenerate our five verbs, but it also did not hand us a superior three-box truth machine.

That is one of my favorite results because it is commercially useless. The bounded answer was basically: the evidence appears layered and cross-cutting, several reasonable organizations exist, and you do not get a new diagram for free.

When we compared that result back to the project, the decision was to leave the replacement unchosen. The original framework stayed dead; the blind result did not get special authority just because it was blind; one clustering trial was not the True Natural Taxonomy of Human-AI Work. Claims could overlap without needing to become stages.

## The discovery run hurt more than the clustering run

The second framework-blind condition found a more practical problem: materially relevant studies existed outside the reviewed evidence collection. Search hits did not go straight into claims. Priority candidates had to be checked against primary or first-party artifacts, then moved into a separate evidence-review lane.

That intake added evidence about worker effects that reversed direction across settings, local time savings without broad task reorganization, assistance/interface design, assisted practice versus later unaided capability, individual creativity versus collective diversity, augmentation versus synergy, and strong positive effects that kept the synthesis from becoming an anti-AI scrapbook.

Two new claim boundaries eventually became necessary: **better assisted performance does not by itself establish better later unaided performance**, and **individual or local gains do not by themselves establish collective or organizational improvement**. Other existing claims were broadened to make assistance form, outcome, population, and time horizon explicit.

The important methodological lesson was not `blind search is superior`. We ran one frozen discovery condition and did not establish that it outperforms a careful informed researcher. The safer lesson is that a mature internal evidence collection can become very good at answering questions about itself while remaining blind to what never entered it.

This is where the project stopped being a framework book. The five verbs became history. What remained were overlapping empirical distinctions and design problems, which are harder to package but closer to what the evidence actually looked like.

If I were doing this again, I would use an early framework as a **searchlight, not a constitution**. Give it conditions under which it loses, keep evidence records capable of surviving the framework that organized their discovery, occasionally ask whether the evidence organizes differently without the labels, and occasionally ask what relevant material the current search language is not finding. And when the framework loses, do not immediately punish yourself by inventing another one before dinner.

---

# 6. Better at what, exactly?

There is a fantastic way to prove an AI deployment worked: measure the thing it improved, stop measuring, and write `productivity` in the slide deck. I am being unfair, but only slightly.

One reason the literature became harder to summarize as this project grew is that researchers were not measuring one thing called **AI productivity**. They were measuring completion time, throughput, evaluator-rated quality, correctness, diagnostic quality, assisted practice, later unassisted performance, email time, empathy, creative similarity, allocation-policy performance, and other outcomes that can move in different directions.

That sounds like a boring measurement caveat until you find studies where the outcomes actually **do** move in different directions. Then it becomes the plot.

## Better with the tool is not the same as better afterward

Bastani and colleagues ran a randomized classroom field experiment with nearly 1,000 high-school mathematics students. During practice, a standard GPT-4-based system improved grades by 48% relative to control, while a teacher-designed guardrailed tutor improved practice grades by 127% (Bastani et al., 2025).

If the evaluation ended there, the obvious headline would be **AI improved student performance**. Then the assistance went away.

On the later unassisted exam, the unrestricted-GPT group scored 17% worse than control. The guardrailed tutor largely removed that negative effect, but the study did **not** find a positive later-exam effect for the tutor condition over control. That wording matters. `Avoided the penalty` is not the same thing as `proved durable learning gains`.

The useful claim is narrow and strong: **better performance while assistance is present does not by itself establish better later unaided performance.** It does not say AI makes people stupid. It says that if you care what the person can do after the tool disappears, measure that instead of borrowing the assisted score and hoping it means the same thing.

The customer-support evidence provides useful counter-pressure. In a staggered workplace rollout involving 5,179 support agents, Brynjolfsson, Li, and Raymond reported an average productivity increase of about 14%, with larger gains among novice and lower-skilled workers. During assistant outages, previously exposed workers remained above their pre-AI productivity baseline; the authors described that pattern as suggestive evidence that some useful behavior may have persisted (Brynjolfsson et al., 2023).

Different domain, different design, different outcome. Exactly. The point is not to force both studies into one skill story. The point is to stop treating immediate assisted output as a universal proxy for what the human later knows or can do.

## An individual win can move the group another way

Doshi and Hauser ran an experiment whose plan was registered in advance, with 293 writers and 600 separate evaluators. Writers with access to GPT-4-generated story ideas produced stories that received higher average ratings on several creativity-related dimensions, especially among writers with lower baseline creativity scores. At the same time, the AI-assisted stories were more similar to one another than the human-only stories (Doshi & Hauser, 2024).

I do not need to decide whether greater similarity is morally good or bad to make the measurement point. **Individual quality and collective diversity were not the same outcome.** You can improve one without having answered the other.

Dillon and colleagues give us a workplace version. In a six-month randomized field experiment across 66 firms and 7,137 knowledge workers, treated users spent roughly two fewer hours per week on email in the later part of the experiment and reduced work outside normal hours. The researchers did not detect a broad change in measured task quantity or composition from individual-level AI provision over the study horizon (Dillon et al., 2025).

The local time saving is real. It does not automatically tell us that the organization increased output, improved coordination, redesigned jobs, or transformed itself. That became another project claim: **individual or local gains do not by themselves establish collective or organizational improvement.** The important words are *by themselves*. Local gains can contribute to higher-level gains; they do not complete the proof.

## Claims love changing level in the middle of the sentence

Once I started noticing this, a lot of AI discussion became structurally funny. A study measures faster completion on a short task; the summary says **knowledge-worker productivity**; the press release says **the future of work**; by the time the result reaches LinkedIn, somebody's grandchild has a four-day workweek.

The original experiment may be perfectly good. The claim has simply traveled through several levels of analysis without buying a ticket.

We were guilty of milder versions in our own drafts. `Better with AI` wanted to become `better workflow`. `Less email time` wanted to become `organizational productivity`. `Better practice` wanted to become `learning`. `Higher-rated stories` wanted to become `more creativity`. Every jump sounds plausible because the neighboring concepts are related. Related is not identical.

## `AI works` needs coordinates

By the end of the evidence intake, I stopped trusting a positive or negative AI result until I could answer a few boring questions: better at what, for whom, under what intervention, compared with what, at what level, and over what horizon? Those are not six new framework boxes. They are coordinates telling you what was actually measured.

Changing one coordinate can reverse the story. In the Jagged Frontier experiment, 758 knowledge workers used GPT-4 on realistic consulting tasks. On tasks selected inside the model's tested capability frontier, participants completed 12.2% more tasks, worked 25.1% faster, and produced higher-quality output. On a task selected outside that frontier, AI use reduced correctness (Dell'Acqua et al., 2026).

METR found a slowdown in experienced developers working in familiar mature repositories. Cui and colleagues found positive pooled completed-task effects across different company developer experiments. Otis and colleagues found no statistically distinguishable positive average revenue/profit effect from an AI business assistant among 640 Kenyan entrepreneurs, while treatment effects differed materially by baseline business performance, including worse outcomes for the lower-performing group (Otis et al., 2026).

There is no honest one-dimensional axis where all of these line up from `AI bad` to `AI good`. The current synthesis is not `it depends` as an intellectual escape hatch. **It depends on things we can name, observe, and sometimes change.** Task, population, assistance design, comparison, outcome, and time horizon are not footnotes to the effect; they are part of what the effect means.

One of the manuscript's recurring style failures was taking a strong result and immediately surrounding it with caveats until the reader could no longer see it. The better move is to build the boundary into the result itself. Instead of saying `AI improves learning` and then apologizing for six paragraphs, say: **In the Bastani mathematics experiment, unrestricted GPT improved assisted practice but the same group did worse than control on the later unassisted exam.** Strong result, visible boundary.

Positive and negative findings deserve the same discipline. The experienced-developer slowdown does not mean AI makes programmers slower. The customer-support gains do not mean AI makes workers more productive in general. The mathematics penalty does not mean AI causes deskilling. The P&G result does not mean one person plus AI replaces teams generally. The creativity result does not mean AI destroys culture.

Before calling an AI result a success, I now want one sentence that would still make sense if every marketing adjective disappeared:

> **For this population, this assistance design changed this outcome relative to this comparison over this time horizon.**

Then ask whether that is actually the outcome the decision cares about.

The question sounds almost childish: **Better at what, exactly?** I wish we had asked it more often before inventing the rest of the machinery, because the next question is whether all that machinery was worth the trouble.

---

# 7. The safeguards needed safeguards

By Sunday, the project had become complicated enough that we needed rules for the rules, which should make any reasonable person suspicious. A few hours earlier, the repository had mostly been a place to keep papers, evidence, claims, decisions, reviews, and the increasingly weird history of how we got from one to the next. Then one apparently simple problem showed up: every source had a `status`, and that one word was trying to answer several different questions at once.

Had we actually read the source? Was the version fixed or could it change tomorrow? Did we have an exact local copy? Was it a peer-reviewed paper, a preprint, documentation, or a repository? Were we allowed to redistribute the file when the repo eventually became public? Those are different facts, and stuffing all of them into one field had become a maintenance problem.

So we designed a cleaner **schema**, which is just a set of rules for how a kind of information is stored. Instead of one overloaded `status`, the new version would separate review state, version state, artifact availability, publication type, and rights. Five tidy boxes, all of them apparently more sensible than the old one.

There was one problem: by then we had 77 source records written under the old system. Changing the schema meant rewriting all 77. This was exactly the kind of moment where our methodology could either save us from a bad migration or become the reason we spent Sunday reorganizing metadata nobody had asked for.

Before changing the real records, ADAM stopped and gave me a bounded Astra job: try the conversion **without actually changing anything**. In software this is usually called a **dry run**. The idea is simple enough for a nonprogrammer: show me what would happen before you do it.

I ran it and brought the result back. The tooling worked, the tests passed, and the source files were untouched. Only 28 of the 77 records fit the proposed structure cleanly; forty-nine needed fresh judgment.

The reason mattered more than the count. We had separated one dumb box into five smarter boxes, but several facts still lived at different levels. `Reviewed`, for example, was not always a property of an entire source. We might have reviewed one exact copy of a paper for one specific evidence extraction without independently validating every claim in the paper. A version might belong to the PDF we actually read rather than the abstract idea of the paper. `Available` could mean we once saved the bytes locally, not that those bytes were still present. Rights could differ between metadata, a short excerpt, and the complete artifact.

In normal language, the new filing cabinet was prettier, but our stuff still did not fit in the drawers. ADAM did not tell Astra to squeeze the forty-nine awkward sources into the new categories. It changed the proposed structure instead.

**The software had passed. The proposal had lost.**

That is the kind of result I wanted the machinery to make possible.

## Then the safeguards started creating failure surfaces of their own

The source migration was not an isolated case. As the weekend went on, almost every sophisticated control we added created another thing that could itself be configured incorrectly.

The framework-blind experiment is the funniest example because we were trying very hard to stop our own framework from influencing the test. We built a special version of the evidence collection that hid the five-stage framework, the claim names, and other project-specific clues. Then, while inspecting the setup, we discovered that the supposedly blind material still leaked information about the project. One prompt even told the model not to infer a hidden framework, which is a wonderfully efficient way to announce that there is a hidden framework.

We fixed that, then found another problem. One reproducibility check depended on the repository's current Git position. Git is the version-control system recording each change to the project. Our check therefore had a stupid property: make a legitimate new commit, and the historical experiment could fail because the repository had moved forward. A receipt intended to preserve history was accidentally demanding that history remain the present.

We fixed that too. Then we noticed that one validity rule was treating `did the model return the requested JSON shape?` too much like `did the research run produce a scientifically usable result?` Those are not the same question. A useful research answer can annoy a parser, and beautifully formatted JSON can contain complete nonsense.

None of these failures meant the safeguards were useless. They meant safeguards have failure surfaces too. If I build a machine with twelve moving parts and proudly tell you it caught eleven mistakes, you are allowed to ask how many of those mistakes existed because I built a machine with twelve moving parts.

## Green was another dangerous word

The software side of the project later gave us an even cleaner version of the same problem. We had built a small **semantic ledger**, which sounds grander than it was: a database-like layer connecting sources to the evidence we extracted, evidence to claims, claims to decisions, and those decisions to published output. The practical reason was simple. If one source changed, we wanted to know which conclusions depended on it instead of rereading everything.

The implementation had tests, and the automated checks were green. In plain language, `green` meant the checks we had written were passing.

Then a fresh takeover audit found two important properties we had not actually protected. First, a failed or exhausted run could lose the reason it had failed and drift toward a generic completed state. The system could remember **that work ended** while forgetting **that it ended because something went wrong**.

Second, a multi-step database update that was supposed to be all-or-nothing was not actually all-or-nothing. Database people call that **atomic**: if five related changes belong together, either all five should save or none should. Ours could save part of the operation before a later step failed.

Both bugs were fixed. The earlier green checks had not lied; they had answered the questions we had asked them. We had simply failed to ask two important questions.

That became uncomfortable because the manuscript had done essentially the same thing. Earlier reviewers had correctly identified repetitive caveats, formulaic AI rhythm, and a weak ending. We made edits in response, and the project had receipts saying the criticism had been addressed. Then I read V2 as a book and found repetitive AI rhythm, a narrative that still dragged, an ending that still did not resolve, and a more fundamental problem: the manuscript described the formal repository process as though I had consciously performed it from the beginning.

The review had found a defect and the edit had happened, but the repaired artifact still failed. That was not a software problem anymore. It was the same verification problem wearing prose.

## The model calls were the cheap part

By then it was fair to ask whether the autopsy machinery had earned its keep. We had at least one clean cost receipt from the framework-blind experiment: the two planned API model calls cost about **$1.48** at the list prices captured at the time. The little command bridge around those calls took only a few seconds.

If I wanted to sell you a methodology, I could stop the accounting there. The direct model call was cheap. The project around it was not.

Somebody still had to prepare the evidence collection, check that the supposedly blind version was actually blind, debug the harness, read the results, decide whether the criticism mattered, inspect newly discovered studies, update evidence records, reconsider claims, rerun exact checks, and keep the repository synchronized afterward. We did not measure most of that human attention with a stopwatch while it was happening.

So the honest total cost is not `$1.48`, and it is not my rough estimate that direct model/Astra spending across the broader weekend stayed under $30. The honest answer is that **we measured the machine better than we measured ourselves**, which is particularly annoying when the question is whether the machine was worth the burden.

That is one place where I would change the project if we repeated it. Measure human setup, review, interpretation, maintenance, and recovery time as the work happens instead of trying to infer it later from timestamps. A cheap model call wrapped in two hours of careful human checking is not a two-dollar workflow.

## What actually earned its place

By then I was much less interested in maximum rigor than in **proportional rigor**: the amount of process should roughly match the cost of the failure you are trying to prevent or recover from. Some parts of the project earned their place quickly. Version control helped because we kept changing our minds and needed to know what changed. A current-state note helped because chat summaries went stale. Keeping a source separate from what we claimed the source showed helped because otherwise citation drift became almost invisible. Preserving failed and superseded work helped because several later lessons depended on seeing the version that had lost.

Simple automated checks also earned their place when the failure was simple enough to specify exactly. A broken link between records should be caught by software. A claim pointing at a nonexistent evidence record should not require a philosopher.

The heavier controls made sense only at particular boundaries. A blind review can be useful when framing contamination is the thing we specifically care about. A frozen packet can be useful when reviewer conditions need the same input. A dependency graph can be useful when one changed source would otherwise force a giant manual re-audit. Those tools do not deserve to exist merely because they sound rigorous.

The things I became suspicious of were controls with no specific failure attached to them: another reviewer because another reviewer feels safer, metadata nobody uses, confidence scores with no calibration, diagrams that merely rename the current explanation, or process whose maintenance burden becomes larger than the mistake it was invented to catch.

The question therefore changed from **How do we make this project maximally inspectable?** to **What specific failure gets easier to catch or recover from if we add this thing?** If I cannot answer the second question, the process does not get to justify itself by looking serious.

That pushed us toward a much more practical problem: after spending a weekend building all this machinery, what would I actually tell a normal person to keep?

---

# 8. What I would actually keep

The practical answer is pleasantly disappointing: you probably do not need most of our machinery. You do not need our exact claim ledger, frozen adversarial-review packets for ordinary work, a semantic dependency graph, a controlled reviewer harness, or a database capable of explaining which sentence depended on which PDF at 4:12 on Saturday afternoon.

We needed some of that because the project itself had become the specimen. The process was part of what we were studying, so we kept opening the machine to see which part had failed. For normal AI-assisted work, I would start much smaller with five questions. They are not stages, there is no correct order, and they overlap. If you can answer them plainly, you already know more about your workflow than the phrase `human in the loop` usually tells you.

## What arrangement are we actually using?

Do not start with `human + AI`. Start with what actually happens. Who begins the task? What does the AI do? What does the human still do? Who can accept the result? Who handles uncertainty? What happens when they disagree? What are we comparing this arrangement against?

A perfectly adequate description might be:

> The AI writes a first draft from approved sources. A human owns the final answer. Claims that affect the decision have to point back to the source material. If the AI cannot support an important claim, the human resolves it.

That is already more useful than saying `human in the loop` because the arrangement can change the result. Showing a person an AI prediction is not the same intervention as routing some cases entirely to the AI. An AI summary is not the same thing as an AI highlight. One person with AI is not automatically equivalent to a two-person team, and direct assistance is not automatically the best allocation just because both a human and a model are involved.

The first question is boring on purpose: **what are we actually doing?**

## What information is actually in control?

Having information somewhere is not the same as using the right information now. Which requirement is current? Which source version matters? What is merely history? What happens when a newer decision contradicts an older one? If the work moves into another chat tomorrow, what survives outside the conversation?

Brain Swap taught us this in the least glamorous way possible. The handoff summary was useful, but Git already contained newer project state. For durable facts about what had actually happened, the newer repository state had to win. Then I still had to restore parts of the operating arrangement that Git alone could not tell the new chat.

You do not need Git specifically. You need some durable place where the current important state can outrank a stale summary. For many projects that can be a versioned folder plus one small current-state document saying:

> Here is what we are doing now. Here are the current inputs. Here are the decisions that still control the work. Here is what comes next.

That is enough until the project develops a failure that requires something more elaborate.

## What does each check actually establish?

This sounds academic until a green test tells you something is fine and the thing is still broken. We had automated checks that passed while important properties were missing. We had manuscript reviews that correctly identified defects, followed by edits that did not actually repair the finished manuscript. We had reviewer outputs that looked independent merely because another model generated them.

The lesson is not that checks are unreliable. It is that **a check can only answer a question it is capable of checking**. If the problem is malformed JSON, use a parser. If the problem is whether a number matches a table in a paper, compare it with the table. If the problem is whether a passage is understandable to a normal reader, a schema validator is not going to save you. If another model reviews the answer, ask what new failure you expect that model to see instead of treating `second opinion` as a magic property.

And after fixing something, look at the fixed thing again. That sounds insultingly obvious until a project accumulates enough machinery to confuse `an edit happened` with `the repair worked`.

## What outcome are we calling success?

`Productivity improved` is not specific enough. Did the task become faster? Was the output better? Did the person learn anything they could still do later without the tool? Did the individual improve while the team inherited more review work? Did the model produce more highly rated ideas while making the total set of ideas more similar?

Those are different outcomes. Before deploying something important, I would force myself to finish one sentence:

> For **this group of people**, **this setup** should improve **this outcome** compared with **this alternative** over **this period of time**.

The sentence is intentionally narrow. If the result later becomes `AI transformed organizational productivity`, somebody should be able to point at the moment where the claim grew from the thing we actually measured into the much larger thing we wished we had measured.

## What would make us change the setup or conclusion?

This is the question that keeps a useful idea from becoming something that cannot lose. What result would make us stop using the current arrangement? What level of review burden would erase the speed gain? What new evidence would force us to rewrite the conclusion? What model or tool change would make the old measurement stale? What would show that the local improvement never reached the outcome we actually cared about?

You do not need a formal protocol for proving yourself wrong for every email draft. For consequential work, two or three conditions written down before you become attached to the answer can be enough. In this project, that kind of precommitment helped us retire the five-verb framework when its boxes stopped earning their jobs, and it helped stop a source migration before 77 records were rewritten around a bad assumption.

## What does this look like in a normal project?

Suppose you want AI to produce a weekly research brief from a folder of approved reports. You could build a large autonomous research platform, or you could begin with something like this:

**Arrangement:** the AI drafts from the approved folder; a human owns final approval; important claims must point to the source passage or table they rely on.

**State:** one current requirements document controls the task; source files are versioned; replaced material stays archived but is clearly marked as replaced.

**Checks:** links and source files must resolve; important quantitative claims are compared with the cited source; human attention goes first to claims that could change the decision.

**Outcome:** reduce drafting time without increasing unsupported material claims. If analyst learning also matters, measure that separately because drafting speed will not answer it.

**Change condition:** if verification time erases most of the gain, unsupported important claims become unacceptable, or a simpler workflow performs just as well, change the arrangement.

A shared folder, a document template, and a checklist can do all of that. The project should earn complexity by failing in ways the simpler version cannot handle.

## Okay, but what did *our* ridiculous version look like?

All of the talk about sources, evidence, and claims can make the repository sound more mystical than it is. The basic separation was simple. A **source** told us what work we were relying on. An **evidence record** captured one bounded thing that source actually showed. A **claim** combined several pieces of evidence into a conclusion we were willing to make. The **manuscript** explained that conclusion to a reader.

A shortened version of one real evidence record looked like this:

```yaml
id: EVD-0001
source: Dell'Acqua et al., Jagged Technological Frontier
status: reviewed

what_the_source_showed: >
  In an experiment with 758 knowledge workers whose design was
  registered before the results were known, participants using GPT-4
  on selected consulting tasks completed 12.2% more tasks, worked
  25.1% faster, and produced higher-quality output than participants
  without AI.

scope:
  population: 758 knowledge workers
  setting: management-consulting tasks selected inside the tested frontier
  model: GPT-4

what_it_does_not_show:
  - AI improves every knowledge-work task
  - the same effect sizes apply to current or future models
  - speed and quality gains automatically become organizational ROI
```

That was not yet our conclusion. It was one bounded statement about one source representation. The project kept it separate so that a later claim could use it without pretending the whole paper had become one giant fact.

A shortened version of a later claim record looked like this:

```yaml
id: CLM-0005
status: supported

claim: >
  AI should not be assumed to have uniform effects across tasks,
  populations, assistance designs, outcomes, or time horizons.

supporting_evidence:
  - EVD-0001
  - EVD-0002
  - EVD-0003
  - ...

what_would_change_our_mind:
  - strong evidence that effects are sufficiently uniform across
    settings that local testing and reassessment add little value
```

You do not need to understand YAML to understand the idea. The flow was:

```text
SOURCE
  What did we inspect?
      |
      v
EVIDENCE
  What did that source actually show?
      |
      v
CLAIM
  What conclusion do the pieces justify together?
      |
      v
MANUSCRIPT
  How do we explain that conclusion to a reader?
```

The important thing is that these layers fail differently. A source can change. An evidence extraction can turn out to be wrong. A claim can overreach even when each evidence record is accurate. The manuscript can misstate a perfectly good claim. Keeping the layers separate gives you somewhere specific to reopen the work instead of declaring the entire project either `trusted` or `broken`.

Later we tested whether those distinctions could survive in a small durable software ledger. They could: the implementation could represent the source/evidence/claim relationships, preserve failed states, and trace a published output backward through the dependencies. That is useful engineering evidence about **our implementation**. It does not prove this is the best schema for every project, that the exact fields are optimal, or that the overhead pays for itself.

A normal project could preserve the same distinction in a spreadsheet or four Markdown files.

## What I would build first

If I had one afternoon to make a serious AI-assisted project less fragile, I would create four boring things:

1. **A current-state note** — what are we doing, what is current, and what happens next?
2. **A small decision log** — what consequential choices did we make, and why did they change?
3. **A versioned source/artifact folder** — what were important outputs actually based on?
4. **A short failure checklist** — what mistakes matter enough that we should deliberately look for them?

Then I would wait. If the project later develops a source-progression problem, build a better source tracker. If reviews become impossible to compare, freeze review inputs. If one changed source forces a giant manual re-audit, add dependency tracking. If none of those failures happen, congratulations: you avoided maintaining a tiny research bureaucracy for no reason.

Prompting still matters inside all of this. A bad prompt can ruin a task. A good one can dramatically improve it. But the best prompt in the world cannot make an old requirement current, make an unreviewed source reviewed, make a weak test cover behavior it never specified, turn individual speed into organizational improvement, or make a second model call independent by ceremonial declaration.

If you remember only five questions, remember these:

> **What setup are we actually using?**
>
> **What information is actually in control?**
>
> **What can the checks actually establish?**
>
> **What outcome actually got better?**
>
> **What would make us change our mind?**

They are not the replacement for the framework we killed. They are the questions I would rather not be caught unable to answer.

---

# 9. So what the hell did we learn?

At the beginning of this book I asked ADAM:

> **what has happened, what did we do, what did we learn, what did we change, what is left, and what is next**

I asked because, after one ridiculous weekend of research, code, papers, reviewer experiments, source audits, failed runs, framework surgery, local tools, API calls, and GitHub archaeology, the person steering the project could no longer summarize the project without help from the project. That was funny, but it was also the manuscript problem in miniature. We had built a system that was increasingly good at preserving **why** things changed and increasingly bad at telling a normal person **what the changes added up to**.

So here is the answer I wish the first manuscript had given me.

## What happened?

I started by asking what kind of book our way of working with AI might produce. The first answer was flattering enough that I became suspicious of it, so I asked whether my own AI habits might be fucked and told the system to look outside itself. Research complicated the easy story. We built a five-stage framework that felt like the corrected answer, then created a repository to preserve the evidence, decisions, and failures behind it.

The repository became structured enough to challenge the framework that helped create it. The framework lost. We attacked the evidence selection next, found relevant material outside the reviewed collection, expanded the evidence, changed the claims, and eventually wrote a manuscript explaining the whole thing as if I had consciously performed a formal protocol from the beginning.

I read that manuscript and said, essentially: **I did not do this. I talked to you and you worked your way through it.** So the autopsy acquired another body: the book itself.

## What did we actually do?

The human part and the AI part were not cleanly separable, but they were not indistinguishable either. I supplied the original goal, constraints, outside sources, taste, weird questions, occasional execution, and many of the moments where something simply smelled wrong. ADAM did most of the project-level decomposition: reconciling current state, deciding what dependency came next, turning my complaints into bounded research or engineering problems, managing GitHub work, designing experiments, writing formal records, interpreting outputs, and deciding when the next step required something outside the chat.

Astra/Codex did local work when the task genuinely needed my filesystem, private artifacts, credentials, bulk processing, or mechanical execution. Deep Research and reviewer configurations supplied bounded external observations. Git preserved enough durable state that the project could survive a new chat window, reject stale handoffs, preserve failed work, and explain why the current answer differed from the old one.

That was the operating system. It emerged; we did not sit down with a whiteboard and design it whole.

## What did the research teach us?

Seven current claim records survived the evidence and review process, but I would not ask a reader to memorize seven IDs. The useful conclusions are simpler.

**More AI is not automatically a better configuration.** `Human + AI` hides the arrangement. Direct assistance can be excellent, useless, or worse than another allocation depending on the task and setup. Augmenting a human is not the same comparison as beating the better standalone actor, and the form of assistance can matter as much as the fact that AI is present.

**More information is not automatically better state.** Information can exist, be retrieved, and still fail to control the answer. Position, distractors, stale premises, unresolved conflicts, missing progression, and handoff gaps are different failures. For persistent work, what matters is not merely what the system can see but what state is actually allowed to govern the next decision.

**More review is not automatically more assurance.** Another model call is another observation, not automatically another independent line of defense. Human reviewers, AI reviewers, and exact software tests are checker categories, not validity guarantees. A check earns its place by being able to see the failure we care about.

**Better output is not automatically the outcome we meant.** Assisted performance is not later unaided capability. Individual gain is not organizational gain. Faster does not automatically mean more productive. Higher-rated output does not answer collective diversity. A favorable metric can be completely real and still answer the wrong question.

**AI effects do not travel for free.** Task, population, assistance design, comparison, outcome, and horizon can change the result. We found substantial positive effects and meaningful negative or null effects. The honest conclusion is not `AI works` or `AI doesn't work`; it is that a deployment is a hypothesis about a particular arrangement in a particular setting.

That is not no conclusion, and it is not `it depends` as a way to avoid saying anything. **It depends on things we can name, observe, and sometimes change.**

## What changed in how I work?

The biggest change is that I no longer think the prompt is the right unit for understanding serious AI-assisted work. Prompt quality matters, but the thing that fails may live outside the prompt: the wrong worker got the task; the right source never entered the synthesis; a stale decision outranked the current one; a reviewer repeated the producer's blind spot; a test checked the wrong property; the metric measured the wrong level; an edit responded to criticism without fixing the artifact; a project summary became stale while the project kept moving.

Once the work persists, the unit I care about more is the **decision path**: which arrangement acted, which state controlled it, what checks constrained it, what result was measured, and what could force it to change. That is why the repo mattered. Not because GitHub makes research true, but because decisions that outlive a chat need somewhere to remain inspectable after everybody's context has moved on.

I would also build less at the beginning. I would not start with a grand autonomous research stack. I would begin with a current-state note, a small decision log, versioned important artifacts, and a handful of checks tied to actual failure modes. I would make the human/AI/tool roles explicit early: who chooses the next problem, who can execute it, what state survives, and who decides what the result changes.

I would treat the first framework as temporary scaffolding and write its kill conditions before becoming attached to it. I would use critics when they have a job, not because another reviewer looks rigorous. I would separate source, evidence, claim, and prose earlier for work where those distinctions matter. I would periodically challenge evidence selection at major synthesis boundaries instead of doing blind-review theater on every sentence. I would measure human review and maintenance time before claiming automation is cheap.

And I would make one person actually read the whole manuscript as a normal reader sooner. That last one sounds obvious because it is. The system was excellent at reviewing parts of itself; it still needed a human to say the whole thing was boring and wrong in a more basic way.

## What is still unresolved?

A lot. The evidence base here is not the final literature on AI-assisted work, and models, interfaces, agent systems, and workplace adoption are moving too quickly for that fantasy. We still do not know how to prospectively choose the best human/AI configuration across open-ended tasks. We do not have a good general measure of the extra value provided by one more reviewer across realistic professional artifacts. We do not know the right amount of durable external state for every kind of work.

We also do not have enough long-horizon evidence about how assistance changes unaided human capability, organizational design, or collective output. We do not know where the review bottleneck moves when AI can generate far more work than humans can inspect. And we definitely did not prove that this methodology has positive net return on the time and money spent maintaining it.

Those are open questions, not bugs in the ending. A real conclusion should make the unknowns smaller and sharper, not pretend they disappeared.

For me, the real test is whether these lessons remain useful on work that has nothing to do with writing a report about AI. If the only place AI Work Autopsy is useful is AI Work Autopsy, we have built a very ornate method for producing a book-shaped README.

## The thing I am keeping

I started this project looking for a framework. What I ended up trusting was a set of distinctions: another model call is not automatically another defense; having information is not the same as using the right information; `human + AI` is not one treatment; a passing check is not a universal certificate; better with the tool is not the same measurement as better after it is gone; a local win is not an organizational win.

Underneath all of them is the practitioner conclusion I care about most:

> **If a decision matters, make it possible for reality to change it.**

That is the part I would carry into another project. Not the dead framework, not every field in the ledger, not the weekend's growing pile of machinery. The useful thing is the ability to say what we think is happening, preserve enough evidence to challenge it, and change the work when the challenge wins.

## The circularity never went away

There is still a snake eating its own tail here. AI helped research AI-assisted work, build infrastructure that audited the research, design experiments challenging the AI-assisted claims, and write the manuscripts. Then the human rejected one of those manuscripts, and AI helped reconstruct the human-AI interaction that the AI-written manuscript had misrepresented.

I do not have a disclosure sentence that makes that circularity disappear. The best I can do is keep the tail visible.

That is what the repository is for: not proof, receipts. You can inspect the claim records, follow them to evidence, follow the evidence to the source representation we reviewed, read the failed experiments, inspect the dead framework, and look at the places where the method created its own problems. You can also look at the old manuscript and decide whether this version actually fixed what I complained about or merely wrote a more charming explanation of the same defect.

Please do that last one. We have learned not to trust the phrase **addressed reviewer feedback**.

So what the hell did we do? We started talking about how to work with AI, the conversation grew a research system around itself, and the system became structured enough to attack its own framework, evidence selection, review methods, state model, costs, and eventually its own explanation of what had happened.

What survived was not a recipe for maximum AI. It was a better way to ask what the AI, the human, the information, the checks, and the measurement are actually doing in the work.

That is less neat than the diagram we started with. Good. The diagram was the first thing the autopsy killed.

---

# References

Agarwal, N., Moehring, A., & Wolitzky, A. (2025; rev. 2026). **Designing Human-AI Collaboration: A Sufficient-Statistic Approach.** NBER Working Paper 33949. DOI: 10.3386/w33949.

Agarwal, N., Moehring, A., Rajpurkar, P., & Salz, T. (2023; rev. 2026). **Combining Human Expertise with Artificial Intelligence: Experimental Evidence from Radiology.** NBER Working Paper 31422. DOI: 10.3386/w31422.

Bastani, H., Bastani, O., Sungu, A., Ge, H., Kabakcı, Ö., & Mariman, R. (2025). **Generative AI without guardrails can harm learning: Evidence from high school mathematics.** *Proceedings of the National Academy of Sciences*, 122(26). DOI: 10.1073/pnas.2422633122.

Becker, J., Rush, N., Barnes, B., & Rein, D. (2025). **Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity.** METR.

Brynjolfsson, E., Li, D., & Raymond, L. R. (2023). **Generative AI at Work.** NBER Working Paper 31161. DOI: 10.3386/w31161.

Chao, H., Bai, Y., Sheng, R., Li, T., & Sun, Y. (2026). **STALE: Can LLM Agents Know When Their Memories Are No Longer Valid?** arXiv:2605.06527.

Cui, K. Z., Demirer, M., Jaffe, S., Musolff, L., Peng, S., & Salz, T. (2026). **The Effects of Generative AI on High-Skilled Work: Evidence from Three Field Experiments with Software Developers.** *Management Science*. DOI: 10.1287/mnsc.2025.00535.

Dell'Acqua, F., McFowland III, E., Mollick, E., Lifshitz, H., Kellogg, K. C., Rajendran, S., Krayer, L., Candelon, F., & Lakhani, K. R. (2026). **Navigating the Jagged Technological Frontier: Field Experimental Evidence of the Effects of Artificial Intelligence on Knowledge Worker Productivity and Quality.** *Organization Science*. DOI: 10.1287/orsc.2025.21838.

Dell'Acqua, F., Ayoubi, C., Lifshitz, H., Sadun, R., Mollick, E., Mollick, L., Han, Y., Goldman, J., Nair, H., Taub, S., & Lakhani, K. R. (2025). **The Cybernetic Teammate: A Field Experiment on Generative AI Reshaping Teamwork and Expertise.** NBER Working Paper 33641. DOI: 10.3386/w33641.

Dillon, E. W., Jaffe, S., Immorlica, N., & Stanton, C. T. (2025). **Shifting Work Patterns with Generative AI.** NBER Working Paper 33795. DOI: 10.3386/w33795.

Doshi, A. R., & Hauser, O. P. (2024). **Generative AI enhances individual creativity but reduces the collective diversity of novel content.** *Science Advances*, 10(28), eadn5290. DOI: 10.1126/sciadv.adn5290.

Jung, J., Brahman, F., & Choi, Y. (2024). **Trust or Escalate: LLM Judges with Provable Guarantees for Human Agreement.** arXiv:2407.18370.

Lee, S., Jo, Y., Seo, M., Lee, M., & Seo, M. (2026). **Lost in the Noise: How Reasoning Models Fail with Contextual Distractors.** arXiv:2601.07226.

Liu, N. F., Lin, K., Hewitt, J., Paranjape, A., Bevilacqua, M., Petroni, F., & Liang, P. (2024). **Lost in the Middle: How Language Models Use Long Contexts.** *Transactions of the Association for Computational Linguistics*. DOI: 10.1162/tacl_a_00638.

Nielsen, A., Skylaki, S., Norkute, M., & Stremitzer, A. (2024). **Building a Better Lawyer: Experimental Evidence That Artificial Intelligence Can Increase Legal Work Efficiency.** *Journal of Empirical Legal Studies*, 21(4), 979–1022. DOI: 10.1111/jels.12396.

Otis, N. G., Clarke, R., Delecourt, S., Holtz, D., & Koning, R. (2026). **The Uneven Impact of Generative Artificial Intelligence on Entrepreneurial Performance: Evidence from a Field Experiment in Kenya.** *Management Science*. DOI: 10.1287/mnsc.2024.06909.

Vaccaro, M., Almaatouq, A., & Malone, T. (2024). **When combinations of humans and AI are useful: A systematic review and meta-analysis.** *Nature Human Behaviour*, 8, 2293–2303. DOI: 10.1038/s41562-024-02024-1.

Wang, Q., Lou, Z., Tang, Z., Chen, N., & He, B. (2026). **Chain-of-Models: Cross-Model Auditing for Bias-Robust LLM Judges.** arXiv:2607.28636.

Xu, W., Zhu, G., Zhao, X., Pan, L., Li, L., & Wang, W. Y. (2024). **Pride and Prejudice: LLM Amplifies Self-Bias in Self-Refinement.** *Proceedings of ACL 2024*. DOI: 10.18653/v1/2024.acl-long.826.

Yu, B., Zhu, Y., He, P., & Kang, D. (2025). **UTBoost: Rigorous Evaluation of Coding Agents on SWE-Bench.** *Proceedings of ACL 2025*. DOI: 10.18653/v1/2025.acl-long.189.

Zhang, H., Cui, Z., Chen, J., Wang, X., Zhang, Q., Wang, Z., Wu, D., & Hu, S. (2025). **Stop Overvaluing Multi-Agent Debate—We Must Rethink Evaluation and Embrace Model Heterogeneity.** arXiv:2502.08788. DOI: 10.48550/arXiv.2502.08788.

## Project records

The manuscript also relies on the project's own source records, evidence records, claim ledger, decisions, experiments, reviews, audits, Git history, and private ADAM conversation exports as **case evidence about this project**. Those records do not function as external empirical proof about AI-assisted work generally. Where private-chat excerpts are eventually published, they should be selected and sanitized rather than treating the raw private exports as public appendices.
