# AI Work Autopsy

## A weekend of researching AI-assisted work with AI, and what survived when the project started checking itself

### Okay, what the hell did we just do?

Late in the weekend, after we had built enough research machinery to make a small compliance department feel underdressed, I asked ChatGPT a very simple question:

> **what has happened, what did we do, what did we learn, what did we change, what is left, and what is next**

That was not me being philosophical. I genuinely wanted to know. By then the project had a GitHub repository full of papers, evidence records, claims, decisions, experiments, adversarial reviews, failed runs, and automated checks that reran whenever important files changed. We had killed the framework the project started with, attacked our own evidence selection, handed the work between giant ChatGPT sessions, and somehow reached the point where a conversation about using AI had its own software-style validation pipeline.

The core repository investigation ran over September 4–6, 2026. Manuscript rewrites and audits continued afterward; this version also includes a December reflection on what I did next.

The human steering it was asking the AI to explain what the fuck we had learned. That is the best place to begin, because the first two versions of this book managed to hide the most interesting part behind the machinery. They made it sound as if I had designed a formal research protocol, executed it carefully, and documented the result. I had not. I had chatted with ChatGPT until the conversation grew a research system around itself.

A couple of days before that late-weekend question, I had started with something much less serious:

> **if i were to write a book about AI useage based on how you and i work together what would it be about?**

ChatGPT gave me a pretty good answer, which turned out to be the first problem. It said the interesting thing was not prompt tricks but the larger system around the prompt: context, evidence, iteration, tools, constraints, memory, multiple perspectives, and human judgment. It proposed pillars, a maturity model, and a title like *Beyond Prompting*. I could already see the PDF.

There is a whole genre of AI advice where somebody uses the tool constantly, becomes unusually good at making it do what they want, and eventually decides that personal compatibility with a stochastic software product has qualified them to name a methodology. I was standing suspiciously close to that genre myself, so my next response was:

> **fair, its very possible my own useage of AI is fucked and should improve**

That sentence changed the project. I did not want a book explaining why my habits were secretly brilliant. I wanted to know which parts survived contact with outside evidence, what researchers had already learned, which things I was overconfident about, and whether we were about to spend a weekend rediscovering `give the model context` and acting like we had split the atom.

The question became nastier and more useful: *I use AI constantly. I think I have gotten pretty good at it. Which parts of what I am doing are actually any good?* That gave us permission to use my workflow as a specimen instead of a success story. If something I liked turned out to be dumb, good. If somebody else had already solved a problem we were congratulating ourselves for noticing, I wanted that in the record too.

The first research pass made the original answer worse in the useful way. AI could produce large gains on one task and a loss on an adjacent one. Experienced developers could expect and perceive a speedup while recorded completion times showed a slowdown. Large context windows did not guarantee reliable use of everything inside them. And the deeper we looked, the less convincing `human + AI` became as a description of one stable way of working.

So we revised the answer. That is where the five verbs came from:

> **Choose → Ground → Collaborate → Verify → Compound**

The framework was not the naive answer we started with. It felt like the **fixed** answer. `Choose` captured the evidence that AI performance was uneven and that deciding where the model belonged mattered. `Ground` captured the need for real information without pretending a huge context window made information selection disappear. `Collaborate` matched the way I actually worked with these systems: iterative back-and-forth rather than one-shot prompting. `Verify` became more important as polished output kept separating itself from reliable output. `Compound` captured the long-project problem we were already running into: stop relearning the same context, decisions, corrections, and failures every Tuesday.

Five words and one arrow chain. It was annoyingly good, so we built a repository around it.

### The conversation grew an exoskeleton

The private GitHub repo began as a second brain. The ChatGPT Project could hold conversations and a curated set of documents, but the work was already threatening to become larger than any one chat could reliably carry. I wanted a place to version the manuscript, preserve sources and decisions, keep consequential failures somewhere durable, and eventually make enough of the process public that a reader could inspect how the thing had been made.

I did not want the final disclosure to be `AI was used in the preparation of this document`, which tells you almost nothing. I wanted somebody to be able to inspect the commits, rejected ideas, reviews, sources, experiments, changes of mind, and places where either the AI or I had confidently done something stupid. The book could tell you what survived; the repo could show you the bodies.

I also gave the project a tonal reference that had very little to do with modern AI publishing. I grew up liking old hacker and phreak zines: ugly text files, bad ASCII art, juvenile jokes, and articles that nevertheless respected the reader enough to show the mechanism. That was closer to what I wanted than a corporate whitepaper: technical when precision matters, informal when it does not, skeptical of bullshit, willing to implicate itself, and useful enough that somebody else can open the hood.

The repository grew fast. Sources became separate from the evidence we extracted from them. Evidence became separate from the larger claims we were willing to make. Consequential decisions got their own records. Failed and superseded paths increasingly stayed visible instead of disappearing into chat history. Within the same weekend those records helped us stop a bad source migration, narrow overconfident claims, preserve invalid runs, question whether another AI reviewer was actually adding a new line of defense, and eventually retire the five-verb framework itself.

**We killed the answer we already thought we had fixed.**

### I was not sitting there operating a research protocol

If you read the finished repository without the conversations that produced it, you can get a very flattering and very wrong impression of me. The repo contains claim ledgers, decision records, frozen review packets, experiment manifests, source-state audits, exact software checks, and enough formal vocabulary to make it look as if I sat down Friday night and said:

> First, I shall freeze a bounded research question and define its falsification conditions.

I did not. I chatted with ChatGPT. I would ask what we should do next, throw it a paper, say something smelled wrong, ask whether we were rebuilding shit somebody else had already made, complain about using up my Codex allowance on work ChatGPT could do itself, or paste back the result of a local command.

Then the ChatGPT session would disappear into tools for a while. It might inspect GitHub, compare current state with a handoff, edit files, open or merge work, design a test, check whether a claim actually had the support we thought it did, or stop because the next step required my local machine. When local work was needed, it gave me a bounded command or a prompt for Astra, the GPT-6 Astra model running in the Codex extension for VS Code. I ran it and brought back the receipt. The orchestrator then decided what that result changed.

I eventually named the giant project-level ChatGPT conversations **ADAM 1**, **ADAM 2**, and **ADAM 3** because we needed a way to distinguish them. ADAM is not a fictional scientist I role-played with; it is just the label for the orchestrator chats. **I** means me when the observation, mistake, preference, or decision was mine. **ADAM** means the orchestrator when an action is attributable to that session. **We** is the irritating middle category where the result genuinely emerged from the interaction.

That distinction matters because `AI helped` is nowhere near precise enough to describe what happened. I was not merely clicking Approve, but I also was not authoring the formal method line by line. My interventions were often sparse, but some of them changed the direction of whole branches of work.

The external studies in the chapters that follow support bounded claims about human-AI configuration, information use, verification, learning, productivity, and outcomes. The repository and conversation history are evidence about **this project**. Something weird happening between me and ADAM can illustrate a problem; it does not become a law of human-AI work because it happened to us.

There is also an obvious circularity problem that never goes away. AI helped research a report about working with AI, helped build checks around that research, helped review the prose, and then helped reconstruct the conversations after I rejected an AI-written manuscript for misrepresenting the AI-assisted process. I do not have a disclosure paragraph that makes the circularity disappear. The best I can offer is a visible loop.

The rest of this book is my attempt to answer the late-weekend question: **what happened, what did we actually learn, what changed because of it, and what would I do differently now?**

---

# 1. The turn was bigger than the message

The first mistake I could make in explaining this project is to show you one of my prompts and one of ADAM's answers and call that the unit of work. That is how chat looks on screen; it is not how this project actually moved.

A lot of the time I would type something offensively small like:

> **Okay my dude, take a wheel**

