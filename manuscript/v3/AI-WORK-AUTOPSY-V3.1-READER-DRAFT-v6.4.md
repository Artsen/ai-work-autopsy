# AI Work Autopsy

## A weekend of researching AI-assisted work with AI, and what survived when the project started checking itself

*The investigation ran from September 4 to 6, 2026. The writing, reconstruction and review continued through December.*

### Okay, what the hell did we just do?

Late in the weekend, after we had built enough research machinery to make a small compliance department feel underdressed, I asked ChatGPT a very simple question:

> **what has happened, what did we do, what did we learn, what did we change, what is left, and what is next**

I genuinely wanted to know. By then the project had a GitHub repository full of papers, evidence records, claims, decisions, experiments, adversarial reviews, failed runs, and automated checks that reran whenever important files changed. We had killed the framework the project started with, questioned how we'd picked the evidence, handed the work between giant ChatGPT sessions, and somehow reached the point where a conversation about using AI had its own software validation pipeline.

The human steering it was asking the AI to explain what the fuck we had learned.

That's where I should have started the first two versions of this book. They made it sound as if I had designed a formal research protocol, executed it carefully, and documented the result. I had chatted with ChatGPT until the conversation grew a research system around itself.

A couple of days before that late-weekend question, I had started with something much less serious:

> **if i were to write a book about AI useage based on how you and i work together what would it be about?**

ChatGPT gave me a pretty good answer, which turned out to be the first problem. It said the interesting thing was not prompt tricks but the larger system around the prompt: context, evidence, iteration, tools, constraints, memory, multiple perspectives, and human judgment. It proposed pillars, a maturity model, and a title like *Beyond Prompting*. I could already see the PDF.

There is a whole genre of AI advice where somebody uses the tool constantly, becomes unusually good at making it do what they want, and eventually decides that personal compatibility with a stochastic software product has qualified them to name a methodology. I was standing suspiciously close to that genre myself, so my next response was:

> **fair, its very possible my own useage of AI is fucked and should improve**

That sentence changed the project. I did not want a book explaining why my habits were secretly brilliant. I wanted to know which parts survived contact with outside evidence, what researchers had already learned, which things I was overconfident about, and whether we were about to spend a weekend rediscovering “give the model context” and acting like we had split the atom.

*I use AI constantly. I think I have gotten pretty good at it. Which parts of what I am doing are actually any good?* That gave us permission to use my workflow as a specimen instead of a success story. If something I liked turned out to be dumb, good. If somebody else had already solved a problem we were congratulating ourselves for noticing, I wanted that in the record too.

The first research pass made the original answer worse in the useful way. AI could produce large gains on one task and a loss on an adjacent one. Experienced developers could expect and perceive a speedup while recorded completion times showed a slowdown. Large context windows did not guarantee reliable use of everything inside them. And the deeper we looked, the less convincing *human + AI* became as a description of one stable way of working.

So we revised the answer. That is where the five verbs came from:

> **Choose → Ground → Collaborate → Verify → Compound**

Remember, we'd already done the research pass. This was the **fixed** answer. *Choose* dealt with the fact that AI performance was uneven. *Ground* meant giving it useful information, which was already proving considerably harder than giving it lots of information. *Collaborate* sounded like the way I worked, going back and forth with these things all day. *Verify* was in there because I kept getting beautifully formatted wrong answers. *Compound* addressed a problem I already had. How do you stop relearning the same context, decisions, corrections, and failures every Tuesday?

Five words and one arrow chain. It was annoyingly good, so we built a repository around it.

### The conversation grew an exoskeleton

The private GitHub repo began as a second brain. The ChatGPT Project could hold conversations and a curated set of documents, but the work was already threatening to become larger than any one chat could reliably carry. I wanted a place to version the manuscript, preserve sources and decisions, keep consequential failures somewhere durable, and eventually make enough of the process public that a reader could inspect how the thing had been made.

I did not want the final disclosure to be “AI was used in the preparation of this document”, which tells you almost nothing. I wanted somebody to be able to inspect the commits, rejected ideas, reviews, sources, experiments, changes of mind, and places where either the AI or I had confidently done something stupid. The book could tell you what survived; the repo could show you the bodies.

I also gave the project a tonal reference that had very little to do with modern AI publishing. I grew up liking old hacker and phreak zines: ugly text files, bad ASCII art, juvenile jokes, and articles that nevertheless respected the reader enough to show the mechanism. That was closer to what I wanted than a corporate whitepaper: technical when precision matters, informal when it does not, skeptical of bullshit, willing to implicate itself, and useful enough that somebody else can open the hood.

The repository grew fast. Sources became separate from the evidence we extracted from them. Evidence became separate from the larger claims we were willing to make. Decisions got their own records. Losing arguments stayed in there too. Over the weekend those records helped us narrow claims, preserve invalid runs, question the value of another AI reviewer, and stop a bad migration before it touched the source files. One of the casualties was the five-verb framework itself.

**We killed the answer we already thought we had fixed.**

### I was not sitting there operating a research protocol

If you read the finished repository without the conversations that produced it, you can get a very flattering and very wrong impression of me. The repo contains claim ledgers, decision records, frozen review packets, experiment manifests, source-state audits, exact software checks, and enough formal vocabulary to make it look as if I sat down Friday night and said:

> First, I shall freeze a bounded research question and define its falsification conditions.

I did not. I chatted with ChatGPT. I would ask what we should do next, throw it a paper, say something smelled wrong, ask whether we were rebuilding shit somebody else had already made, complain about using up my Codex allowance on work ChatGPT could do itself, or paste back the result of a local command.

Then the ChatGPT session would disappear into tools for a while. It might inspect GitHub, compare current state with a handoff, edit files, open or merge work, design a test, check whether a claim actually had the support we thought it did, or stop because the next step required my local machine. When local work was needed, it gave me a bounded command or a prompt for Astra, the GPT-6 Astra model running in the Codex extension for VS Code. I ran it and brought back the receipt. The orchestrator then decided what that result changed.

I eventually named the giant project-level ChatGPT conversations **ADAM 1**, **ADAM 2**, and **ADAM 3** so I could tell them apart.

When I say **I**, the observation, mistake, preference, or decision was mine. **ADAM** means I can attribute an action to the orchestrator. **We** is the irritating middle category where the result genuinely emerged from the interaction.

When there's any doubt, I want you to be able to ask four questions. **Who noticed the problem? Who broke it into pieces? Who did each piece? Who decided what the result meant?**

The studies in this book tell you what researchers found under particular conditions. The conversations and the repository tell you what happened here. Something weird happening between me and ADAM can illustrate a problem. It takes considerably more evidence to tell you it's going to happen to you.