and then nothing visible would happen for a while. Behind the answer box, the orchestrator might inspect GitHub, check issues, compare current state with a handoff, edit files, open or merge work, decide what dependency came next, and only then return with a response explaining what it had already done.

In that particular episode, ADAM finished a prior-art lane, merged the relevant pull request, closed its issue, opened the next source-state branch, revised a candidate decision, stopped before changing the real evidence collection, and handed me the next bounded local task. My visible contribution to that interval was twenty-six characters of management wisdom.

That sounds like a wonderful advertisement for autonomous agents until you look at the turns before and after it. ADAM knew what kind of work it was allowed to do because I had already spent the project throwing constraints at it, and I would sometimes reject the result after the machinery had done exactly what it was told.

## The finished repository makes the human look much more methodical

A decision record has context, alternatives, evidence, caveats, reconsideration triggers, and review history. An experiment has a question, controls, validity rules, success conditions, kill conditions, and a run receipt. Once those artifacts exist, it is easy to read history backward and imagine somebody conceived the whole apparatus in that language.

Usually I did not. My side of the interaction was more like `this seems wrong`, `are we rebuilding shit somebody already made?`, `why are we paying for this?`, `what the fuck did we actually learn?`, or `I didn't do any of that; I chatted with you and you worked your way through it`. Those are not formal methods. They are requests, constraints, corrections, misunderstandings, and boundary detections. Some were good, some were late, and some were wrong.

One of the clearest examples came from our early adversarial-review work. We were comparing supposedly blind and informed AI reviews by copying frozen packets into fresh ChatGPT windows. I eventually asked whether that was actually controlled enough. A fresh product window still had things we could not see or reproduce from the pasted packet alone. So I suggested moving the review into the API, where we could at least record exactly what **we** supplied and how the call was configured.

That is what the API experiment bought us. We could freeze the packet, log the model and reasoning settings, preserve raw outputs, and know much more precisely what entered each reviewer call. It made the review setup cleaner and easier to inspect.

It did **not** make the reviewers independent. Two cleanly separated calls can still share the same model family's habits, training influences, easiest-to-notice criticisms, or blind spots. The API gave us a better receipt for the review condition. It did not give the second reviewer a different brain.

The prior-art audit began similarly. We had become very good at building machinery around sources, review, and provenance when I finally asked the engineering question that should usually come before more architecture: **has somebody already built this shit?** That casual question became a bounded search across adjacent systems and research practices. I did not design the search protocol; I changed what ADAM thought the next problem was.

## Short prompts were not small tasks

The ADAM 2 export is sequential enough to quantify the shape of this without pretending word count equals intellectual contribution. Across 32 human-to-ADAM turn pairs, the median human turn was 58 words and the median visible ADAM response was 757 words. Twelve of the 32 human turns were 25 words or fewer; several were things like `Great! Now what?`, `Sounds good, please continue`, and `nice lets keep going!`.

ADAM 3 showed the same basic shape. Across 36 visible human-to-ADAM pairs, the median human turn was 37.5 words and the median visible ADAM response was 566 words; fourteen human turns were 25 words or fewer. ADAM 1 is messier to treat as a simple sequence because its export history has ordering and coverage problems, so I am not pretending all three chats can be dropped into one clean chart without qualification.

A coarse coding of ADAM 2 put 13 of the 32 human turns in `returning a local/execution receipt` and seven in `continue/delegate/approve`. That does not mean the human did some calculable minority of the thinking. The rare correction turns were often more consequential than the common transport turns, and token share is a terrible proxy for who changed the branch.

A better attribution asks four separate questions: who noticed or introduced the problem, who broke it into executable pieces, who executed each piece, and who decided what the result changed? Those answers often belonged to different actors. I might notice that reviewer context was uncontrolled; ADAM might design the experiment; a local worker might execute the harness; I might return the receipt; ADAM might decide what changed; and I could still reject the interpretation afterward.

Calling all of that `the AI did it` is too crude. Calling it `human supervised AI` is not much better. The work moved between actors.

## Sometimes my highest-value contribution was being annoying

The API-harness debugging episode is the purest example. We wanted to validate the controlled-review harness, but the API kept throwing bare 400 errors. ADAM isolated SDK behavior, endpoint behavior, model IDs, request shapes, service tiers, environment variables, project routing, raw HTTPS, and other increasingly credible suspects. Local tooling built diagnostics; I ran them; we generated a respectable little pile of failure receipts.

Then I wrote:

> **so embarrassingly, it was me that fucked the pooch, i couldnt paste my api key with ctrl+v so i tried right click instead lol**

I had entered the key wrong.

There are two dumb morals available here: `humans are the weak link`, or `the methodology worked because it eventually found the human error`. Neither is earned. The workflow simply had to survive an ordinary operator mistake, and once the cause was known we had to separate diagnostics that remained useful controls from hypotheses that turned out not to explain the failure.

That distinction later mattered in less funny places. A review could correctly identify a manuscript defect without the edit fixing it. A paper could exist in the repository without being active in the synthesis that needed it. A handoff could summarize yesterday accurately and still be stale today. A test could pass while testing the wrong property.

## The human could reject the decomposition too

ADAM would sometimes build a beautiful formal object and I would respond, approximately, **what the fuck are you talking about?** Late in the weekend I asked it to explain what had happened, what we had learned, what had changed, what was left, and what came next because the repository had become more legible to a validator than the investigation had become to me.

The later V2 manuscript made the problem easy to point at. It actually said:

> **Then we spent months trying to prove it.**

The core investigation had taken a weekend. That was a plain chronology error. The more subtle problem sat in its tidy account of how the project unfolded:

> **Because AI was helping build the argument, we created ways for the argument to lose**

V2 openly acknowledged that AI had helped research, critique, code, and write the work. It even defined `we` as the mixed human/model process. But that disclosure did not tell you who had turned a vague concern into a protocol, or how much of the formal sequence only became visible afterward. In that earlier delegation episode, I supplied the go-ahead; ADAM chose and broke down the next work. Reading the finished records backward made my role look much more methodical than it had been.

I rejected that account. Human oversight in this project often looked less like approving every step and more like periodically saying: **No. That is not what happened. That is not what I meant. That is not worth the cost. That is not understandable. That is not actually fixed.**

Sparse oversight can miss things. Ours did. It is still a more accurate description than pretending I was the meticulous protocol operator the repository makes me look like.

The observed loop was roughly: I notice, want, reject, constrain, misunderstand, or return something; ADAM checks project state and turns that signal into the next operational problem; it works directly or routes a bounded task; I return local receipts where needed; ADAM decides what the result changes; Git preserves accepted, failed, or superseded state; I steer again.

I am not naming that loop or selling it as a new framework. It is a description of this case. The part I would carry forward is smaller: make explicit who decides the next problem, who can execute it, what state must survive after the turn, and who decides what the result means. Once work spans many decisions and tool intervals, the prompt is no longer the whole unit of analysis.

---

# 2. Another AI is not another line of defense

The first time we tried to make the project more trustworthy, we did the obvious thing: we asked another AI to review it. If one model can make a mistake, have a second model check the first one. Use a fresh chat if you are feeling rigorous; use a different model if you are feeling fancy; put three agents in a room and call it a council if you are feeling ceremonial.

The problem is not that extra reviews never help. The existence of another model call tells you almost nothing by itself about what **additional errors** it will catch. A reviewer with familiar blind spots can still find a mistake the first pass missed. That distinction became personal quickly because our own research process was using AI critics to review AI-produced claims about AI-assisted work.

## A cleaner execution environment did not create independence

The API comparison gave us a result we could inspect. We ran ten reviews of the same claim with one model configuration, recorded as GPT-5.6 Sol/high: five received the evidence packet alone, and five also received the project's explanation of its reasoning. All ten recommended revision. In the recorded coding, eight criticisms appeared in every response.