AI helped research a book about working with AI, build checks around that research, review the prose, and reconstruct the conversations after I rejected an AI-written manuscript for misrepresenting the AI-assisted process.

There's your disclosure paragraph. I hope that cleared things up.

So let me show you what happened.

---

# 1. The turn was bigger than the message

If I showed you one of my prompts and one of ADAM's answers, how much of the work would you be looking at?

A lot of the time I would type something offensively small like:

> **Okay my dude, take a wheel**

and then nothing visible would happen for a while. Behind the answer box, the orchestrator might inspect GitHub, check issues, compare current state with a handoff, edit files, open or merge work, decide what dependency came next, and only then return with a response explaining what it had already done.

In that particular episode, ADAM 2 finished a review of prior work, merged the pull request, closed the issue, opened a branch to fix how we tracked sources, and revised a proposal. Then it stopped. The next job needed my local checkout.

My visible contribution to that interval was twenty-six characters of management wisdom.

I can tell you who typed the message. To tell you who decided what to do next, you need the message *before* it. ADAM 2 had already laid out the next job and explained when it would need me again. I gave it the go-ahead. Hang on to that distinction. We'll come back to the job in Chapter 7.

## The finished repository makes the human look much more methodical

A decision record has context, alternatives, evidence, caveats, reconsideration triggers, and review history. An experiment has a question, controls, validity rules, success conditions, kill conditions, and a run receipt. Once those artifacts exist, it is easy to read history backward and imagine somebody conceived the whole apparatus in that language.

Usually I didn't. My side of the interaction sounded more like *this seems wrong*, *are we rebuilding shit somebody already made?*, *why are we paying for this?*, or *what the fuck did we actually learn?* Some of those interruptions changed the direction of the work. Some were late. Some were wrong.

One of the clearest examples came from our early adversarial-review work. We were comparing supposedly blind and informed AI reviews by copying frozen packets into fresh ChatGPT windows. I eventually asked how much of that setup we controlled. A fresh product window still had things we could not see or reproduce from the pasted packet alone. So I suggested moving the review into the API, where we could at least record exactly what **we** supplied and how the call was configured.

That is what the API experiment bought us. We could freeze the packet, log the model and reasoning settings, preserve raw outputs, and know much more precisely what entered each reviewer call. It made the review setup cleaner and easier to inspect.

It did **not** make the reviewers independent. Two cleanly separated calls can still share the same model family's habits, training influences, easiest-to-notice criticisms, or blind spots. The API gave us a better receipt for the review condition. It did not give the second reviewer a different brain.

The prior-art audit began similarly. We had become very good at building machinery around sources, review, and provenance when I finally asked the engineering question that should usually come before more architecture: **has somebody already built this shit?** That casual question became a bounded search across adjacent systems and research practices. I did not design the search protocol; I changed what ADAM thought the next problem was.

## Short prompts were not small tasks

The ADAM 2 export is sequential enough to quantify the shape of this without pretending word count equals intellectual contribution. Across 32 human-to-ADAM turn pairs, the median human turn was 58 words and the median visible ADAM response was 757 words. Twelve of the 32 human turns were 25 words or fewer; several were things like `Great! Now what?`, `Sounds good, please continue`, and `nice lets keep going!`.

ADAM 3 showed the same basic shape. Across 36 visible human-to-ADAM pairs, the median human turn was 37.5 words and the median visible ADAM response was 566 words; fourteen human turns were 25 words or fewer. ADAM 1 is messier to treat as a simple sequence because its export history has ordering and coverage problems, so I am not pretending all three chats can be dropped into one clean chart without qualification.

A rough coding of ADAM 2 put 13 of my 32 turns in “returning a local/execution receipt” and seven in “continue/delegate/approve.” Those are one person's judgments about what the messages were doing. Try estimating my share of the thinking from them. Do I get more credit for pasting a page of terminal output than I do for asking why the hell we're running it?

The API example gives you some idea how slippery that arithmetic gets. I raised the problem with the review setup. ADAM designed the experiment. A local worker could execute it, I could return the result, and ADAM could decide what changed. I could still reject the interpretation afterward.

## Sometimes my highest-value contribution was being annoying

The API-harness debugging episode is the purest example. We wanted to validate the controlled-review harness, but the API kept throwing bare 400 errors. ADAM isolated SDK behavior, endpoint behavior, model IDs, request shapes, service tiers, environment variables, project routing, raw HTTPS, and other increasingly credible suspects. Local tooling built diagnostics; I ran them; we generated a respectable little pile of failure receipts.

Then I wrote:

> **so embarrassingly, it was me that fucked the pooch, i couldnt paste my api key with ctrl+v so i tried right click instead lol**

I had entered the key wrong.

The operator was embarrassed. The useful question for the next run was which of those diagnostics were worth keeping after I learned how to paste.

The trouble with knowing what a check tells you came up in less funny places. A review could correctly identify a manuscript defect without the edit fixing it. A paper could exist in the repository without being active in the synthesis that needed it. A handoff could summarize yesterday accurately and still be stale today. A test could pass while testing the wrong property.

## The human could reject the decomposition too

ADAM would sometimes build a beautiful formal object and I would respond, approximately, **what the fuck are you talking about?** Late in the weekend I asked it to explain what had happened, what we had learned, what had changed, what was left, and what came next because the repository had become more legible to a validator than the investigation had become to me.

In V2 I finally had a sentence I could put my finger on.

> **Then we spent months trying to prove it.**

The core investigation had taken a weekend. That was a plain chronology error. The more subtle problem sat in its tidy account of how the project unfolded:

> **Because AI was helping build the argument, we created ways for the argument to lose**

V2 openly acknowledged that AI had helped research, critique, code, and write the work. It even defined *we* as the mixed human/model process. But that disclosure did not tell you who had turned a vague concern into a protocol, or how much of the formal sequence only became visible afterward. In that earlier delegation episode, I supplied the go-ahead; ADAM chose and broke down the next work. Reading the finished records backward made my role look much more methodical than it had been.

I rejected that account. Human oversight in this project often looked less like approving every step and more like periodically saying: **No. That is not what happened. That is not what I meant. That is not worth the cost. That is not understandable. That is not actually fixed.**

Sparse oversight can miss things. Ours did. It is still a more accurate description than pretending I was the meticulous protocol operator the repository makes me look like.

In a single stretch of work I could go from setting the direction, to carrying messages between two machines, to being the guy who threw out the result. Look at just one of those turns and you can tell three completely different stories about who's running this thing.

That's why I want the turns on either side of the prompt.

---

# 2. What can a second reviewer catch?

The first time we tried to make the project more trustworthy, we did the obvious thing: we asked another AI to review it. If one model can make a mistake, have a second model check the first one. Use a fresh chat if you are feeling rigorous; use a different model if you are feeling fancy; put three agents in a room and call it a council if you are feeling ceremonial.

What do I get for the second call? Ideally, a mistake the first one missed. We were using AI critics to review AI-produced claims about AI-assisted work, so I had a fairly immediate interest in the answer.

## A cleaner execution environment did not create independence

The API comparison gave us a result we could inspect. We ran ten reviews of the same claim with one model configuration, recorded as GPT-5.6 Sol/high: five received the evidence packet alone, and five also received the project's explanation of its reasoning. All ten recommended revision. In the recorded coding, eight criticisms appeared in every response.

Extra context changed some of what they criticized. All five informed reviews objected to treating our working principles as additional empirical evidence; none of the blind reviews did. The extra material gave the reviewer something else to inspect. That was useful without establishing that we had created an independent judge.

We had one task and one adjudicator's coding. Nobody independently replicated that coding. We could compare what the reviews said. Which condition was more accurate, and how often the reviewers made the same errors, were still open questions.

The research gave us concrete reasons to keep that boundary. Xu and colleagues tested self-evaluation and self-refinement across six LLMs and found that models tended to favor their own generations; self-refinement could improve fluency and understandability while amplifying self-bias, without necessarily improving the intended task metric (Xu et al., 2024). In tests by Zhang and colleagues, a group of AI agents could burn through a lot more computing power debating each other and still do no better than a single model. When the researchers mixed models in the same debate, scores improved on average over debates that used one model at a time (Zhang et al., 2025).

I had a much better reason to use another reviewer if I could explain what the last one was likely to miss.

## A test can be perfectly objective and still be incomplete

Software gave us a cleaner version of the same lesson. I like exact tests because they are cheap, repeatable, and refreshingly uninterested in whether the prose around them sounds confident. JSON either parses or it does not. A hash either matches the bytes or it does not. A unit test either sees the behavior it was written to see or it does not.

The catch is in that last sentence.

UTBoost's audit of the SWE-Bench coding benchmark identified 36 task instances with insufficient tests. After improving both test coverage and the parser that interpreted test logs, the researchers identified a combined 345 erroneous patch results previously marked as passing across SWE-Bench Lite and Verified (Yu et al., 2025). Some tests missed the behavior that mattered; elsewhere the evaluation pipeline misread the results. Neither problem required a hallucinating test.

That is a useful mental model for the rest of the book. A citation checker can verify that a citation exists without telling you whether the paper supports the sentence. A source hash can prove which bytes were reviewed without proving we interpreted them fairly. A human editor can verify that every reviewer comment received an edit and still fail to notice that the revised manuscript is boring as shit.

Hand somebody this book and ask, “Who did the work?” Then hand somebody else the conversations and the commit history and ask the same question.

If I get two different answers, I've got a paragraph to go find.

---

# 3. Git knew more than the handoff

On Sunday we had to replace the ChatGPT conversation running the project.

I called the handoff **Brain Swap** because apparently “new orchestrator session” was not dramatic enough for me. ADAM 2 opened with:

> **Brain swapped. I checked Git before trusting the handoff, and the handoff was already slightly stale.**

The handoff was not garbage. It described the active research lane, what had been decided, and what was supposed to happen next. But it froze a view of the project while the project kept moving. By the time ADAM 2 arrived, Git already contained newer controlled-review results and a branch state beyond the handoff's checkpoint. The successor did the boring correct thing: it read the current repository before obeying the summary.

There was an uglier reason not to treat the chat tail as durable state. When one of these giant sessions hit ChatGPT's practical message limit, the interface could start complaining that I needed a new chat while still appearing to accept a few more messages. After leaving and reopening the session, some of that visible tail could disappear from the export. Those last turns were exactly where we were trying to explain how the next ADAM should take over. I cannot mechanically prove the exact missing-message count for every session, but I saw enough of the behavior to stop trusting the cliff. The operational lesson was simple: commit consequential state **before** the session is dying, not in the last gasps after it tells you to move.

Then I found the other half of the problem. ADAM 2 had recovered what the project **contained** but still did not completely understand how we were supposed to work: when it should operate directly, when I should run something locally, when a task justified using the Codex allowance, and which outputs should not be treated as independent evidence merely because another model touched them. I had to restore that operating context conversationally.

Brain Swap exposed two different state problems at once. Git could answer **What has happened?** It could not, by itself, fully answer **What matters for this task right now?** or **How are we supposed to work together?**

## Context is doing too much work as a word

AI people use *context* the way normal people use *stuff*: prompt context, long context, retrieved context, memory context, project context, agent context, context engineering. In this project I eventually needed at least three separate questions: **what state exists, what state is active for this task, and what happens when active state conflicts?**

Research on long-context use and persistent memory made those distinctions less philosophical. Liu and colleagues found that model performance on several long-context tasks changed depending on where relevant information appeared in the input (Liu et al., 2024). The exact curves belong to the models they tested, but the basic warning is durable: accepting a huge context window is not the same thing as using every part of it equally well.

STALE tested a different failure. It created conflict scenarios where newer observations invalidated older information and then asked downstream questions that depended on the update. Evaluated memory systems could retrieve newer evidence and still continue to accept stale premises (Chao et al., 2026). Finding the update and letting the update win are different operations.

That was exactly the kind of distinction Brain Swap had made visible in ordinary project work. A summary can exist. The repository can contain newer state. The system can retrieve both. Something still has to decide which one controls what happens next.

## The paper that was already there

A later framework-blind discovery run surfaced a software-developer paper by Cui and colleagues. We checked the repository and found that the paper already had a source record. The file existed, but it had not moved into the reviewed-evidence path that controlled the relevant synthesis.

Cui and colleagues reported three randomized company field experiments with 4,867 developers. Their pooled analysis found a positive completed-task effect among developers using the AI tool, with noisy experiment-level results and larger adoption/gains among less-experienced developers in that setting (Cui et al., 2026). It mattered to us because it pushed against any temptation to turn the slowdown among experienced developers in Chapter 6 into “AI slows developers”.

The embarrassing part was that our search for papers we'd missed had found one *in our own repository*.

When somebody now says “the AI had the information”, I want to know what that means. Was it available? Retrieved? Current? Allowed to outrank stale state? Had it even entered the part of the workflow whose decisions were supposed to depend on it? Those are different failure modes, and calling all of them “context failure” hides what you need to fix.

For persistent AI-assisted work, the practical question is not just what information can be stored. It is **which state is allowed to control the next decision**.

---

# 4. Human + AI is not one treatment

At some point during the weekend I gave ADAM one of the most important practical constraints in the project:

> **lets make sure we only use astra when we need to (i gotta pay to use it :'( )**

Astra was useful. It had access to my local checkout, private files, hashes, scripts, credentials, and mechanical work the chat could not perform. Using it for work ADAM could do directly consumed part of my included Codex allowance. So the configuration changed: ADAM kept GitHub-side reasoning, sequencing, and safe edits whenever it could; Astra became the local hands for work that genuinely required local or private execution; I became the bridge when the environments could not talk directly.

I had a limited allowance and two tools capable of doing some of the same work. That was enough to change who did what.

## The plus sign hides the system

Look at the plus sign in *human + AI*. That's where somebody has stuffed the entire job description.

Maybe the AI writes and the human edits. Maybe the human writes and the AI critiques. Maybe the model only ranks cases and sends the uncertain ones to a person. Maybe it retrieves evidence, proposes options, automates the easy cases, or does most of the task and asks for help only when something goes sideways. Those are different systems hiding behind the same plus sign.

It is a little like reporting an experiment as **person + vehicle**. The result probably depends on whether the vehicle is a bicycle, a forklift, or a city bus, and whether the person is driving it or standing in front of it.

Two later additions helped explain the problem. Vaccaro's meta-analysis entered the reviewed collection after the framework's retirement on September 5; Randazzo's study entered during the September 11 manuscript revision. They sharpened the explanation of a decision we had already made.

In a working paper, Randazzo and colleagues examined how 244 Boston Consulting Group (BCG) consultants used generative AI across a problem-solving workflow. What could all be described loosely as “human in the loop” broke into three observed modes: tightly interwoven **Cyborgs**, human-directed **Centaurs**, and more heavily delegated **Self-Automators**. Their useful distinction was not the cute names. It was who decided **what** needed to be done and who decided **how** it got done (Randazzo et al., 2025). One label, different divisions of authority. The Jagged Frontier paper discussed in Chapter 6 points to this related qualitative work; I am using it to explain the workflow, not as a second independent test of productivity.

Vaccaro, Almaatouq, and Malone gave us another distinction that helped clean this up. Their meta-analysis separated **augmentation**, where the human does better with AI than without it, from **synergy**, where the human+AI combination beats whichever standalone actor was already better (Vaccaro et al., 2024). Across the literature they reviewed, human+AI combinations improved on humans alone on average, but the pooled comparison against the better standalone actor was negative. Those are different success criteria.

The radiology evidence made the integration problem concrete. Agarwal and colleagues recruited 227 professional radiologists. On the study's classification measure, AI alone outperformed most of the radiologists, yet displaying its predictions did not improve average diagnostic quality against the expert-derived standard. Under the study's estimated environment, selectively assigning cases to humans, AI, or assisted humans could outperform routinely showing AI predictions to everyone (Agarwal et al., 2023/2026).

Getting a good prediction and figuring out when to put it in front of somebody are two separate problems.

At Procter & Gamble, researchers tried changing the size of the team. In the April 2025 working paper on the Cybernetic Teammate experiment, 776 professionals tackled product-innovation challenges alone or in pairs, with or without AI. Individuals with AI produced solutions comparable in quality to those of two-person teams without it (Dell'Acqua et al., 2025). Here the interesting comparison was between two ways of staffing the same task.

That was the problem with two of my five verbs. *Choose* was supposed to settle who should do what. *Collaborate* described one possible answer. So did delegation, routing an uncertain case to a person, or leaving the AI out of it entirely.

**Who should do this part, under this setup, for the outcome we care about?** Useful question. Bad box.

---

# 5. We fired the framework

By Saturday evening, September 5, I could still make a perfectly sensible case for every verb on the diagram. Decide where AI belongs, give it useful information, figure out how to work with it, check the result, and hang on to what you learn. I'd give somebody that advice today.

The part I couldn't defend was the drawing. **Five jobs of equal standing, in that order.** That evening the project formally retired the sequence as its organizing model.

## The boxes started stealing each other's jobs

*Collaborate* was already leaking into allocation. *Ground* sounded like something you did before work began, but persistent memory, stale assumptions, source updates, supersession, and handoffs kept happening after the work started because time continued to exist. *Compound* had absorbed durable state, learning, feedback, persistence, and whatever else sounded like “make the next round better”. By the time we were supposed to get to *Verify*, we'd have already checked the sources and the review packet.

An early reviewer had asked what it would take for us to give up on the framework. ADAM 1 wrote down explicit **kill criteria**. I am very glad those existed, because you can keep a framework alive almost indefinitely with a decent vocabulary. “Collaborate includes delegation.” “Ground includes long-term memory.” “Verify includes deployment measurement.” “Compound includes whatever we forgot.” Keep doing that and the framework eventually explains the entire observable universe.

Here was one way the whole thing could lose.

> **A simpler model explains the evidence just as well.**

The project's own assessment found it could explain just as much with fewer boxes. Put collaboration under allocation. Separate remembering something from changing what you do in response to it. A critic got the same frozen evidence and claims without seeing the project's proposed replacement. It also recommended retiring the sequence.

The two reviews shared a packet. If we'd stacked the deck when we picked the evidence, both reviewers could have been looking at the same lousy hand.

**We fired the org chart. The employees stayed.**

## A replacement was already waiting

There were already applicants for the vacancy. The project had a four-part candidate, *Allocate / State / Evaluate / Adapt*. The critic came up with something closer to *Allocate / Condition / Evaluate*.

The decision record kept four problems open. Who gets the work? What information guides it? How do we check the result? What do we measure and change once it's in use? It left the job of organizing the book vacant.

I could pick a new diagram later. First I wanted to know how much of the old one we'd baked into the evidence.

## We attacked the evidence organization next

A critic can object to the way you've read a paper. How's the critic supposed to know which papers you left out? What had the five verbs led us to look for in the first place?

That became the **framework-blind experiment**. One condition asked what structure emerged from our reviewed evidence collection when the model was not shown the five verbs, any proposed replacement map, current claim names, or our earlier framework autopsy. A second condition started from the research question and searched outward for relevant literature the reviewed collection might have missed.

The clustering condition received 98 reviewed evidence records mapped into 73 pseudonymous source families. They covered empirical findings as well as technical frameworks, standards, documentation and limitations. One source could supply several records; this was not a collection of 98 separate papers or independent experiments. It produced fifteen clusters, ten cross-cutting relationships, six forced-fit warnings, no orphaned records, and an *ambiguous* judgment on whether one compact top-level map was warranted. In other words, it did not regenerate our five verbs, but it also did not hand us a superior three-box truth machine.

That is one of my favorite results because it is commercially useless. The evidence appeared layered and cross-cutting; several organizations were defensible; there was no new diagram for free.

The discovery condition hurt more. It surfaced relevant studies outside the reviewed collection. In a separate follow-up, ADAM 2 checked candidates against primary or first-party material and added evidence on learning, group outcomes, combinations of people and AI, interface design, and organizational effects. I brought back the local review results. ADAM 2 judged which claims needed to change. Some of the additions were strong positive results that kept the project from becoming an anti-AI scrapbook.

Two new claim boundaries eventually became necessary: **better assisted performance does not by itself establish better later unaided performance**, and **individual or local gains do not by themselves establish collective or organizational improvement**.

I could have put the verbs on the cover and written a chapter about each one. Which chapter gets the kid who did better on the practice problems with AI and worse on the exam without it?

If I were doing this again, I would use an early framework as a **searchlight, not a constitution**. Let it help you notice things, give it conditions under which it loses, and make sure the evidence can survive after the organizing diagram dies.

---

# 6. Better at what, exactly?

ADAM could get me a new draft of this book faster than I could read the old one. If you wanted to demonstrate an impressive productivity gain, I'd suggest timing the part where ADAM writes.

Now start the clock in the same place and stop it when I'm willing to put my name on the book.

I wish I'd timed that one.

I kept running into versions of that problem in the papers. You could change the answer just by moving the finish line. In one study all you had to do was wait for the exam.

## Then the assistance went away

Bastani and colleagues ran a field experiment with nearly 1,000 high-school mathematics students, randomly assigning classrooms to different conditions. During practice, a standard GPT-4-based system improved grades by 48% relative to control, while a GPT-4 tutor supplied with teacher-designed hints and safeguards improved practice grades by 127% (Bastani et al., 2025).

If I were selling the software to the school board, that's where I'd end the presentation.

On the later exam the students worked without AI. The unrestricted-GPT group scored 17% worse than control. The guardrailed tutor largely removed that disadvantage. The researchers found no statistically significant gain over control on the exam for the tutor group.

If I'm picking a tool to help somebody study, the number I'm most interested in is the one from the day they can't use it.

## What happened to everybody else's story?

Doshi and Hauser ran an experiment with 293 writers and 600 separate evaluators. Writers with access to GPT-4-generated story ideas produced stories that received higher average ratings on several creativity-related dimensions, especially among writers with lower baseline creativity scores. At the same time, the AI-assisted stories were more similar to one another than the human-only stories (Doshi & Hauser, 2024).

You can prefer the story in front of you and still wish the next one were a little less like it. You'd have a hard time spotting that second effect if you only ever graded one writer at a time.

The same mistake shows up when people move from a task result to an organizational claim. Evidence that one person completed one kind of task faster does not, by itself, tell you what happened to review burden, coordination, downstream maintenance, or total organizational output. The local result may still be excellent. It just has not answered the larger question yet.

## Where, for whom, and compared with what?

Changing the task alone can reverse the story. The Jagged Frontier experiment assigned 758 knowledge workers to conditions with or without GPT-4. On the selected inside-frontier consulting tasks, participants with AI completed 12.2% more tasks, took 25.1% less time on average, and produced higher-quality output than those without AI. On a task selected outside that frontier, AI use reduced correctness (Dell'Acqua et al., 2026).

Then there are the developers who thought they were saving time. Model Evaluation & Threat Research (METR) studied 16 experienced developers working through 246 real issues in repositories they knew well. With early-2025 AI tools available, tasks took 19% longer on average. The developers had expected a speedup. Afterward, they still thought they'd had one (Becker et al., 2025).

Remember the Cui paper sitting in our repository? Across those company experiments the pooled result was positive for tasks completed. Finishing more tasks and taking longer on a familiar issue are different measurements, made with different people in different settings. Neither result gives you a speed estimate for your team.

Even an average for a single population can hide who lost. Among 640 Kenyan entrepreneurs, Otis and colleagues found no statistically distinguishable positive average effect of an AI business assistant on revenue or profit. The results varied with prior business performance. Lower-performing entrepreneurs did worse with the tool (Otis et al., 2026).

A useful result tells me who was doing the work, what help they got, what changed, what the comparison was, and how long anybody bothered to watch.

Back to the book. At the list prices we recorded, the two calls in the framework-blind experiment cost about **$1.48**. How much of my Sunday did I spend figuring out whether to believe the results? I couldn't tell you.

---

# 7. The safeguards needed safeguards

By Sunday, the project needed rules for the rules, which should make any reasonable person suspicious.

The first few were easy to justify. Keeping a source separate from a claim made it possible to correct one without silently changing the other. A frozen packet let me check what a reviewer saw. Saving the decisions that lost meant the next ADAM could tell the difference between “we tried this” and “nobody thought of it.” Software could catch a broken reference before somebody wasted an afternoon following it.

Then there was the matter of the filing cabinet.

## What happened after those twenty-six characters?

Remember the job ADAM 2 handed back to me in Chapter 1? By the time I gave it the go-ahead, it had already told me where it was going.

Every source in the repository had a field called `status`. One possible value was `canonical`. Sounds official as hell. Try figuring out from that one word whether I have the PDF.

I'd asked another ChatGPT session to look at the repository cold. It suggested splitting the field into four. Had the source been reviewed? Was the version pinned down? Did we have a copy? Was it a peer-reviewed paper, a preprint, documentation, or something else? ADAM 1 wrote up the proposal.

ADAM 2 wanted a fifth. Even if I had a copy of the paper, was I allowed to give you one?

ADAM 2 added rights to the proposed **schema**, the rules for how the information would be stored. One overloaded field had become five tidy ones.

There were 77 source records in the old format. I could see how to spend the rest of my Sunday.

ADAM 2 stopped there and gave me a job for Astra. Try the conversion and leave the original records alone. Programmers call this a **dry run**.

I ran it through Astra and brought the result back. The tooling worked. The tests passed. The source files were untouched.

**Twenty-eight of the 77 records fit. Forty-nine needed fresh judgment.**

You might suspect the new rights field. Look at the saved results. Thirty records had an unresolved rights question. Every one of those thirty had at least one *other* unresolved field. Ignore the rights column and you're still stuck with the same forty-nine.

The proposal put all five answers on the source. Take “reviewed.” Somebody might have checked a particular table in a particular PDF to support one sentence in this book. How much of the paper have they vouched for? And if a revised PDF appears tomorrow, which copy gets the checkmark? “Available” had a similar problem. A record showing that somebody saved the file in September tells you very little about whether I can open it today.

The filing cabinet was prettier, but our stuff still didn't fit in the drawers. ADAM 2 changed the proposal. A second dry run tested the revised rules.

**The software had passed. The proposal had lost.**

## How to tell a blind reviewer what it's blind to

The framework-blind experiment produced my favorite example of a safeguard creating work for itself.

To see what a model would make of the evidence without our framework, ADAM 2 prepared a version that hid the five verbs, the claim names, and other clues. Then it caught clues in the setup itself. One prompt told the model not to infer a hidden framework.

Hell of a way to let somebody know you've hidden a framework.

ADAM 2 removed the hint and tightened the masking. I brought back the local check on the revised material.

The setup had other problems. One reproducibility check depended on the repository's current Git position. Make a legitimate new commit, and the historical experiment could fail because the repository had moved forward. A receipt intended to preserve history was accidentally demanding that history remain the present.

One validity rule also treated “did the model return the requested JSON shape?” too much like “did the research run produce a usable result?” The clustering condition needed structured JSON; the discovery condition needed a completed search with usable source receipts. Treating both conditions identically could reject useful discovery work for the wrong reason. Beautifully formatted JSON could still contain complete nonsense.

These were preflight repairs. The corrected prompts, corpus, and condition-specific validity rules were in place before the recorded live run on September 6. The results in Chapter 5 came from that run, after the corrections.

If I build a machine with twelve moving parts and proudly tell you it caught eleven mistakes, you are allowed to ask how many of those mistakes existed because I built a machine with twelve moving parts.

## Green was another dangerous word

I'd suggested turning the project into an automated research tool. On Monday, September 7, the project got a small SQLite prototype of the **semantic ledger**. That's a grand name for a way of following the connections from a source to the evidence taken from it, on to claims and decisions, and eventually into the manuscript. If a paper changed, I wanted to know which conclusions I had to reopen.

The implementation had tests. They were green when ADAM 3 took over.

In its first reply ADAM 3 pointed out that an exhausted run could slip into a completed state if the caller left out the reason it had stopped. In its next reply it reported another problem. A database update that was supposed to happen all at once could save the first part, fail halfway through, and leave the first part in place.

Both bugs got fixed. All the earlier green checks had told us was that the software could answer the questions in the tests. Two important questions were missing.

I knew the editorial version of that little green checkmark. Reviewers had complained about repetitive caveats, a formulaic AI rhythm, and a weak ending. ADAM 3 rewrote the manuscript. There was a record of the work. Then I sat down to read V2.

Here's how my notes on the introduction started.

> **0. BORING**

## Generation got cheap before acceptance did

Unfortunately, I still had to read the next draft. Remember the clock from Chapter 6? It was still running.

It takes a while to hear a joke turn into a tic, notice where the story drags, decide how much technical explanation a reader will put up with, and figure out whether an AI has polished the life out of the prose. Some of the worst offenders read beautifully. They just weren't what happened.

One of the things I'd underestimated was how much work there is in saying *yes*.

I can reject a thousand words with “that is not what happened.” To accept the next thousand I might have to go back through the conversations, check a few commits, and read the chapter on either side to see if the whole thing still makes sense.

## The direct API calls were the cheap part

The framework-blind experiment gave us one clean model-cost receipt: the two planned API calls cost about **$1.48** at the list prices captured at the time. Looking a little wider, my direct API usage for September 6 and 7 totaled **$3.79**: 191,109 input tokens and 112,312 output tokens on September 6, then 44,515 input and 24,054 output on September 7. The $1.48 experiment estimate sits within that $3.79 usage period, not on top of it. Those charges and token counts cover direct API calls only; they do not include Codex usage.

I also had a **$20/month ChatGPT subscription**, which is a fixed account cost rather than a per-experiment charge. My Codex use came out of the daily and weekly allowances included in my plan. Additional credits would have cost extra, but I bought none for this work. Those allowances were limited enough that I repeatedly told ADAM not to burn them on work ChatGPT could already do. Adding a whole month of ChatGPT to two days of API usage gives you $23.79 and no particular reason to call that the cost of the project.

Those numbers are useful precisely because they show how little of the real cost they capture.

Somebody still had to prepare the evidence collection, check that the supposedly blind version was actually blind, debug the harness, read the results, decide whether the criticism mattered, inspect newly discovered studies, update evidence records, reconsider claims, rerun exact checks, keep the repository synchronized afterward, and read the manuscript again when the edits were supposedly finished. We did not measure most of that human attention prospectively.

I know a lot about $1.48 worth of that weekend. I know far less about what it cost me to check the results. **We measured the machine better than we measured ourselves.**

If I repeated the project, I would measure human setup, review, interpretation, maintenance, and recovery time as the work happened. A cheap model call wrapped in two hours of careful human checking is not a two-dollar workflow.

## What earned its place

By then I was much less interested in maximum rigor than in **proportional rigor**: the amount of process should roughly match the cost of the failure you are trying to prevent or recover from. Version control helped because we kept changing our minds and needed to know what changed. A current-state note helped because chat summaries went stale. Keeping a source separate from what we claimed the source showed helped because otherwise citation drift became almost invisible. Preserving failed and superseded work helped because several later lessons depended on seeing the version that had lost.

Simple automated checks earned their place when the failure was simple enough to specify exactly. A broken link between records should be caught by software. A claim pointing at a nonexistent evidence record should not require a philosopher.

The heavier controls made sense only at particular boundaries. A blind review can be useful when framing contamination is the thing we specifically care about. A frozen packet can be useful when reviewer conditions need the same input. Dependency tracking can be useful when one changed source would otherwise force a giant manual re-audit. Those tools do not deserve to exist merely because they sound rigorous.

The question changed from **How do we make this project maximally inspectable?** to **What specific failure gets easier to catch or recover from if we add this thing?** If I cannot answer the second question, the process does not get to justify itself by looking serious.

After watching all of this, you might reasonably want to know how much of it you're supposed to do on Monday morning.

---

# 8. What I would keep

You can probably get through Monday without a database capable of explaining which sentence depended on which PDF at 4:12 on Saturday afternoon.

I kept coming back to **five questions**.

Yes, five.

I told you we fired the org chart. I owe you an explanation of where the employees went.

*Choose* swallowed *Collaborate*. Working side by side with a model is one way of dividing up a job. *Ground* picked up the part of *Compound* about what information to keep around for next time. The rest of *Compound* went into deciding when to change the setup. What counts as a win got a question of its own.

And *Verify*? I ran the test through Astra, ADAM changed the proposal, and back it went for another test, all before a single source record moved. Good luck putting that in a box marked “Step 4.”

If you want to call the questions a framework, fair enough. The nice thing about a list of questions is I can start with whichever one I can't answer.

## Who does what?

Who starts the job? What does the AI do? Who can accept the result? Who handles uncertainty? When the model and the person disagree, who wins? How would you do the job without this arrangement?

For a writing assignment, this might be enough.

> The AI writes a first draft from approved sources. A human owns the final answer. Claims that affect the decision have to point back to the source material. If the AI cannot support an important claim, the human resolves it.

Now I know who gets the phone call when the citation doesn't say what the document claims it does.

## Which information is in control?

Having information somewhere is not the same as using the right information now. Which requirement is current? Which source version matters? What is merely history? What happens when a newer decision contradicts an older one? If the work moves into another chat tomorrow, what survives outside the conversation?

After Brain Swap, Git outranked the handoff on what had already happened. When it came to who was supposed to run what, the new chat still needed me.

You do not need Git specifically. You need some durable place where current important state can outrank a stale summary.

## What does each check establish?

If the problem is malformed JSON, use a parser. If the problem is whether a number matches a table in a paper, compare it with the table. If the problem is whether a passage is understandable to a normal reader, a schema validator is not going to save you. If another model reviews the answer, ask what you expect it to catch and how you will judge whether it helped, instead of treating “second opinion” as a magic property.

Then look at the thing you fixed. I can show you a pull request that says the ending got rewritten. You're going to have to read the ending to tell me whether it got any better.

## What outcome are we calling success?

“Productivity improved” is not specific enough. Did the task become faster? Was the output better? Did the person learn anything they could still do later without the tool? Did the individual improve while the team inherited more review work? Did the model produce more highly rated ideas while making the total set of ideas more similar?

Before deploying something important, I'd make myself finish this sentence.

> For **this group of people**, **this setup** should improve **this outcome** compared with **this alternative** over **this period of time**.

If that later becomes “AI transformed organizational productivity”, somebody should be able to point at the moment where the claim grew beyond the thing we measured.

## What would make us change the setup or conclusion?

What result would make us stop using the current arrangement? What level of review burden would erase the speed gain? What new evidence would force us to rewrite the conclusion? What tool change would make the old measurement stale? What would show that the local improvement never reached the outcome we cared about?

You do not need an elaborate protocol for every email draft. For consequential work, two or three conditions written down before you become attached to the answer can be enough.

## What does this look like in a normal project?

Suppose you want AI to produce a weekly research brief from a folder of approved reports. Start with the fourth question.

**Success.** I want the brief on my desk sooner, with no increase in important claims the sources can't support. Time the whole job, including review, and compare it with the old way. If the analyst is supposed to learn something in the process, check that separately.

**Who does what?** The AI drafts. An analyst signs off. The analyst also gets to send it back or throw it out.

**Which information wins?** The current instructions and approved reports control the draft. Keep superseded reports in the archive, out of the working folder.

**What do we check?** Software can tell us whether the links open. The analyst compares important claims with the passages and tables they came from, starting with anything that could change a decision.

**What would change the plan?** If the analyst spends all the time saved on drafting hunting down questionable claims, try giving the AI a smaller job. Have it find the relevant passages and let the analyst write the brief. Time that version too.

A shared folder, a document template, and a checklist can do all of that. The project should earn complexity by failing in ways the simpler version cannot handle.

## When complexity earns a trial

Here are the failures I'd wait for before building more of it.

- **If summaries keep going stale**, add a durable current-state note with an explicit `current`/`superseded` distinction.
- **If reviewers keep disagreeing because they saw different inputs**, freeze the input packet before adding more reviewers.
- **If a source correction makes you hunt manually through dozens of outputs**, dependency tracking has probably earned a trial.
- **If you keep finding that a paper exists but never reaches the conclusion that should depend on it**, separate source intake from reviewed evidence and make progression visible.
- **If maintenance of the control costs more than the failure it catches**, simplify or delete the control.

I have a weakness for the phrase “it would be really cool if.” I've started wanting an example of the last time I needed the thing.

## Okay, but what did *our* ridiculous version look like?

All of the talk about sources, evidence, and claims can make the repository sound more mystical than it is. The basic separation was simple. A **source** told us what work we were relying on. An **evidence record** captured one bounded thing that source showed. A **claim** combined several pieces of evidence into a conclusion we were willing to make. The **manuscript** explained that conclusion to a reader.

Here's a simplified version of the project's first evidence record, `EVD-0001`.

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

That was not yet our conclusion. The next record, `EVD-0002`, came from the same study. On a task selected outside GPT-4's tested capability frontier, participants using AI were less likely to reach the correct solution (Dell'Acqua et al., 2026). These were two findings from one study. Keeping both stopped us from turning the first record into “AI makes consultants better at their jobs”. We could say it helped on the selected tasks and reduced correctness on another.

The METR study added a different setting and a different measure: completion time on real repository issues (Becker et al., 2025). We could not add its percentage to the consulting results or treat speed and correctness as one outcome. Alongside the other evidence, these records supported our narrower claim, `CLM-0005`: AI's effects should not be assumed to transfer uniformly across tasks, people, assistance designs, outcomes, or time horizons.

Testing a deployment locally was our proposed response to that uncertainty. The papers had not tested our whole workflow, and the two findings from the consulting study did not become independent replications because we put them in separate files.

Suppose somebody points out an error in this chapter. I can go back and ask where it first showed up. Did the paper change? Did we copy the wrong number? Was the number right but the claim too broad? Or did I manage to screw up a perfectly defensible claim when I tried to make the sentence more interesting? Each answer sends me to a different place to fix it.

Prompting still matters inside all of this. A bad prompt can ruin a task. A good one can dramatically improve it. But the best prompt in the world cannot make an old requirement current, make an unreviewed source reviewed, make a weak test cover behavior it never specified, turn individual speed into organizational improvement, or make a second model call independent by ceremonial declaration.

---

# 9. So what the hell did we learn?

I started with a personal question. Which parts of the way I work with AI are any good?

Apparently the part where I make it possible for somebody to tell me I'm full of shit is worth keeping.

## What changed in how I work?

Looking back in December, I seem to have survived the weekend with my enthusiasm for building elaborate systems around AI completely intact. While there was still a manuscript to finish, I suggested to ADAM 2 that we turn the whole operation into an autonomous research tool.

I still want the automation. I also have a better idea of what I'm willing to let go wrong. In December I set up a shared troubleshooting journal so AI agents could leave each other notes about things they'd tried. I wanted them to check in every three hours. I also wanted to avoid building a whole goddamn enforcement system for a notebook.

The instructions say to check every three hours if the agent can schedule it, and to check when it's active otherwise. An agent might miss a message. I can live with that. I was considerably less relaxed about the prospect of rewriting 77 source records on a bad assumption.

That's a choice I can point to. I can't tell you whether I'd have made it differently in August, or whether the journal saves more work than it creates.

When I can get another draft for almost nothing, my attention matters more. I still have to know what I'm asking for, recognize what's wrong with the result, and decide whether it's worth keeping. How good I am at that depends in part on my experience and taste.

## The sentence I approved

On December 15 I approved a version of this book with the following sentence in Chapter 7.

> So we designed a cleaner **schema**, which is just a set of rules for how a kind of information is stored.

Claude read that proof without access to the private repository and had a question about the second word.

Who was “we”?

You know the answer now. A reviewer suggested four fields. ADAM 1 wrote up the proposal. ADAM 2 wanted a fifth. I gave it the go-ahead and came back with the results of the test. By the last chapter I'd managed to turn the same episode into an example of me asking ADAM to build something unnecessarily complicated.

I gave you the rule for catching that mistake in the opening of the book. Then I read the book and approved it.

## What it costs to say yes

In Chapter 2 I asked what I got for the second call. This time I got a very good question. It took a reader who couldn't see a single commit to get us to go back and look at one.

Claude came from a different model family and had a different job. It was reading the proof as an editor after I'd signed off on it. One good catch can't tell me which of those differences mattered.

Generation got cheap before acceptance did. I still can't tell you how much one more reviewer is worth on the next job, which parts of that job to hand over, or how much history you'll need to keep. I don't even know whether the time I spent maintaining this project's records paid for itself.

The test I care about now is whether any of this helps somebody finish work that has nothing to do with writing a book about AI. If the only place *AI Work Autopsy* is useful is *AI Work Autopsy*, we've built a very ornate method for producing a book-shaped README.

That's why I want to keep the old manuscripts. Put V2, the draft I approved in December, and the one you're reading side by side. You get to decide whether I fixed the problem or just wrote a more charming explanation of it.

> **If a decision matters, make it possible for reality to change it.**

On paper, that's even neater than five boxes and a handful of arrows. In practice, it meant reopening a book I'd already approved over a two-letter word.

The diagram was the first thing the autopsy killed.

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

The historical session analysis covers ADAM 1–3. The December manuscript revisions continued in ADAM 4. Claude reviewed the V6.2 and V6.3 proofs without access to the private repository. ChatGPT checked the attribution against project records, recounted the first migration audit, and helped revise the text and illustrations.

The manuscript also relies on the project's source records, evidence records, claim ledger, decisions, experiments, reviews, audits, Git history, and private ADAM conversation exports as **case evidence about this project**. Those records do not function as external empirical proof about AI-assisted work generally. In an evidence record, `reviewed` means the relevant source representation was inspected for that extraction; it does not mean every claim in the source was independently validated.

These links point into the private working repository. A public companion will need a separate review of permissions and privacy. I intend to share a guide to the manuscript versions, decisions, experiments, and selected redacted excerpts where I can. That promise excludes the raw conversations and restricted source files. Until readers can inspect the supporting material, some case claims depend on private records.

- **The wording in Chapter 9** comes from the [approved December 15 manuscript](https://github.com/Artsen/ai-work-autopsy/blob/f3e896a9819fb97d5b50f5d0e48ce62a615e2646/manuscript/v3/AI-WORK-AUTOPSY-V3.1-READER-DRAFT-v6.2.md#L361). The [first review](https://github.com/Artsen/ai-work-autopsy/blob/f3e896a9819fb97d5b50f5d0e48ce62a615e2646/reviews/REV-0001-zero-context-adversarial-review.md), [change to the proposal](https://github.com/Artsen/ai-work-autopsy/commit/ef51b48c384c51a801c244e7d66feef4a3c544ac), and [read-only trial](https://github.com/Artsen/ai-work-autopsy/blob/4226d5bc3fc5fd2b86492b866cd4c53c8f5f8506/research/audits/DEC-0007-source-state-dry-run.json) document the proposal and its test. The first trial left 49 sources with at least one unresolved field. Each source counted once, however many fields were open. All 30 sources with unresolved rights also had at least one other unresolved field.

- **Dates and division of work:** [weekend chronology](https://github.com/Artsen/ai-work-autopsy/blob/a0d51861ecc50621baf730bdc34baf9575b65e23/research/audits/ORCHESTRATOR-WEEKEND-CHRONOLOGY.md), [interaction and attribution reconciliation](https://github.com/Artsen/ai-work-autopsy/blob/a0d51861ecc50621baf730bdc34baf9575b65e23/manuscript/v3/V3.1-CASE-ATTRIBUTION-RECONCILIATION.md), and [retained operating handoff](https://github.com/Artsen/ai-work-autopsy/blob/a0d51861ecc50621baf730bdc34baf9575b65e23/handoffs/AGENT-HANDOFF-2026-09-07.md).
- **The failed V2 account:** [historical manuscript](https://github.com/Artsen/ai-work-autopsy/blob/bbf7fc78ebc023452ffa7177d60f788347112f15/manuscript/v2/AI-WORK-AUTOPSY-V2-DRAFT.md). Its chronology error and its AI/pronoun disclosure both remain visible.
- **Framework retirement:** [criteria before the decision](https://github.com/Artsen/ai-work-autopsy/blob/30d50d4c69068fd2b3fb834ae9d30ed342f27c0b/research/framework-kill-criteria.md) and [DEC-0009](https://github.com/Artsen/ai-work-autopsy/blob/a0d51861ecc50621baf730bdc34baf9575b65e23/decisions/DEC-0009-retire-five-verb-framework.md).
- **Reviewer comparison:** [EXP-0008 frozen adjudication and coding links](https://github.com/Artsen/ai-work-autopsy/blob/a0d51861ecc50621baf730bdc34baf9575b65e23/experiments/EXP-0008/analysis/adjudication-v1.md). Counts describe one adjudicator's grouping of the responses.
- **Framework-blind run:** [pre-live validity rules](https://github.com/Artsen/ai-work-autopsy/blob/a0d51861ecc50621baf730bdc34baf9575b65e23/experiments/EXP-0009/trial-validity.md), [recorded run manifest](https://github.com/Artsen/ai-work-autopsy/blob/a0d51861ecc50621baf730bdc34baf9575b65e23/experiments/EXP-0009/results/api/20260906T212012Z-adf6e1fc/manifest.json), and [adjudication](https://github.com/Artsen/ai-work-autopsy/blob/a0d51861ecc50621baf730bdc34baf9575b65e23/experiments/EXP-0009/analysis/EXP-0009-adjudication.md).
- **The evidence-to-claim example:** [CLM-0005 and its supporting evidence](https://github.com/Artsen/ai-work-autopsy/blob/a0d51861ecc50621baf730bdc34baf9575b65e23/research/claims/CLM-0005-ai-effects-are-conditional.md).
- **The December reflection:** [author statement and editorial context](https://github.com/Artsen/ai-work-autopsy/blob/a0d51861ecc50621baf730bdc34baf9575b65e23/manuscript/v3/V5-PUBLICATION-REPAIR-AUTHOR-REFLECTION-AND-WRITING-AUDIT-2026-12-13.md). This is later personal testimony, separate from the September event record.