Extra context changed some of what they criticized. All five informed reviews objected to treating our working principles as additional empirical evidence; none of the blind reviews did. The extra material gave the reviewer something else to inspect. That was useful without establishing that we had created an independent judge.

This was one review task and one adjudicator's coding, which was not independently replicated. We had measured what the reviews said, not whether either condition was more accurate or whether their errors were independent.

The research gave us concrete reasons to keep that boundary. Xu and colleagues tested self-evaluation and self-refinement across six LLMs and found that models tended to favor their own generations; self-refinement could improve fluency and understandability while amplifying self-bias, without necessarily improving the intended task metric (Xu et al., 2024). Zhang and colleagues, evaluating several multi-agent-debate methods across multiple benchmarks and foundation models, found that more agents and more inference did not reliably beat strong simpler baselines (Zhang et al., 2025).

That was enough to kill the comforting equation `more AI reviewers = more assurance`. It did not tell us never to use them. It told us to ask what extra failure detector we thought we were buying.

## A test can be perfectly objective and still be incomplete

Software gave us a cleaner version of the same lesson. I like exact tests because they are cheap, repeatable, and refreshingly uninterested in whether the prose around them sounds confident. JSON either parses or it does not. A hash either matches the bytes or it does not. A unit test either sees the behavior it was written to see or it does not.

The catch is in that last sentence.

UTBoost's audit of the SWE-Bench coding benchmark identified 36 task instances with insufficient tests. After improving both test coverage and the parser that interpreted test logs, the researchers identified a combined 345 erroneous patch results previously marked as passing across SWE-Bench Lite and Verified (Yu et al., 2025). Some tests missed the behavior that mattered; elsewhere the evaluation pipeline misread the results. Neither problem required a hallucinating test.

That is a useful mental model for the rest of the book. A citation checker can verify that a citation exists without telling you whether the paper supports the sentence. A source hash can prove which bytes were reviewed without proving we interpreted them fairly. A human editor can verify that every reviewer comment received an edit and still fail to notice that the revised manuscript is boring as shit.

So before I add another reviewer now, I want to know what failure I am trying to catch and why this checker should be able to see it. If I cannot answer that, the review may still be useful, but I should call it what it is: **another observation**, not another line of defense by default.

---

# 3. Git knew more than the handoff

The cleanest state-management failure in this project did not happen in a benchmark. It happened when we replaced the ChatGPT conversation running the project.

I called the handoff **Brain Swap** because apparently `new orchestrator session` was not dramatic enough for me. ADAM 2 opened with:

> **Brain swapped. I checked Git before trusting the handoff, and the handoff was already slightly stale.**

The handoff was not garbage. It described the active research lane, what had been decided, and what was supposed to happen next. But it froze a view of the project while the project kept moving. By the time ADAM 2 arrived, Git already contained newer controlled-review results and a branch state beyond the handoff's checkpoint. The successor did the boring correct thing: it read the current repository before obeying the summary.

There was an uglier reason not to treat the chat tail as durable state. When one of these giant sessions hit ChatGPT's practical message limit, the interface could start complaining that I needed a new chat while still appearing to accept a few more messages. After leaving and reopening the session, some of that visible tail could disappear from the export. Those last turns were exactly where we were trying to explain how the next ADAM should take over. I cannot mechanically prove the exact missing-message count for every session, but I saw enough of the behavior to stop trusting the cliff. The operational lesson was simple: commit consequential state **before** the session is dying, not in the last gasps after it tells you to move.

Then I found the other half of the problem. ADAM 2 had recovered what the project **contained** but still did not completely understand how we were supposed to work: when it should operate directly, when I should run something locally, when a task justified using the Codex allowance, and which outputs should not be treated as independent evidence merely because another model touched them. I had to restore that operating context conversationally.

Brain Swap exposed two different state problems at once. Git could answer **What has actually happened?** It could not, by itself, fully answer **What matters for this task right now?** or **How are we supposed to work together?**

## `Context` is doing too much work as a word

AI people use `context` the way normal people use `stuff`: prompt context, long context, retrieved context, memory context, project context, agent context, context engineering. In this project I eventually needed at least three separate questions: **what state exists, what state is active for this task, and what happens when active state conflicts?**

Research on long-context use and persistent memory made those distinctions less philosophical. Liu and colleagues found that model performance on several long-context tasks changed depending on where relevant information appeared in the input (Liu et al., 2024). The exact curves belong to the models they tested, but the basic warning is durable: accepting a huge context window is not the same thing as using every part of it equally well.

STALE tested a different failure. It created conflict scenarios where newer observations invalidated older information and then asked downstream questions that depended on the update. Evaluated memory systems could retrieve newer evidence and still continue to accept stale premises (Chao et al., 2026). Finding the update and letting the update win are different operations.

That was exactly the kind of distinction Brain Swap had made visible in ordinary project work. A summary can exist. The repository can contain newer state. The system can retrieve both. Something still has to decide which one controls what happens next.

## The paper that was already there

A later framework-blind discovery run surfaced a software-developer paper by Cui and colleagues. We checked the repository and found that the paper already had a source record. The file existed, but it had not moved into the reviewed-evidence path that controlled the relevant synthesis.

Cui and colleagues reported three randomized company field experiments with 4,867 developers. Their pooled analysis found a positive completed-task effect among developers using the AI tool, with noisy experiment-level results and larger adoption/gains among less-experienced developers in that setting (Cui et al., 2026). It mattered to us because it pushed against any temptation to turn the experienced-developer slowdown discussed in the next chapter into `AI slows developers`.

The more interesting project failure was simpler: **we had the paper, but the part of the project making the conclusion was not yet using reviewed evidence from it.** The source was present; presence had not made it consequential.

When somebody now says `the AI had the information`, I want to know what that means. Was it available? Retrieved? Current? Allowed to outrank stale state? Had it even entered the part of the workflow whose decisions were supposed to depend on it? Those are different failure modes, and calling all of them `context failure` hides the thing you would actually need to fix.

For persistent AI-assisted work, the practical question is not just what information can be stored. It is **which state is allowed to control the next decision**.

---

# 4. `Human + AI` is not one treatment

At some point during the weekend I gave ADAM one of the most important practical constraints in the project:

> **lets make sure we only use astra when we need to (i gotta pay to use it :'( )**

Astra was useful. It had access to my local checkout, private files, hashes, scripts, credentials, and mechanical work the chat could not perform. Using it for work ADAM could do directly consumed part of my included Codex allowance. So the configuration changed: ADAM kept GitHub-side reasoning, sequencing, and safe edits whenever it could; Astra became the local hands for work that genuinely required local or private execution; I became the bridge when the environments could not talk directly.

Nobody ran an A/B test proving that arrangement globally optimal. We changed it because task requirements and resource constraints changed. That sounds painfully ordinary, which is part of the point.

## The plus sign hides the system

`Human + AI` sounds like a condition until you ask what either side is actually doing.

Maybe the AI writes and the human edits. Maybe the human writes and the AI critiques. Maybe the model only ranks cases and sends the uncertain ones to a person. Maybe it retrieves evidence, proposes options, automates the easy cases, or does most of the task and asks for help only when something goes sideways. Those are different systems hiding behind the same plus sign.

It is a little like reporting an experiment as **person + vehicle**. The result probably depends on whether the vehicle is a bicycle, a forklift, or a city bus, and whether the person is driving it or standing in front of it.

Two later additions helped explain the problem. Vaccaro's meta-analysis entered the reviewed collection after the framework's retirement on September 5; Randazzo's study entered during the September 11 manuscript revision. They sharpened the explanation of a decision we had already made.

In a working paper, Randazzo and colleagues examined how 244 Boston Consulting Group (BCG) consultants used generative AI across a problem-solving workflow. What could all be described loosely as `human in the loop` broke into three observed modes: tightly interwoven **Cyborgs**, human-directed **Centaurs**, and more heavily delegated **Self-Automators**. Their useful distinction was not the cute names. It was who decided **what** needed to be done and who decided **how** it got done (Randazzo et al., 2025). One label, different divisions of authority. The Jagged Frontier paper discussed in Chapter 6 points to this related qualitative work; I am using it to explain the workflow, not as a second independent test of productivity.

Vaccaro, Almaatouq, and Malone gave us another distinction that helped clean this up. Their meta-analysis separated **augmentation**, where the human does better with AI than without it, from **synergy**, where the human+AI combination beats whichever standalone actor was already better (Vaccaro et al., 2024). Across the literature they reviewed, human+AI combinations improved on humans alone on average, but the pooled comparison against the better standalone actor was negative. Those are different success criteria.

The radiology evidence made the integration problem concrete. Agarwal and colleagues recruited 227 professional radiologists. On the study's classification measure, AI alone outperformed most of the radiologists, yet displaying its predictions did not improve average diagnostic quality against the expert-derived standard. Under the study's estimated environment, selectively assigning cases to humans, AI, or assisted humans could outperform routinely showing AI predictions to everyone (Agarwal et al., 2023/2026).

A strong component can sit inside a weak combination. Integration is part of the system.

Direct assistance can also be excellent. In the April 2025 working-paper account of the Cybernetic Teammate field experiment, 776 Procter & Gamble professionals worked on real product-innovation challenges under individual/team and AI/no-AI conditions. Individuals with generative AI produced solution quality comparable to two-person human teams without AI in that studied environment, and AI use changed how participants crossed functional knowledge boundaries (Dell'Acqua et al., 2025).

The developer study from Model Evaluation & Threat Research (METR) measured something different: completion time on real issues in familiar repositories. Sixteen experienced developers worked on 246 real issues in repositories they knew well. With early-2025 AI tools allowed, tasks took 19% longer on average even though participants expected and later perceived a speedup (Becker et al., 2025).

Those findings do not cancel each other. They make the phrase `AI makes work faster` look silly without coordinates.

The original framework had run into the practical version of this problem. `Choose` was supposed to answer who should do what, while `Collaborate` described human-AI joint work. But if collaboration is only one possible allocation—alongside delegation, automation, routing, critique, escalation, or no direct interaction at all—then the two boxes are not clean peers. The underlying question survived perfectly well: **Who should do this part, under this setup, for the outcome we actually care about?** Useful question; bad box.

---

# 5. We fired the framework

The original framework did not fail because all five ideas became stupid. Decide where AI belongs, give it useful information, collaborate appropriately, check the result, and preserve what you learn: all of that still sounds sensible.

The problem was more specific and more damaging. The evidence stopped supporting the idea that **Choose, Ground, Collaborate, Verify, and Compound were five peer stages in that order.** By Saturday evening, September 5, the framework was retired as the project's organizing model. Not renamed, not expanded to six verbs, not quietly redrawn with curved arrows; retired.

## The boxes started stealing each other's jobs

`Collaborate` was already leaking into allocation. `Ground` sounded like something you did before work began, but persistent memory, stale assumptions, source updates, supersession, and handoffs kept happening after the work started because time continued to exist. `Compound` had absorbed durable state, learning, feedback, persistence, and whatever else sounded like `make the next round better`. Verification did not fit neatly at the end of a sequence either. The rest of the project would keep making that problem visible: checking sources during intake, review packets before execution, migrations before changing records, claims before publication, and prose after editing.

Earlier in the project we had written explicit **kill criteria**: conditions under which we agreed the framework should lose rather than be redefined until it could never be wrong. That mattered because a framework is almost impossible to kill if every counterexample earns a broader definition. `Collaborate includes delegation.` `Ground includes long-term memory.` `Verify includes deployment measurement.` `Compound includes whatever we forgot.` Keep doing that and the framework eventually explains the entire observable universe.

One of the recorded reasons to abandon the whole framework was explicit:

> **A simpler model explains the evidence just as well.**

The retirement decision applied that criterion to a concrete problem: collaboration was already one allocation choice, and compounding crossed the separate concerns of preserving information and changing the process in response to outcomes. Keeping both as peer stages added structure the evidence did not justify. The project-side autopsy judged that the simpler-model criterion had been met. A critic, given the frozen evidence and claim packet without the producer's replacement proposal, also recommended retiring the sequence.

Those paths were not magically independent evidence, and the critic did not become an oracle because it was blind. They were separate review conditions that converged on the same project decision: the five-stage sequence no longer deserved to organize the book.

**We fired the org chart. The employees stayed.** Collaboration, grounding, durable state, verification, and allocation still mattered. Their boxes did not.

## A replacement was already waiting

As we were considering whether to kill the five verbs, replacement candidates appeared. The producer-side synthesis liked something roughly like `Allocate / State / Evaluate / Adapt`. A blind critic produced something closer to `Allocate / Condition / Evaluate`.

Both were plausible. Neither had earned the right to become the new logo. So the project did the least satisfying thing a framework project can do: it left the replacement blank.

That restraint mattered because the next test made the uncertainty larger, not smaller.

## We attacked the evidence organization next

Killing a framework after looking at evidence collected under that framework leaves a nasty loophole. Maybe the framework lost fairly, or maybe it had already influenced what we searched for, which studies became evidence, and which gaps looked interesting. A critic can only challenge the evidence it receives; it cannot object to a paper that never entered the packet.

That became the **framework-blind experiment**. One condition asked what structure emerged from our reviewed evidence collection when the model was not shown the five verbs, any proposed replacement map, current claim names, or our earlier framework autopsy. A second condition started from the research question and searched outward for relevant literature the reviewed collection might have missed.

The clustering condition received 98 reviewed evidence records mapped into 73 pseudonymous source families. They covered empirical findings as well as technical frameworks, standards, documentation and limitations. One source could supply several records; this was not a collection of 98 separate papers or independent experiments. It produced fifteen clusters, ten cross-cutting relationships, six forced-fit warnings, no orphaned records, and an `ambiguous` judgment on whether one compact top-level map was warranted. In other words, it did not regenerate our five verbs, but it also did not hand us a superior three-box truth machine.

That is one of my favorite results because it is commercially useless. The evidence appeared layered and cross-cutting; several organizations were defensible; there was no new diagram for free.

The discovery condition hurt more. It found materially relevant studies outside the reviewed evidence collection. After checking those candidates against primary or first-party artifacts, we added evidence about assisted practice versus later unaided performance, individual versus collective outcomes, augmentation versus synergy, interface design, organizational effects, and strong positive results that prevented the project from becoming an anti-AI scrapbook.

Two new claim boundaries eventually became necessary: **better assisted performance does not by itself establish better later unaided performance**, and **individual or local gains do not by themselves establish collective or organizational improvement**.

This is where the project stopped being a framework book. The five verbs became history. What remained were overlapping empirical distinctions and design problems, which are harder to package but closer to what the evidence actually looked like.

If I were doing this again, I would use an early framework as a **searchlight, not a constitution**. Let it help you notice things, give it conditions under which it loses, and make sure the evidence can survive after the organizing diagram dies.

---

# 6. Better at what, exactly?

There is a fantastic way to prove an AI deployment worked: measure the thing it improved, stop measuring, and write `productivity` in the slide deck. I am being unfair, but only slightly.

The literature we reviewed was not measuring one thing called **AI productivity**. Researchers were measuring completion time, quality, correctness, assisted practice, later unassisted performance, collective diversity, diagnostic accuracy, task throughput, and other outcomes that can move in different directions. Once you see them diverge inside the same study, the measurement problem stops being a footnote.

## Better with the tool is not the same as better afterward

Bastani and colleagues ran a field experiment with nearly 1,000 high-school mathematics students, randomly assigning classrooms to different conditions. During practice, a standard GPT-4-based system improved grades by 48% relative to control, while a GPT-4 tutor supplied with teacher-designed hints and safeguards improved practice grades by 127% (Bastani et al., 2025).

If the evaluation ended there, the obvious headline would be **AI improved student performance**. Then the assistance went away.

On the later unassisted exam, the unrestricted-GPT group scored 17% worse than control. The guardrailed tutor largely removed that negative effect, but the study did not find an improvement over control on the later exam for the tutor condition. The interesting thing is not the caveat. It is that **assisted practice and later unaided performance were different measurements, and they moved differently**.

If you care what the person can do after the tool disappears, measure that.

## One person's win can be a different group-level tradeoff

Doshi and Hauser ran an experiment with 293 writers and 600 separate evaluators. Writers with access to GPT-4-generated story ideas produced stories that received higher average ratings on several creativity-related dimensions, especially among writers with lower baseline creativity scores. At the same time, the AI-assisted stories were more similar to one another than the human-only stories (Doshi & Hauser, 2024).

That is not a paradox. A writer can produce a story that judges rate more highly while the larger set of stories becomes less diverse. The individual and the collection are answering different questions.

The same mistake shows up when people move from a task result to an organizational claim. Evidence that one person completed one kind of task faster does not, by itself, tell you what happened to review burden, coordination, downstream maintenance, or total organizational output. The local result may still be excellent. It just has not answered the larger question yet.

## `AI works` needs coordinates

Changing the task alone can reverse the story. The Jagged Frontier experiment assigned 758 knowledge workers to conditions with or without GPT-4. On the selected inside-frontier consulting tasks, participants with AI completed 12.2% more tasks, took 25.1% less time on average, and produced higher-quality output than those without AI. On a task selected outside that frontier, AI use reduced correctness (Dell'Acqua et al., 2026).

Changing the population, workflow, or tools changes it again. METR found a slowdown in experienced developers working in familiar mature repositories. Cui and colleagues found positive pooled completed-task effects across different company developer experiments. Otis and colleagues found no statistically distinguishable positive average revenue/profit effect from an AI business assistant among 640 Kenyan entrepreneurs, while effects differed materially by baseline business performance, including worse outcomes for the lower-performing group (Otis et al., 2026).

There is no honest one-dimensional axis where all of these line up from `AI bad` to `AI good`. The useful sentence is more specific: **for this population, this assistance design changed this outcome relative to this comparison over this time horizon.** Then ask whether that is actually the outcome the decision cares about.

The question sounds almost childish: **Better at what, exactly?** I wish we had asked it more often before inventing the rest of the machinery, because the next question is whether all that machinery was worth the trouble.

---

# 7. The safeguards needed safeguards

By Sunday, the project had become complicated enough that we needed rules for the rules, which should make any reasonable person suspicious.

We had not built the machinery just because provenance sounded serious. The source/evidence/claim separation existed so a source correction did not silently smear across the whole manuscript. Frozen review packets existed so we could later tell what a reviewer actually saw. Versioned decisions and failed runs existed so a successor could distinguish `this lost` from `we forgot this ever happened`. Simple automated checks existed so broken references and malformed records could fail cheaply instead of waiting for a human to notice them.

Those controls did real work. They also created things that now needed maintenance, interpretation, and their own checks. That is where the autopsy became much more interesting.

A few hours earlier, the repository had mostly been a place to keep papers, evidence, claims, decisions, reviews, and the increasingly weird history of how we got from one to the next. Then one apparently simple problem showed up: every source had a `status`, and that one word was trying to answer several different questions at once.

Had we actually read the source? Was the version fixed or could it change tomorrow? Did we have an exact local copy? Was it a peer-reviewed paper, a preprint, documentation, or a repository? Were we allowed to redistribute the file when the repo eventually became public? Those are different facts, and stuffing all of them into one field had become a maintenance problem.

So we designed a cleaner **schema**, which is just a set of rules for how a kind of information is stored. Instead of one overloaded `status`, the new version would separate review state, version state, artifact availability, publication type, and rights. Five tidy boxes, all of them apparently more sensible than the old one.

There was one problem: by then we had 77 source records written under the old system. Changing the schema meant rewriting all 77. This was exactly the kind of moment where our methodology could either save us from a bad migration or become the reason we spent Sunday reorganizing metadata nobody had asked for.

Before changing the real records, ADAM stopped and gave me a bounded Astra job: try the conversion **without actually changing anything**. In software this is usually called a **dry run**. The idea is simple enough for a nonprogrammer: show me what would happen before you do it.

I ran it and brought the result back. The tooling worked, the tests passed, and the source files were untouched. Only 28 of the 77 records fit the proposed structure cleanly; forty-nine needed fresh judgment.

The reason mattered more than the count. We had separated one dumb box into five smarter boxes, but several facts still lived at different levels. `Reviewed`, for example, was not always a property of an entire source. We might have reviewed one exact copy of a paper for one specific evidence extraction without independently validating every claim in the paper. A version might belong to the PDF we actually read rather than the abstract idea of the paper. `Available` could mean we once saved the bytes locally, not that those bytes were still present. Rights could differ between metadata, a short excerpt, and the complete artifact.

In normal language, the new filing cabinet was prettier, but our stuff still did not fit in the drawers. ADAM did not tell Astra to squeeze the forty-nine awkward sources into the new categories. It changed the proposed structure instead.

**The software had passed. The proposal had lost.**

## Then the safeguards started creating failure surfaces of their own

The source migration was not an isolated case. As the weekend went on, almost every sophisticated control we added created another thing that could itself be configured incorrectly.

The framework-blind experiment is the funniest example because we were trying very hard to stop our own framework from influencing the test. We built a special version of the evidence collection that hid the five-stage framework, the claim names, and other project-specific clues. Then, while inspecting the setup, we discovered that the supposedly blind material still leaked information about the project. One prompt even told the model not to infer a hidden framework, which is a wonderfully efficient way to announce that there is a hidden framework.

The setup had other problems. One reproducibility check depended on the repository's current Git position. Make a legitimate new commit, and the historical experiment could fail because the repository had moved forward. A receipt intended to preserve history was accidentally demanding that history remain the present.

One validity rule also treated `did the model return the requested JSON shape?` too much like `did the research run produce a usable result?` The clustering condition needed structured JSON; the discovery condition needed a completed search with usable source receipts. Treating both conditions identically could reject useful discovery work for the wrong reason. Beautifully formatted JSON could still contain complete nonsense.

These were preflight repairs. The corrected prompts, corpus, and condition-specific validity rules were in place before the recorded live run on September 6. The results in Chapter 5 came from that run, after the corrections.

None of these failures meant the safeguards were useless. They meant safeguards have failure surfaces too. If I build a machine with twelve moving parts and proudly tell you it caught eleven mistakes, you are allowed to ask how many of those mistakes existed because I built a machine with twelve moving parts.

## Green was another dangerous word

The software side of the project later gave us an even cleaner version. We had built a small **semantic ledger**, which sounds grander than it was: a database-like layer connecting sources to the evidence we extracted, evidence to claims, claims to decisions, and those decisions to published output. The practical reason was simple. If one source changed, we wanted to know which conclusions depended on it instead of rereading everything.

The implementation had tests, and the automated checks were green. In plain language, `green` meant the checks we had written were passing.

Then a fresh takeover audit found two important properties we had not actually protected. A failed or exhausted run could lose the reason it had failed and drift toward a generic completed state. And a multi-step database update that was supposed to be all-or-nothing could save part of the operation before a later step failed.

Both bugs were fixed. The earlier green checks had not lied; they had answered the questions we had asked them. We had simply failed to ask two important questions.

That became uncomfortable because the manuscript had done essentially the same thing. Earlier reviewers correctly identified repetitive caveats, formulaic AI rhythm, and a weak ending. We made edits in response, and the project had receipts saying the criticism had been addressed. Then I read V2 as a book and found repetitive AI rhythm, a narrative that still dragged, and an ending that still did not resolve.

The review had found a defect and the edit had happened, but the repaired artifact still failed. That was not a software problem anymore. It was the same verification problem wearing prose.

## Generation got cheap before acceptance did

The manuscript history exposed another asymmetry that is easy to miss if you only look at how fast the drafts appeared.

ADAM could generate or revise a large amount of prose quickly. It could take a reader review, change a chapter, reorganize an argument, or produce another whole-book candidate much faster than I could read the resulting book. The production loop accelerated dramatically.

The acceptance loop did not.

I still had to listen to or read the manuscript at book scale and decide whether the story actually carried, whether I was bored, whether a section sounded like AI had polished the life out of it, whether a joke had become a tic, whether a technical explanation was worth the cognitive load, whether a revision fixed the defect instead of merely touching the sentence a reviewer complained about, and—most importantly—whether the book was telling the truth about what I had actually done.

That is not evidence that humans possess some magical faculty called `taste` and AI does not. It is a case observation about this project: **the manuscript became cheap to generate and change faster than it became cheap to judge.** Production and acceptance became different bottlenecks.

That distinction is one reason I do not count model-call volume, response length, or number of revisions as contribution. A thousand generated words can be rejected by one sentence: `that is not what happened.`

## The direct API calls were the cheap part

The framework-blind experiment gave us one clean model-cost receipt: the two planned API calls cost about **$1.48** at the list prices captured at the time. Looking a little wider, my direct API usage for September 6 and 7 totaled **$3.79**: 191,109 input tokens and 112,312 output tokens on September 6, then 44,515 input and 24,054 output on September 7. The $1.48 experiment estimate sits within that $3.79 usage period, not on top of it. Those charges and token counts cover direct API calls only; they do not include Codex usage.

I also had a **$20/month ChatGPT subscription**, which is a fixed account cost rather than a per-experiment charge. My Codex use came out of the daily and weekly allowances included in my plan. Additional credits would have cost extra, but I bought none for this work. Those allowances were limited enough that I repeatedly told ADAM not to burn them on work ChatGPT could already do. So `no extra invoice` did not mean `free resource`.

Those numbers are useful precisely because they show how little of the real cost they capture.

Somebody still had to prepare the evidence collection, check that the supposedly blind version was actually blind, debug the harness, read the results, decide whether the criticism mattered, inspect newly discovered studies, update evidence records, reconsider claims, rerun exact checks, keep the repository synchronized afterward, and read the manuscript again when the edits were supposedly finished. We did not measure most of that human attention prospectively.

So the honest result is not `$1.48`, `$3.79`, or `$23.79`. The honest result is that **we measured the machine better than we measured ourselves**, which is particularly annoying when the question is whether the machine was worth the burden.

If I repeated the project, I would measure human setup, review, interpretation, maintenance, and recovery time as the work happened. A cheap model call wrapped in two hours of careful human checking is not a two-dollar workflow.

## What actually earned its place

By then I was much less interested in maximum rigor than in **proportional rigor**: the amount of process should roughly match the cost of the failure you are trying to prevent or recover from. Version control helped because we kept changing our minds and needed to know what changed. A current-state note helped because chat summaries went stale. Keeping a source separate from what we claimed the source showed helped because otherwise citation drift became almost invisible. Preserving failed and superseded work helped because several later lessons depended on seeing the version that had lost.

Simple automated checks earned their place when the failure was simple enough to specify exactly. A broken link between records should be caught by software. A claim pointing at a nonexistent evidence record should not require a philosopher.

The heavier controls made sense only at particular boundaries. A blind review can be useful when framing contamination is the thing we specifically care about. A frozen packet can be useful when reviewer conditions need the same input. Dependency tracking can be useful when one changed source would otherwise force a giant manual re-audit. Those tools do not deserve to exist merely because they sound rigorous.

The question changed from **How do we make this project maximally inspectable?** to **What specific failure gets easier to catch or recover from if we add this thing?** If I cannot answer the second question, the process does not get to justify itself by looking serious.

That pushed us toward a more practical problem: after spending a weekend building all this machinery, what would I actually tell a normal person to keep?

---

# 8. What I would actually keep

The practical answer is pleasantly disappointing: you probably do not need most of our machinery. You do not need our exact claim ledger, frozen adversarial-review packets for ordinary work, a semantic dependency graph, or a database capable of explaining which sentence depended on which PDF at 4:12 on Saturday afternoon.

What I did keep was much less ambitious: **five questions I kept reaching for when something went wrong.**

Yes, I am aware that I just spent several chapters killing a five-part framework and have now returned carrying **five questions**. I distrust the coincidence too. These are not stages, they do not have an order, and I am not claiming the universe naturally divides this way. They are just the questions this project repeatedly made me wish I had answered sooner.

## What arrangement are we actually using?

Do not start with `human + AI`. Start with what actually happens. Who begins the task? What does the AI do? What does the human still do? Who can accept the result? Who handles uncertainty? What happens when they disagree? What are we comparing this arrangement against?

A perfectly adequate description might be:

> The AI writes a first draft from approved sources. A human owns the final answer. Claims that affect the decision have to point back to the source material. If the AI cannot support an important claim, the human resolves it.

That is already more useful than saying `human in the loop` because it tells you where failures can propagate and who has authority to stop them.

## What information is actually in control?

Having information somewhere is not the same as using the right information now. Which requirement is current? Which source version matters? What is merely history? What happens when a newer decision contradicts an older one? If the work moves into another chat tomorrow, what survives outside the conversation?

Brain Swap taught us this in the least glamorous way possible. The handoff summary was useful, but Git already contained newer project state. For durable facts about what had actually happened, the newer repository state had to win. Then I still had to restore parts of the operating arrangement that Git alone could not tell the new chat.

You do not need Git specifically. You need some durable place where current important state can outrank a stale summary.

## What does each check actually establish?

If the problem is malformed JSON, use a parser. If the problem is whether a number matches a table in a paper, compare it with the table. If the problem is whether a passage is understandable to a normal reader, a schema validator is not going to save you. If another model reviews the answer, ask what you expect it to catch and how you will judge whether it helped, instead of treating `second opinion` as a magic property.

And after fixing something, look at the fixed thing again. Projects accumulate enough process surprisingly quickly to confuse `an edit happened` with `the repair worked`.

## What outcome are we calling success?

`Productivity improved` is not specific enough. Did the task become faster? Was the output better? Did the person learn anything they could still do later without the tool? Did the individual improve while the team inherited more review work? Did the model produce more highly rated ideas while making the total set of ideas more similar?

Before deploying something important, I would force myself to finish one sentence:

> For **this group of people**, **this setup** should improve **this outcome** compared with **this alternative** over **this period of time**.

If that later becomes `AI transformed organizational productivity`, somebody should be able to point at the moment where the claim grew beyond the thing we actually measured.

## What would make us change the setup or conclusion?

What result would make us stop using the current arrangement? What level of review burden would erase the speed gain? What new evidence would force us to rewrite the conclusion? What tool change would make the old measurement stale? What would show that the local improvement never reached the outcome we actually cared about?

You do not need an elaborate protocol for every email draft. For consequential work, two or three conditions written down before you become attached to the answer can be enough.

## What does this look like in a normal project?

Suppose you want AI to produce a weekly research brief from a folder of approved reports. You could build a large autonomous research platform, or you could begin with something like this:

**Arrangement:** the AI drafts from the approved folder; a human owns final approval; important claims must point to the source passage or table they rely on.

**State:** one current requirements document controls the task; source files are versioned; replaced material stays archived but is clearly marked as replaced.

**Checks:** links and source files must resolve; important quantitative claims are compared with the cited source; human attention goes first to claims that could change the decision.

**Outcome:** reduce drafting time without increasing unsupported material claims. If analyst learning also matters, measure that separately.

**Change condition:** if verification time erases most of the gain, unsupported important claims become unacceptable, or a simpler workflow performs just as well, change the arrangement.

A shared folder, a document template, and a checklist can do all of that. The project should earn complexity by failing in ways the simpler version cannot handle.

## When complexity earns a trial

I would not promote a project through maturity levels. I would wait for symptoms.

- **If summaries keep going stale**, add a durable current-state note with an explicit `current`/`superseded` distinction.
- **If reviewers keep disagreeing because they saw different inputs**, freeze the input packet before adding more reviewers.
- **If a source correction makes you hunt manually through dozens of outputs**, dependency tracking has probably earned a trial.
- **If you keep finding that a paper exists but never reaches the conclusion that should depend on it**, separate source intake from reviewed evidence and make progression visible.
- **If maintenance of the control costs more than the failure it catches**, simplify or delete the control.

That is the closest thing I have to a rule for heavier machinery: let recurring pain buy the next piece.

## Okay, but what did *our* ridiculous version look like?

All of the talk about sources, evidence, and claims can make the repository sound more mystical than it is. The basic separation was simple. A **source** told us what work we were relying on. An **evidence record** captured one bounded thing that source actually showed. A **claim** combined several pieces of evidence into a conclusion we were willing to make. The **manuscript** explained that conclusion to a reader.

Here is a simplified adaptation of our real evidence record EVD-0001, rather than its exact stored schema:

```yaml
id: EVD-0001
source: Dell'Acqua et al., Jagged Technological Frontier
status: reviewed

what_the_source_showed: >
  In an experiment with 758 knowledge workers, participants given GPT-4
  on selected consulting tasks completed 12.2% more tasks, took
  25.1% less time on average, and produced higher-quality output than participants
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

That was not yet our conclusion. The next record, EVD-0002, came from the same study. On a task selected outside GPT-4's tested capability frontier, participants using AI were less likely to reach the correct solution (Dell'Acqua et al., 2026). These were two findings from one study. Keeping both stopped us from turning the first record into `AI makes consultants better at their jobs`. We could say it helped on the selected tasks and reduced correctness on another.

The METR study added a different setting and a different measure: completion time on real repository issues (Becker et al., 2025). We could not add its percentage to the consulting results or treat speed and correctness as one outcome. Alongside the other evidence, these records supported our narrower claim, CLM-0005: AI's effects should not be assumed to transfer uniformly across tasks, people, assistance designs, outcomes, or time horizons.

Testing a deployment locally was our proposed response to that uncertainty. The papers had not tested our whole workflow, and the two findings from the consulting study did not become independent replications because we put them in separate files.

Sources, evidence records, claims, and prose can fail differently. A source can change. An evidence extraction can be wrong. A claim can overreach even when each evidence record is accurate. The manuscript can misstate a perfectly good claim. Keeping the layers separate gives you somewhere specific to reopen the work instead of declaring the entire project either `trusted` or `broken`.

Later we tested whether those relationships could survive in a small durable software ledger. They could. That tells us the project could represent and trace its own structure in software; it does not tell us that every project should copy the schema.

Prompting still matters inside all of this. A bad prompt can ruin a task. A good one can dramatically improve it. But the best prompt in the world cannot make an old requirement current, make an unreviewed source reviewed, make a weak test cover behavior it never specified, turn individual speed into organizational improvement, or make a second model call independent by ceremonial declaration.

---

# 9. So what the hell did we learn?

The question that began this book was personal: which parts of the way I work with AI are actually any good? By the end of the weekend, the project could challenge its framework and evidence collection. Later, it preserved enough of the process for us to reopen the manuscript's account of what I had done. That gave me something more useful to think with than the flattering answer we started with.

## What changed in how I work?

Looking back in December at the projects I have worked on since that weekend, I apparently did not come away from it with an aversion to building elaborate shit around AI. I have been working on systems to make information more useful to agents, identify recurring AI failures, and catch problems before the output becomes somebody else's input. I still want the automation. I am much more interested now in what it takes to trust it.

I caused some of this project to go off the rails myself. I could ask ADAM for something unnecessarily complicated and it would quite happily build it. The source migration is a good example: the machinery could execute our proposal correctly, and the proposal was still bad. If I ask AI to write something in poor taste, the fact that it can produce it quickly does not make my taste any better.

When I can get another draft for almost nothing, my attention matters more. I still have to know what I am asking for, recognize what is wrong with the result, and decide whether it is worth keeping. How good I am at that depends in part on my experience and taste. I want to automate more of the work, but I have to decide which failures I can live with and which ones justify a check. The checks can fail too. I still cannot tell you that my particular habits are the most efficient way to work; we never made that comparison.

## What did we actually end up with?

Not proof that this is the right way to work with AI.

We ended up with one unusually documented case: this manuscript, a repository full of inspectable decisions and failures, preserved experiments and dead ends, a reconstruction of how three giant orchestrator chats actually moved the work, and a pile of anecdotes that can be checked against more durable receipts than my memory alone.

That is less than validation and more than vibes. It gives somebody else enough surface area to disagree specifically: this source was misread, this claim still overreaches, this scene misattributes the work, this control caught nothing worth its maintenance, this revision did not actually fix the prose. For a project that began with `maybe my own AI usage is fucked`, that is a useful thing to have produced.

## What is still unresolved?

A lot. We still do not know how to choose the best human/AI configuration across open-ended tasks, how much extra value one more reviewer adds across realistic professional artifacts, or how much durable external state different kinds of work actually need. We do not have enough long-horizon evidence about how assistance changes unaided human capability, organizational design, or collective output. We definitely did not prove that this methodology has positive net return on the time and money spent maintaining it.

Those are open questions, not bugs in the ending. A useful conclusion should make the unknowns sharper, not pretend they disappeared.

For me, the real test is whether these lessons remain useful on work that has nothing to do with writing a report about AI. If the only place *AI Work Autopsy* is useful is *AI Work Autopsy*, we have built a very ornate method for producing a book-shaped README. We have not run that transfer test yet, so I am not going to invent one for the ending.

## The thing I am keeping

I started this project looking for a framework. What I ended up trusting was a habit of making important decisions **revisable**.

> **If a decision matters, make it possible for reality to change it.**

That means saying what you think is happening clearly enough that it can lose, preserving enough evidence to know why it lost, and changing the work when the challenge wins. Sometimes that requires a database. Usually it requires much less.

This is still a selected reconstruction, written with AI. Making myself the person who occasionally interrupted the machinery could become its own flattering story. The account has to survive comparison with the records, including the awkward ones.

The repository remains private while this draft is reviewed. For publication I intend to make as much of the repository safely inspectable as possible, with a curated reader's guide to manuscript versions, decisions, experiment records, and selected, redacted case excerpts where they can be shared. Raw conversations and restricted source files are outside that promise. Until those materials are released, some case claims depend on private inputs; retained audits and hashes help trace them but do not let a reader inspect what has not been shared.

The old manuscript is among the records to keep. You should be able to judge whether this version fixed the defect or merely wrote a more charming explanation of it.

What survived was not a recipe for maximum AI. It was the habit of making consequential decisions inspectable enough to reopen and revisable enough to lose.

That is less neat than the diagram we started with. Good. The diagram was the first thing the autopsy killed.

---

# References

Agarwal, N., Moehring, A., Rajpurkar, P., & Salz, T. (2023; revised August 2026). **Combining Human Expertise with Artificial Intelligence: Experimental Evidence from Radiology.** NBER Working Paper 31422. DOI: 10.3386/w31422.

Bastani, H., Bastani, O., Sungu, A., Ge, H., Kabakcı, Ö., & Mariman, R. (2025). **Generative AI without guardrails can harm learning: Evidence from high school mathematics.** *Proceedings of the National Academy of Sciences*, 122(26), e2422633122. DOI: 10.1073/pnas.2422633122.

Becker, J., Rush, N., Barnes, B., & Rein, D. (2025). **Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity.** METR. arXiv:2507.09089v2 (July 25, 2025).

Chao, H., Bai, Y., Sheng, R., Li, T., & Sun, Y. (2026). **STALE: Can LLM Agents Know When Their Memories Are No Longer Valid?** arXiv:2605.06527v1 (May 7, 2026).

Cui, K. Z., Demirer, M., Jaffe, S., Musolff, L., Peng, S., & Salz, T. (2026). **The Effects of Generative AI on High-Skilled Work: Evidence from Three Field Experiments with Software Developers.** *Management Science*. DOI: 10.1287/mnsc.2025.00535.

Dell'Acqua, F., McFowland III, E., Mollick, E., Lifshitz, H., Kellogg, K. C., Rajendran, S., Krayer, L., Candelon, F., & Lakhani, K. R. (2026). **Navigating the Jagged Technological Frontier: Field Experimental Evidence of the Effects of Artificial Intelligence on Knowledge Worker Productivity and Quality.** *Organization Science*, 37(2), 403–423. DOI: 10.1287/orsc.2025.21838.

Dell'Acqua, F., Ayoubi, C., Lifshitz, H., Sadun, R., Mollick, E., Mollick, L., Han, Y., Goldman, J., Nair, H., Taub, S., & Lakhani, K. R. (2025). **The Cybernetic Teammate: A Field Experiment on Generative AI Reshaping Teamwork and Expertise.** NBER Working Paper 33641 (April 2025). DOI: 10.3386/w33641.

Doshi, A. R., & Hauser, O. P. (2024). **Generative AI enhances individual creativity but reduces the collective diversity of novel content.** *Science Advances*, 10(28), eadn5290. DOI: 10.1126/sciadv.adn5290.

Liu, N. F., Lin, K., Hewitt, J., Paranjape, A., Bevilacqua, M., Petroni, F., & Liang, P. (2024). **Lost in the Middle: How Language Models Use Long Contexts.** *Transactions of the Association for Computational Linguistics*. DOI: 10.1162/tacl_a_00638.

Otis, N. G., Clarke, R., Delecourt, S., Holtz, D., & Koning, R. (2026). **The Uneven Impact of Generative Artificial Intelligence on Entrepreneurial Performance: Evidence from a Field Experiment in Kenya.** *Management Science*. DOI: 10.1287/mnsc.2024.06909.

Randazzo, S., Lifshitz-Assaf, H., Kellogg, K. C., Dell'Acqua, F., Mollick, E. R., Candelon, F., & Lakhani, K. R. (2025). **Cyborgs, Centaurs and Self-Automators: The Three Modes of Human-GenAI Knowledge Work and Their Implications for Skilling and the Future of Expertise.** Harvard Business School Working Paper 26-036 (December 2025 revision). DOI: 10.2139/ssrn.4921696.

Vaccaro, M., Almaatouq, A., & Malone, T. (2024). **When combinations of humans and AI are useful: A systematic review and meta-analysis.** *Nature Human Behaviour*, 8, 2293–2303. DOI: 10.1038/s41562-024-02024-1.

Xu, W., Zhu, G., Zhao, X., Pan, L., Li, L., & Wang, W. Y. (2024). **Pride and Prejudice: LLM Amplifies Self-Bias in Self-Refinement.** *Proceedings of ACL 2024*. DOI: 10.18653/v1/2024.acl-long.826.

Yu, B., Zhu, Y., He, P., & Kang, D. (2025). **UTBoost: Rigorous Evaluation of Coding Agents on SWE-Bench.** *Proceedings of ACL 2025*. DOI: 10.18653/v1/2025.acl-long.189.

Zhang, H., Cui, Z., Chen, J., Wang, X., Zhang, Q., Wang, Z., Wu, D., & Hu, S. (2025). **Stop Overvaluing Multi-Agent Debate—We Must Rethink Evaluation and Embrace Model Heterogeneity.** arXiv:2502.08788v3 (June 21, 2025). DOI: 10.48550/arXiv.2502.08788.

## Project records

The historical session analysis covers ADAM 1–3. The December manuscript revisions continued in ADAM 4.

The manuscript also relies on the project's source records, evidence records, claim ledger, decisions, experiments, reviews, audits, Git history, and private ADAM conversation exports as **case evidence about this project**. Those records do not function as external empirical proof about AI-assisted work generally. In an evidence record, `reviewed` means the relevant source representation was inspected for that extraction; it does not mean every claim in the source was independently validated.

The following links locate the principal case receipts in the private working repository for this review edition. Public companion navigation and permitted excerpts still require a separate release pass.

- **Dates and division of work:** [weekend chronology](https://github.com/Artsen/ai-work-autopsy/blob/a0d51861ecc50621baf730bdc34baf9575b65e23/research/audits/ORCHESTRATOR-WEEKEND-CHRONOLOGY.md), [interaction and attribution reconciliation](https://github.com/Artsen/ai-work-autopsy/blob/a0d51861ecc50621baf730bdc34baf9575b65e23/manuscript/v3/V3.1-CASE-ATTRIBUTION-RECONCILIATION.md), and [retained operating handoff](https://github.com/Artsen/ai-work-autopsy/blob/a0d51861ecc50621baf730bdc34baf9575b65e23/handoffs/AGENT-HANDOFF-2026-09-07.md).
- **The failed V2 account:** [historical manuscript](https://github.com/Artsen/ai-work-autopsy/blob/bbf7fc78ebc023452ffa7177d60f788347112f15/manuscript/v2/AI-WORK-AUTOPSY-V2-DRAFT.md). Its chronology error and its AI/pronoun disclosure both remain visible.
- **Framework retirement:** [criteria before the decision](https://github.com/Artsen/ai-work-autopsy/blob/30d50d4c69068fd2b3fb834ae9d30ed342f27c0b/research/framework-kill-criteria.md) and [DEC-0009](https://github.com/Artsen/ai-work-autopsy/blob/a0d51861ecc50621baf730bdc34baf9575b65e23/decisions/DEC-0009-retire-five-verb-framework.md).
- **Reviewer comparison:** [EXP-0008 frozen adjudication and coding links](https://github.com/Artsen/ai-work-autopsy/blob/a0d51861ecc50621baf730bdc34baf9575b65e23/experiments/EXP-0008/analysis/adjudication-v1.md). Counts describe one adjudicator's grouping of the responses.
- **Framework-blind run:** [pre-live validity rules](https://github.com/Artsen/ai-work-autopsy/blob/a0d51861ecc50621baf730bdc34baf9575b65e23/experiments/EXP-0009/trial-validity.md), [recorded run manifest](https://github.com/Artsen/ai-work-autopsy/blob/a0d51861ecc50621baf730bdc34baf9575b65e23/experiments/EXP-0009/results/api/20260906T212012Z-adf6e1fc/manifest.json), and [adjudication](https://github.com/Artsen/ai-work-autopsy/blob/a0d51861ecc50621baf730bdc34baf9575b65e23/experiments/EXP-0009/analysis/EXP-0009-adjudication.md).
- **The evidence-to-claim example:** [CLM-0005 and its supporting evidence](https://github.com/Artsen/ai-work-autopsy/blob/a0d51861ecc50621baf730bdc34baf9575b65e23/research/claims/CLM-0005-ai-effects-are-conditional.md).
- **The December reflection:** [author statement and editorial context](https://github.com/Artsen/ai-work-autopsy/blob/a0d51861ecc50621baf730bdc34baf9575b65e23/manuscript/v3/V5-PUBLICATION-REPAIR-AUTHOR-REFLECTION-AND-WRITING-AUDIT-2026-12-13.md). This is later personal testimony, separate from the September event record.
