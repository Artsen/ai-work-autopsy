# AI Work Autopsy

## A weekend of researching AI-assisted work with AI, and what survived when the project started checking itself

John Crafts

*The investigation ran from September 4 to 6, 2026. The writing, reconstruction and review continued through December.*

### Okay, what the hell did we just do?

On Sunday afternoon I pasted 132 lines from my PowerShell window into ChatGPT. The first word of its reply was “Done.”

By the second paragraph we had “15 overlapping clusters, zero orphans” and an “ambiguous” verdict on whether “the corpus warrants a compact ontology.”

At six o'clock that evening I had a follow-up question.

> **what has happened, what did we do, what did we learn, what did we change, what is left, and what is next**

I was supposed to be steering this thing. I was asking the AI to explain what the fuck we'd learned.

On Friday night I'd asked it a much easier question.

> **if i were to write a book about AI useage based on how you and i work together what would it be about?**

ChatGPT gave me eight pillars, a maturity model, and a working title, *Beyond Prompting: How Advanced AI Users Actually Work*.

I could already see the PDF.

I'd love to give ChatGPT shit for the pillars. The next six words in my prompt were “what would the main pillars be.”

The plan was a thirty- to fifty-page whitepaper you could download in exchange for your email address. I'd figured out how I was going to distribute my advice before I'd figured out whether you should take it.

I got around to that in my second message.

> **fair, its very possible my own useage of AI is fucked and should improve**

I asked ChatGPT to dig through the research. I didn't particularly want to spend a weekend rediscovering “give the model context” and acting like we'd split the atom.

I ended that same message by offering to sign up for other people's whitepapers and upload the PDFs for ChatGPT.

ChatGPT found a paper from Model Evaluation & Threat Research (METR). The 16 experienced developers in the study figured having AI available had cut their time by 20%. That was their estimate *after* they'd done the work.

The tasks where they were allowed to use AI took 19% longer on average (Becker et al., 2025).

How the hell would I know if I was doing the same thing?

ChatGPT took another pass at the outline. Eight pillars became five verbs.

> **Choose → Ground → Collaborate → Verify → Compound**

I liked it. *Choose* meant deciding whether I wanted AI doing a particular job in the first place. *Ground* meant giving it the information it needed. *Collaborate* sounded like the way I worked, going back and forth with these things all day. *Verify* was in there because I kept getting beautifully formatted wrong answers.

For *Compound*, ChatGPT had me at “Don't relearn the same lesson every Tuesday.”

This was the **fixed** answer. We'd already gone looking for reasons the first one might be wrong.

### The conversation grew an exoskeleton

About an hour after I asked ChatGPT what my book would be about, I was ready to start writing it.

> **okay you have access to my github, make the repo now lets start this bitch**

I wanted a private GitHub repository so I could change a sentence on Sunday and still see the stupid thing it said on Saturday. I also wanted to be able to work backward from that sentence to the part of the paper that had convinced me it was true.

A few minutes later I told ChatGPT I wanted to make the repository public after the book came out. You could go through the commits yourself. I even offered to publish the conversation we were having, with one small qualification.

> (well maybe not this one because people will know how terrible i am)

That was in the same sentence.

I grew up reading hacker and phreak zines. You'd open a plain text file and some guy would be showing off with ASCII art. Underneath it he'd explain exactly how he'd built the damn thing he was writing about. I described the writing to ChatGPT as “almost mean, but informative.”

I wanted you to be able to see where I screwed up. If a paper had changed my mind, you ought to be able to find the paper, see what I'd said before I read it, and decide for yourself whether I'd understood a word of it. The book could tell you what survived. The repo could show you the bodies.

By Saturday evening you could find the five verbs in the repository, right alongside the decision to retire the diagram.

**We killed the answer we already thought we had fixed.**

![A weekend, not months. Selected project milestones in Eastern time, not to scale. September 4, 2026: repository initialized at 23:18. September 5: early evidence and integrity work, five-verb framework retired at 17:57. September 6: Brain Swap at 11:21–11:37, migration dry run at 12:57, framework-blind experiment merged at 17:50 and omitted evidence intake at 19:09. September 7: the SQLite prototype enters the repository. The week brings V2, its rejection and the reconstruction. December 13–14: V5 accepted and publication repairs prepared. December 15: John approved V6.2 and the front cover. Another reader questioned the attribution in Chapter 7. Calendar span is not measured human work time.](../graphics/v6.7/outlined/01-weekend-timeline.svg)

<details><summary>Read as text</summary><dl><dt>September 4–6</dt><dd>The repository began on Friday at 23:18 Eastern. The five-stage sequence was retired on Saturday at 17:57. On Sunday came the handoff at 11:21–11:37, migration audit at 12:57, experiment merge at 17:50 and evidence intake at 19:09.</dd><dt>September 7–11</dt><dd>The SQLite prototype arrived on Monday, September 7. John rejected V2 that week and the reconstruction began.</dd><dt>December 13–15</dt><dd>John accepted V5, then approved V6.2 and the cover on December 15. A reader asked John about the wording in Chapter 7. The dates mark events. Total labor hours are unknown.</dd></dl></details>

### Who's “we”?

The first two drafts of this book made me sound like the guy who'd designed the whole research project. I can see how that happened. If you read the finished repository first, you could easily picture me sitting down on Friday night and saying something like this.

> First, I shall freeze a bounded research question and define its falsification conditions.

You've seen what I said.

I had three enormous ChatGPT conversations to keep straight, so I named them **ADAM 1**, **ADAM 2**, and **ADAM 3**. The one running the project at any given time was the *orchestrator*.

When a job had to run on my computer, ADAM would sometimes write a prompt for Astra, the GPT-6 Astra model running in the Codex extension for VS Code.

ADAM 2 wrote the commands in those 132 lines I pasted on Sunday. Just above them it said, “No Astra. Run this yourself in the PowerShell session where your API key already works.”

I ran the commands and pasted the whole mess back into the chat. ADAM 2 went through the results and concluded we still didn't have a good reason to pick a replacement for the diagram.

So who ran the experiment?

If I say **I** ran it, you might reasonably think I wrote those commands. If I say **ADAM** ran it, what was I doing in PowerShell? **We** ran it. Now you know exactly how little that tells you.

I'll use **I** for my part, **ADAM** for what I can trace to the orchestrator, and **we** for work we did together. If you catch me getting lazy with that last one, ask me four questions.

**Who noticed the problem? Who broke it into pieces? Who did each piece? Who decided what the result meant?**

The studies in this book tell you what researchers found under particular conditions. The conversations and the repository tell you what happened here. Something weird happening between me and ADAM can illustrate a problem. It takes considerably more evidence to tell you it's going to happen to you.

I used AI to research and write a book about working with AI. Then I used AI to go back through the conversations and figure out how an AI-written account of that work had managed to give me so much of the credit.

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

![ADAM read Git, chose a job and could use its tools, interpret a result and begin another job before John intervened. For local work John ran a command or used Astra and returned the result. John could approve, reject or redirect the work.](../graphics/v6.7/outlined/02-orchestrator-loop.svg)

<details><summary>Read as text</summary><dl><dt>John</dt><dd>Sets a direction, corrects the work or gives the go-ahead.</dd><dt>ADAM</dt><dd>Reads the Git record, chooses a job and can use tools directly.</dd><dt>Local work</dt><dd>John runs commands himself or sends a task to Astra. John returns the result.</dd><dt>Between interventions</dt><dd>ADAM interprets results and can start another job. John can approve, reject, redirect or ask what happened.</dd></dl></details>

## The finished repository makes the human look much more methodical

A decision record has context, alternatives, evidence, caveats, reconsideration triggers, and review history. An experiment has a question, controls, validity rules, success conditions, kill conditions, and a run receipt. Once those artifacts exist, it is easy to read history backward and imagine somebody conceived the whole apparatus in that language.

Usually I didn't. My side of the interaction sounded more like *this seems wrong*, *are we rebuilding shit somebody already made?*, *why are we paying for this?*, or *what the fuck did we actually learn?* Some of those interruptions changed the direction of the work. Some were late. Some were wrong.

One of those interruptions came while I was copying packets into fresh ChatGPT windows to see whether critics who knew our reasoning would say different things from critics who didn't. How much of the setup did we control? I could show you what I'd pasted. I couldn't tell you everything else ChatGPT had put in that window.

I suggested moving the reviews to the API. That way we could keep the input, the model and reasoning settings, and exactly what came back.

I could give you a much better receipt for the second opinion. I still couldn't give the second reviewer a different brain.

By then we'd also built enough machinery to keep track of sources that I finally asked the engineering question I probably should have started with. **Has somebody already built this shit?**

Quite a bit of it, yes. ADAM's review turned up a standard called W3C PROV for describing where things came from. Other tools could record what ran or point to an exact passage in a document. We kept the plain text files. The part I needed for this book was somewhere to say why I thought that paragraph justified my sentence, and what would make me change my mind.

## Short prompts were not small tasks

In the saved ADAM 2 transcript, twelve of my 32 messages ran to 25 words or fewer. Among my contributions were *Great! Now what?* and *Sounds good, please continue*.

In ADAM 3, fourteen of my 36 messages were that short. Parts of the ADAM 1 export are missing or out of order, so I've left it out of the comparison.

![Short prompts, long replies. Human prompts and ADAM replies on one word-count scale. Across 32 pairs in ADAM 2 the medians were 58 and 757 words. Across 36 pairs in ADAM 3 the medians were 37.5 and 566. Gaps and out-of-order messages keep ADAM 1 out of the comparison.](../graphics/v6.7/outlined/04-turn-shapes.svg)

<details><summary>Read as text</summary><dl><dt>ADAM 2</dt><dd>In 32 pairs the median prompt was 58 words and the median reply was 757. Twelve prompts were 25 words or fewer.</dd><dt>ADAM 3</dt><dd>In 36 pairs the medians were 37.5 and 566 words. Fourteen prompts were 25 words or fewer.</dd><dt>ADAM 1</dt><dd>Gaps and ordering issues limit comparisons. Word counts do not measure intellectual effort.</dd></dl></details>

Do I get more credit for pasting a page of terminal output than I do for asking why the hell we're running it?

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

I rejected that account. Sometimes the whole oversight operation consisted of me showing up late and saying, *No. That's not what happened.*

Which raises the uncomfortable question of what I let through the rest of the time.

In a single stretch of work I could go from setting the direction, to carrying messages between two machines, to being the guy who threw out the result. Look at just one of those turns and you can tell three completely different stories about who's running this thing.

That's why I want the turns on either side of the prompt.

---

# 2. What can a second reviewer catch?

The first time we tried to make the project more trustworthy, we did the obvious thing: we asked another AI to review it. If one model can make a mistake, have a second model check the first one. Use a fresh chat if you are feeling rigorous; use a different model if you are feeling fancy; put three agents in a room and call it a council if you are feeling ceremonial.

What do I get for the second call? Ideally, a mistake the first one missed. We were using AI critics to review AI-produced claims about AI-assisted work, so I had a fairly immediate interest in the answer.

## What was wrong with the claim?

The claim we sent out for review was about sending things out for review. ADAM 1 had a warning I liked. A second AI review isn't automatically independent. Then came this bit.

“Review value *depends on* whether the reviewer adds complementary error-detection capability, distinct evidence, calibrated uncertainty, or another genuinely different failure sensitivity …”

*Depends on.* Suppose I send the same model the same paragraph twice. It misses a bad date the first time and catches it the second. I'd quite like to have that date fixed. Which item on the list did I have to supply?

Two early ChatGPT reviews came back with different verdicts. One said *support*. The other said *revise*. Both questioned those two words. The evidence didn't establish that a useful review required any of those things. It didn't give us a measure of how independently the reviewers made their mistakes, either.

ADAM 1 narrowed the claim. For the API experiment it went back to the troublesome version. That gave all ten calls the same thing to argue with.

Five calls got the evidence and the claim. Five also got our explanation of the reasoning. Same model and settings throughout, GPT-5.6 Sol/high. All ten said *revise*.

Who decided whether two complaints worded differently were the same complaint?

ADAM 1. The same chat that helped write the claim.

It grouped the objections before it got the key showing which review was which. By its count, eight objections appeared in all ten responses. All five reviews that got our reasoning also objected to counting the project's own rules as extra evidence. The other five didn't raise that objection. They hadn't seen the extra material.

One claim. One chat doing the counting. Nobody else sorted the replies to see if they'd get the same eight. I know what the extra material gave the reviewers to complain about. I can't tell you which group was better at finding mistakes.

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

The handoff was accurate when somebody wrote it. By the time ADAM 2 read it, new review results had landed in Git. The job I'd just handed the new chat was already partly done.

There was an uglier reason not to treat the chat tail as durable state. When one of these giant sessions hit ChatGPT's practical message limit, the interface could start complaining that I needed a new chat while still appearing to accept a few more messages. After leaving and reopening the session, some of that visible tail could disappear from the export. Those last turns were exactly where we were trying to explain how the next ADAM should take over. I cannot mechanically prove the exact missing-message count for every session, but I saw enough of the behavior to stop trusting the cliff. The operational lesson was simple: commit consequential state **before** the session is dying, not in the last gasps after it tells you to move.

Then I had to explain when ADAM 2 should do the work itself and when I wanted to spend part of my Codex allowance running something locally. The commit history wasn't much help with that.

![What the handoff missed. During Brain Swap on September 6, ADAM 2 found newer review results in Git than the handoff described. ADAM 2 assessed the results and revised the decision. John still had to explain who should run local work.](../graphics/v6.7/outlined/05-stale-handoff.svg)

<details><summary>Read as text</summary><dl><dt>11:21</dt><dd>The project saved review results after the first chat had described the next step.</dd><dt>11:33</dt><dd>ADAM 2 checked the newer Git record and assessed the findings.</dd><dt>11:37</dt><dd>ADAM 2 revised and accepted DEC-0011. John still had to explain the division of local work. All times are Eastern, September 6.</dd></dl></details>

## Context is doing too much work as a word

AI people use *context* the way normal people use *stuff*: prompt context, long context, retrieved context, memory context, project context, agent context, context engineering. In this project I eventually needed at least three separate questions: **what state exists, what state is active for this task, and what happens when active state conflicts?**

Research on long-context use and persistent memory made those distinctions less philosophical. Liu and colleagues found that model performance on several long-context tasks changed depending on where relevant information appeared in the input (Liu et al., 2024). The exact curves belong to the models they tested, but the basic warning is durable: accepting a huge context window is not the same thing as using every part of it equally well.

STALE tested a different failure. It created conflict scenarios where newer observations invalidated older information and then asked downstream questions that depended on the update. Evaluated memory systems could retrieve newer evidence and still continue to accept stale premises (Chao et al., 2026). Finding the update and letting the update win are different operations.

## The paper that was already there

Later, I ran a search ADAM 2 had prepared to find papers we'd missed. One of its finds was a study by Cui and colleagues. ADAM 2 checked the repository.

We had it. The paper had a file of its own, but the result was missing from the evidence behind what we were saying about developers. Across three company experiments, the developers using an AI assistant got more tasks done (Cui et al., 2026). That was a pretty important paper to leave out if the one you remembered was METR.

Our search for papers we'd missed had found one in our own repository.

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

At Procter & Gamble, 776 professionals tackled product ideas alone or in pairs, with or without AI. The researchers used the scores of people working alone without AI as the baseline for proposal quality. Pairs without AI scored about 0.25 standard deviations higher. Individuals with AI scored about 0.37 higher (Dell'Acqua et al., 2025, Table 2).

Suppose you gave me the second person for the afternoon. Should I put the two of us on the same problem or have us work on two different ones?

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

> **A simpler model explains the evidence just as well.** Fewer concepts produce the same practical guidance.

ADAM 1 tried taking a box away. Say I have to decide whether Astra runs the next job. Under *Choose*, I'd decide who should do it. Under *Collaborate*, I'd describe the arrangement I'd just chosen. What decision did I lose by putting the two together?

ADAM 1 couldn't find one. A separate ChatGPT critic got the same evidence and claims without seeing ADAM 1's replacement. It wanted to scrap the sequence too. That was the comparison behind “just as well.” Nobody gave two groups the different diagrams and watched them work.

The two reviews shared a packet. If we'd stacked the deck when we picked the evidence, both reviewers could have been looking at the same lousy hand.

**We fired the org chart. The employees stayed.**

![What broke the sequence? On September 5 the project retired a five-stage sequence. Collaboration was one choice about how to allocate work. Grounding and compounding both involved keeping information current. Compounding also covered feedback. Verification happened throughout the work.](../graphics/v6.7/outlined/06-framework-death.svg)

<details><summary>Read as text</summary><dl><dt>Choose and Collaborate</dt><dd>Collaboration was one way to divide up a task.</dd><dt>Ground and Compound</dt><dd>Both dealt with information that has to stay current.</dd><dt>Compound</dt><dd>Keeping a result and deciding what to change were different jobs.</dd><dt>Verify</dt><dd>The project checked sources, prompts and claims at different times. The September 5 decision retired the sequence and left its successor open.</dd></dl></details>

## A replacement was already waiting

ADAM 1 wanted four boxes. *Allocate, State, Evaluate, Adapt.* The critic got down to three. *Allocate, Condition, Evaluate.* It put adaptation inside evaluation.

The decision record kept four problems open. Who gets the work? What information guides it? How do we check the result? What do we measure and change once it's in use? It left the job of organizing the book vacant.

There was a more embarrassing possibility. What if the influence of those five words went all the way back to which papers we bothered to read?

## What was missing from the pile?

I passed ADAM 1 another review of the project. That reviewer suggested two ways to get at the problem. Have somebody sort the evidence without seeing the framework, or have them look for papers we'd missed. ADAM 1 opened an issue for both ideas. ADAM 2 worked out how to run them. That's what I was doing in PowerShell on Sunday.

For the first test ADAM 2 took the labels off the pile. No verbs, no replacement diagram, no names for the claims. A model got 98 evidence records grouped into 73 anonymous source families and had to sort them out for itself. Several records could come from one paper. Some came from standards and documentation.

This is where we got “15 overlapping clusters, zero orphans.” The model found a place for everything. It also flagged six places where forcing things together could hide a distinction.

Here's one. I can show you exactly which PDF I read, prove I haven't changed a byte of it and still be completely wrong about what it says.

Do all three jobs go under *Verify*? If somebody tells you they've verified the paper, which of those jobs did they do?

One run gave us fifteen groups and an “ambiguous” verdict on whether they belonged in a single tidy diagram. Commercially useless. One of my favorite results.

Taking the labels off the pile couldn't put a missing paper in it. The second test started from the research question and went looking outside the collection. That's how the Cui paper turned up. In the follow-up I brought back local results and ADAM 2 checked sources and decided which claims needed work.

Two questions kept getting lost. How well did the person do later, without the tool? And what happened to everybody else?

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

On the later exam the students worked without AI. The standard GPT group scored 17% below the control group. The tutor group finished close to the control group. The difference wasn't statistically significant. A modest gain or loss was still possible.

If I'm picking a tool to help somebody study, the number I'm most interested in is the one from the day they can't use it.

## What happened to everybody else's story?

Doshi and Hauser ran an experiment with 293 writers and 600 separate evaluators. Writers with access to GPT-4-generated story ideas produced stories that received higher average ratings on several creativity-related dimensions, especially among writers with lower baseline creativity scores. At the same time, the AI-assisted stories were more similar to one another than the human-only stories (Doshi & Hauser, 2024).

You can prefer the story in front of you and still wish the next one were a little less like it. You'd have a hard time spotting that second effect if you only ever graded one writer at a time.

The same mistake shows up when people move from a task result to an organizational claim. Evidence that one person completed one kind of task faster does not, by itself, tell you what happened to review burden, coordination, downstream maintenance, or total organizational output. The local result may still be excellent. It just has not answered the larger question yet.

## Where, for whom, and compared with what?

Changing the task alone can reverse the story. The Jagged Frontier experiment assigned 758 knowledge workers to conditions with or without GPT-4. On the selected inside-frontier consulting tasks, participants with AI completed 12.2% more tasks, took 25.1% less time on average, and produced higher-quality output than those without AI. On a task selected outside that frontier, AI use reduced correctness (Dell'Acqua et al., 2026).

The METR developers brought 246 real issues from open-source projects they knew well. For each issue, the researchers decided at random whether the developer could use the AI tools available in early 2025. The developers reported how much time they spent on each issue. If a reviewer sent the code back for changes, the time spent making those changes counted too (Becker et al., 2025).

Remember the Cui paper sitting in our repository? Across three companies, 4,867 developers took part in experiments that randomly assigned access to a coding assistant. Pooling the experiments, the researchers estimated that developers using the tool completed about 26% more tasks. The individual experiments were noisy (Cui et al., 2026).

If I tell you I closed more tickets this week, how long did I spend on yours?

The studies also involved different developers working with different tools. Neither result gives you a speed estimate for your team.

Even an average for a single population can hide who lost. Among 640 Kenyan entrepreneurs, Otis and colleagues found no statistically distinguishable positive average effect of an AI business assistant on revenue or profit. The results varied with prior business performance. Lower-performing entrepreneurs did worse with the tool (Otis et al., 2026).

![On selected consulting tasks, time fell 25.1%. On another task, accuracy fell. METR developers took 19% longer per issue. In separate company experiments, Cui and colleagues estimated 26% more tasks completed with AI. Standard GPT raised math practice grades 48% and lowered unaided exam grades 17%. The tutor raised practice grades 127%, with no statistically significant exam difference. Average diagnostic quality did not improve in the radiology study. Human and AI combinations beat people alone on average but fell short of the stronger solo performer.](../graphics/v6.7/outlined/07-study-outcomes.svg)

<details><summary>Read as text</summary><dl><dt>Consulting</dt><dd>GPT-4 users took 25.1% less time on selected tasks. On another task they were less likely to be right.</dd><dt>Time per issue · METR</dt><dd>Experienced developers with access to early-2025 AI tools took 19% longer on issues in familiar repositories.</dd><dt>Tasks completed · Cui and colleagues</dt><dd>Across three company experiments, developers using an AI assistant completed about 26% more tasks. Individual estimates varied.</dd><dt>Math, standard GPT</dt><dd>Against the control group, practice grades rose 48%. Unaided exam grades fell 17%.</dd><dt>Math, GPT tutor</dt><dd>Against the same control, practice grades rose 127%. The difference in unaided exam scores was not statistically significant.</dd><dt>Radiology</dt><dd>In a study of 227 radiologists, displaying AI predictions did not improve average diagnostic quality.</dd><dt>People working with AI</dt><dd>On average the combination outperformed people alone but fell short of the stronger solo performer, human or AI.</dd></dl></details>

A useful result tells me who was doing the work, what help they got, what changed, what the comparison was, and how long anybody bothered to watch.

Back to the book. At the list prices we recorded, the two calls in the framework-blind experiment cost about **$1.48**. How much of my Sunday did I spend figuring out whether to believe the results? I couldn't tell you.

---

# 7. The safeguards needed safeguards

By Sunday, the project needed rules for the rules, which should make any reasonable person suspicious.

I could make a case for each one. A saved packet let me check what a reviewer saw. A record of a lousy idea let the next ADAM see why we'd given up on it.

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

The first pass could fill in all five fields for 28 of the 77 sources. Somebody still had to approve those answers. Forty-nine sources had at least one gap.

You might suspect the rights field ADAM 2 had just added. Thirty sources had an unresolved rights question. Every one of those thirty had another open field. Throw out rights and you're still stuck with the same forty-nine.

That count alone tells you surprisingly little about the filing cabinet. Maybe we were missing some paperwork.

The trouble was where we'd put the checkmark. Say I read a table in a particular PDF to check one sentence. I mark the paper *reviewed*. You come along tomorrow, open a revised copy and cite a different table. How much of your work have I done for you?

![The first simulation mapped all five fields for 28 sources, pending approval. Of the other 49 sources, 30 had unresolved rights and at least one other open field. The remaining 19 had gaps only in other fields. Removing rights would leave 49 unresolved sources.](../graphics/v6.7/outlined/03-source-migration.svg)

<details><summary>Read as text</summary><dl><dt>28 of 77</dt><dd>All five fields had a proposed mapping. The mappings still needed approval.</dd><dt>49 of 77</dt><dd>At least one field remained open. No source files changed.</dd><dt>30 of those 49</dt><dd>Rights and at least one other field were unresolved. The other 19 had open questions only on other fields. Dropping rights would still leave 49 unresolved in this first trial.</dd></dl></details>

ADAM 2 changed the proposal, put it through another review and revised it again. A review could belong to a finding in a particular copy. Permission could apply to one part of a document. A record that I had a file on Sunday could say when I'd checked.

I brought the results of a second dry run back to ADAM 2. Same 77 sources. Same two numbers. Twenty-eight and forty-nine.

Different twenty-eight.

Match up the source IDs and every one of the 28 that looked easy the first time needed a judgment about rights the second time. On one of the W3C standards the old answer was literally `unclear`. The first program could copy that word perfectly. The second needed to know what it applied to.

In all, 49 sources needed somebody to make a decision. The other 28 still had questions nobody had answered or checked. With four extra rules for writing down the details, the new design passed all twelve test cases. ADAM 2 accepted the design. Both runs left the source files alone.

**The new filing cabinet could tell you where to put the checkmark. Somebody still had to read the table.**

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

At the list prices ADAM recorded, the two calls in the framework-blind experiment came to about $1.48. I reported $3.79 in direct API usage for September 6 and 7. The calls were in that period. Don't add the two numbers.

I also paid $20 a month for ChatGPT. Codex came with a limited allowance. I bought no extra credits. Charge the whole month to those two days and you get $23.79 and no particular reason to call that the cost of the project.

The bill couldn't tell me how much of Sunday I spent getting the experiment to run or deciding what to do with the result. For that matter, how many times have I sat down to read the same goddamn chapter?

I know a lot about $1.48 worth of that weekend. I know far less about what it cost me to check the results. **We measured the machine better than we measured ourselves.**

If I repeated the project, I'd keep a running tally of the time I spent setting it up, checking the answers and fixing things. I'd include the time I spent keeping the tally.

![John reported $3.79 in direct API usage on September 6 and 7. Two calls in that period had an estimated list price of $1.48. The $20 monthly subscription was separate. Total human time was unknown.](../graphics/v6.7/outlined/08-measured-vs-not.svg)

<details><summary>Read as text</summary><dl><dt>$3.79</dt><dd>John’s reported September 6–7 API usage covered 235,624 input tokens and 136,366 output tokens.</dd><dt>$1.48</dt><dd>Estimated list price of the two planned calls within that usage period.</dd><dt>$20 per month</dt><dd>Separate ChatGPT subscription including a limited Codex allowance. John bought no extra credits.</dd><dt>Unknown</dt><dd>Total human time spent setting up, checking, interpreting and fixing the work.</dd></dl></details>

## What did the extra work buy me?

The Git history settled a disagreement with a stale handoff. Saving both dry runs let us follow the same 28 sources from one to the other. Keeping a manuscript I was happy with turns out to be useful for reasons I'd be perfectly happy to have avoided.

How much of it could I have done with a folder full of drafts and a halfway decent set of notes? I didn't try that comparison.

Before I add anything else, I'd like an answer to a much smaller question. *What specific failure gets easier to catch or recover from if I build this thing?*

After watching all of this, you might reasonably want to know how much of it you're supposed to do on Monday morning.

---

# 8. What I would keep

You can probably get through Monday without a database capable of explaining which sentence depended on which PDF at 4:12 on Saturday afternoon.

I kept coming back to **five questions**.

Yes, five.

I told you we fired the org chart. I owe you an explanation of where the employees went.

*Choose* swallowed *Collaborate*. Working side by side with a model is one way of dividing up a job. *Ground* picked up the part of *Compound* about what information to keep around for next time. The rest of *Compound* went into deciding when to change the setup. What counts as a win got a question of its own.

And *Verify*? I ran the test through Astra, ADAM changed the proposal, and back it went for another test, all before a single source record moved. Good luck putting that in a box marked “Step 4.”

If you want to call the questions a framework, fair enough. I haven't tested whether handing you this list improves your work. I use it to find the question I can't answer.

## Who does what?

Who can turn down the result? Who gets stuck fixing it? What would you do if the AI were unavailable?

For a writing assignment, this might be enough.

> The AI writes a first draft from approved sources. A human owns the final answer. Claims that affect the decision have to point back to the source material. If the AI cannot support an important claim, the human resolves it.

Now I know who gets the phone call when the citation doesn't say what the document claims it does.

## Which information is in control?

Two people edited the instructions. Which copy wins? How will the next person know?

After Brain Swap, Git outranked the handoff on what had already happened. When it came to who was supposed to run what, the new chat still needed me.

## What does each check establish?

A parser can check the JSON. To check a number, open the paper to the right table. For a second opinion, decide what you hope that reader will catch.

Then look at the thing you fixed. I can show you a pull request that says the ending got rewritten. You're going to have to read the ending to tell me whether it got any better.

## What outcome are we calling success?

Did the draft get out the door sooner, or did the next person inherit an afternoon of fact-checking?

Before deploying something important, I'd make myself finish this sentence.

> For **this group of people**, **this setup** should improve **this outcome** compared with **this alternative** over **this period of time**.

If that later becomes “AI transformed organizational productivity”, somebody should be able to point at the moment where the claim grew beyond the thing we measured.

## What would make us change the setup or conclusion?

How much review time would wipe out the gain? What piece of evidence would make you take the claim back?

You do not need an elaborate protocol for every email draft. For consequential work, two or three conditions written down before you become attached to the answer can be enough.

![Who does what? Which information is in control? What does each check establish? What outcome are we calling success? What would make us change the setup or conclusion? The questions can be used in any order.](../graphics/v6.7/outlined/10-five-questions.svg)

<details><summary>Read as text</summary><dl><dt>Who does what?</dt><dd>Who can reject the work?</dd><dt>Which information is in control?</dt><dd>When the chat and the record disagree, which one wins?</dd><dt>What does each check establish?</dt><dd>Does the link open? Does the source back up the claim?</dd><dt>What outcome are we calling success?</dt><dd>Time to a draft or time to an approved result?</dd><dt>What would make us change the setup or conclusion?</dt><dd>How much review time would wipe out the gain?</dd></dl></details>

## What does this look like in a normal project?

Suppose you want AI to produce a weekly research brief from a folder of approved reports. I'd start with success.

**Success.** I want the brief on my desk sooner, with no increase in important claims the sources can't support. Time the whole job, including review, and compare it with the old way. If the analyst is supposed to learn something in the process, check that separately.

**Who does what?** The AI drafts. An analyst signs off. The analyst also gets to send it back or throw it out.

**Which information wins?** The current instructions and approved reports control the draft. Keep superseded reports in the archive, out of the working folder.

**What do we check?** Software can tell us whether the links open. The analyst compares important claims with the passages and tables they came from, starting with anything that could change a decision.

**What would change the plan?** If the analyst spends all the time saved on drafting hunting down questionable claims, try giving the AI a smaller job. Have it find the relevant passages and let the analyst write the brief. Time that version too.

A shared folder, a document template, and a checklist can do all of that. The project should earn complexity by failing in ways the simpler version cannot handle.

## When complexity earns a trial

Here are the failures I'd wait for before building more of it.

If two reviewers keep getting different versions of the document, save the exact copy you sent them. If correcting one number sends you hunting through a dozen reports, knowing which reports use that number starts to look pretty attractive.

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

The suggestion to try it on your own work comes from this book. The researchers didn't test our workflow. Putting two results in separate files didn't get us a second study, either.

![Two findings from one study of 758 knowledge workers helped shape claim CLM-0005. GPT-4 users completed more tasks in one setting and were less accurate on another task. The book recommends a local test. The researchers did not evaluate this workflow.](../graphics/v6.7/outlined/09-source-evidence-claim.svg)

<details><summary>Read as text</summary><dl><dt>Source</dt><dd>Dell’Acqua and colleagues studied 758 knowledge workers.</dd><dt>EVD-0001</dt><dd>On selected consulting tasks, GPT-4 users completed 12.2% more tasks in 25.1% less time on average.</dd><dt>EVD-0002</dt><dd>On another task, GPT-4 users were less likely to be correct. These findings belong to the same study.</dd><dt>CLM-0005</dt><dd>Together with other evidence, the findings raised doubts about transferring effects between settings. The book recommends a local test. The study did not test this workflow.</dd></dl></details>

Suppose somebody points out an error in this chapter. I can go back and ask where it first showed up. Did the paper change? Did we copy the wrong number? Was the number right but the claim too broad? Or did I manage to screw up a perfectly defensible claim when I tried to make the sentence more interesting? Each answer sends me to a different place to fix it.

---

# 9. So what the hell did we learn?

I started with a personal question. Which parts of the way I work with AI are any good?

Did I get a better book or finish it any faster? I still don't know. I didn't time my end of the job. I don't have a simpler version of this project to compare it with.

I did find out how easy it was to give myself credit for work the AI did.

## What changed in how I work?

Looking back in December, I seem to have survived the weekend with my enthusiasm for building elaborate systems around AI completely intact. While there was still a manuscript to finish, I suggested to ADAM 2 that we turn the whole operation into an autonomous research tool.

I still want the automation. I also have a better idea of what I'm willing to let go wrong. In December I set up a shared troubleshooting journal so AI agents could leave each other notes about things they'd tried. I wanted them to check in every three hours. I also wanted to avoid building a whole goddamn enforcement system for a notebook.

The instructions say to check every three hours if the agent can schedule it, and to check when it's active otherwise. An agent might miss a message. I can live with that. I was considerably less relaxed about the prospect of rewriting 77 source records on a bad assumption.

That's a choice I can point to. I can't tell you whether I'd have made it differently in August, or whether the journal saves more work than it creates.

There's a more immediate problem with judging whether this worked. I'm the guy who decided when the book was good enough.

## The sentence I approved

On December 15 I approved a version of this book with the following sentence in Chapter 7.

> So we designed a cleaner **schema**, which is just a set of rules for how a kind of information is stored.

Claude read that proof without access to the private repository and had a question about the second word.

Who was “we”?

You know the answer now. A reviewer suggested four fields. ADAM 1 wrote up the proposal. ADAM 2 wanted a fifth. I gave it the go-ahead and came back with the results of the test. By the last chapter I'd managed to turn the same episode into an example of me asking ADAM to build something unnecessarily complicated.

If you were trying to put together a team to do this again, that sentence would have sent you to me to find out how I'd come up with the design. I'd have had to go find the other chat.

I gave you the rule for catching that mistake in the opening of the book. Then I read the book and approved it.

## What it costs to say yes

In Chapter 2 I asked what I got for the second call. This time I got a very good question. It took a reader who couldn't see a single commit to get us to go back and look at one.

Claude came from a different model family and had a different job. It was reading the proof as an editor after I'd signed off on it. One good catch can't tell me which of those differences mattered.

ChatGPT helped me reconstruct that story, too. The old sentence and the proposal survived. If all I'd saved was the draft, I could have asked twenty more models who designed the schema. Every one of them would have had to take my word for it.

**Generation got cheap before acceptance did.** I could have saved myself a lot of reading by stopping at the draft I liked.

The test I care about now is whether any of this helps somebody finish work that has nothing to do with writing a book about AI. If the only place *AI Work Autopsy* is useful is *AI Work Autopsy*, we've built a very ornate method for producing a book-shaped README.

I've put the old sentence and the [records behind the correction](#record-attribution) at the back of the book. You get to decide whether I fixed the problem or just wrote a more charming explanation of it.

> **If a decision matters, make it possible for reality to change it.**

On paper, that's even neater than five boxes and a handful of arrows. In practice, it meant reopening a book I'd already approved over a two-letter word.

The diagram was the first thing the autopsy killed.

---

# References

Agarwal, N., Moehring, A., Rajpurkar, P., & Salz, T. (2023; revised August 2026). [**Combining Human Expertise with Artificial Intelligence: Experimental Evidence from Radiology.**](https://www.nber.org/papers/w31422) NBER Working Paper 31422. DOI: 10.3386/w31422.

Bastani, H., Bastani, O., Sungu, A., Ge, H., Kabakcı, Ö., & Mariman, R. (2025). [**Generative AI without guardrails can harm learning: Evidence from high school mathematics.**](https://doi.org/10.1073/pnas.2422633122) *Proceedings of the National Academy of Sciences*, 122(26), e2422633122. DOI: 10.1073/pnas.2422633122.

Becker, J., Rush, N., Barnes, B., & Rein, D. (2025). [**Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity.**](https://arxiv.org/abs/2507.09089v2) METR. arXiv:2507.09089v2 (July 25, 2025).

Chao, H., Bai, Y., Sheng, R., Li, T., & Sun, Y. (2026). [**STALE: Can LLM Agents Know When Their Memories Are No Longer Valid?**](https://arxiv.org/abs/2605.06527v1) arXiv:2605.06527v1 (May 7, 2026).

Cui, K. Z., Demirer, M., Jaffe, S., Musolff, L., Peng, S., & Salz, T. (2026). [**The Effects of Generative AI on High-Skilled Work: Evidence from Three Field Experiments with Software Developers.**](https://doi.org/10.1287/mnsc.2025.00535) *Management Science*. DOI: 10.1287/mnsc.2025.00535.

Dell'Acqua, F., McFowland III, E., Mollick, E., Lifshitz, H., Kellogg, K. C., Rajendran, S., Krayer, L., Candelon, F., & Lakhani, K. R. (2026). [**Navigating the Jagged Technological Frontier: Field Experimental Evidence of the Effects of Artificial Intelligence on Knowledge Worker Productivity and Quality.**](https://doi.org/10.1287/orsc.2025.21838) *Organization Science*, 37(2), 403–423. DOI: 10.1287/orsc.2025.21838.

Dell'Acqua, F., Ayoubi, C., Lifshitz, H., Sadun, R., Mollick, E., Mollick, L., Han, Y., Goldman, J., Nair, H., Taub, S., & Lakhani, K. R. (2025). [**The Cybernetic Teammate: A Field Experiment on Generative AI Reshaping Teamwork and Expertise.**](https://www.nber.org/papers/w33641) NBER Working Paper 33641 (April 2025). DOI: 10.3386/w33641.

Doshi, A. R., & Hauser, O. P. (2024). [**Generative AI enhances individual creativity but reduces the collective diversity of novel content.**](https://doi.org/10.1126/sciadv.adn5290) *Science Advances*, 10(28), eadn5290. DOI: 10.1126/sciadv.adn5290.

Liu, N. F., Lin, K., Hewitt, J., Paranjape, A., Bevilacqua, M., Petroni, F., & Liang, P. (2024). [**Lost in the Middle: How Language Models Use Long Contexts.**](https://aclanthology.org/2024.tacl-1.9/) *Transactions of the Association for Computational Linguistics*. DOI: 10.1162/tacl_a_00638.

Otis, N. G., Clarke, R., Delecourt, S., Holtz, D., & Koning, R. (2026). [**The Uneven Impact of Generative Artificial Intelligence on Entrepreneurial Performance: Evidence from a Field Experiment in Kenya.**](https://doi.org/10.1287/mnsc.2024.06909) *Management Science*. DOI: 10.1287/mnsc.2024.06909.

Randazzo, S., Lifshitz-Assaf, H., Kellogg, K. C., Dell'Acqua, F., Mollick, E. R., Candelon, F., & Lakhani, K. R. (2025). [**Cyborgs, Centaurs and Self-Automators: The Three Modes of Human-GenAI Knowledge Work and Their Implications for Skilling and the Future of Expertise.**](https://www.hbs.edu/ris/Publication%20Files/26-036_e7d0e59a-904c-49f1-b610-56eb2bdfe6f9.pdf) Harvard Business School Working Paper 26-036 (December 2025 revision). DOI: 10.2139/ssrn.4921696.

Vaccaro, M., Almaatouq, A., & Malone, T. (2024). [**When combinations of humans and AI are useful: A systematic review and meta-analysis.**](https://doi.org/10.1038/s41562-024-02024-1) *Nature Human Behaviour*, 8, 2293–2303. DOI: 10.1038/s41562-024-02024-1.

Xu, W., Zhu, G., Zhao, X., Pan, L., Li, L., & Wang, W. Y. (2024). [**Pride and Prejudice: LLM Amplifies Self-Bias in Self-Refinement.**](https://aclanthology.org/2024.acl-long.826/) *Proceedings of ACL 2024*. DOI: 10.18653/v1/2024.acl-long.826.

Yu, B., Zhu, Y., He, P., & Kang, D. (2025). [**UTBoost: Rigorous Evaluation of Coding Agents on SWE-Bench.**](https://aclanthology.org/2025.acl-long.189/) *Proceedings of ACL 2025*. DOI: 10.18653/v1/2025.acl-long.189.

Zhang, H., Cui, Z., Chen, J., Wang, X., Zhang, Q., Wang, Z., Wu, D., & Hu, S. (2025). [**Stop Overvaluing Multi-Agent Debate—We Must Rethink Evaluation and Embrace Model Heterogeneity.**](https://arxiv.org/abs/2502.08788v3) arXiv:2502.08788v3 (June 21, 2025). DOI: 10.48550/arXiv.2502.08788.

## Project records

The September account draws on the saved conversations with ADAM 1, 2 and 3 and the project history in Git. Manuscript work continued in December with ADAM 4. Claude read V6.2, V6.3 and V6.5 without the private repository. Two further reviews covered V6.6. One reviewer reported prior project context.

ChatGPT helped write and revise the book, check the records and make the figures. The comparison of individual sources across both dry runs below came out of the V6.7 edit. It wasn't part of the original decision.

These excerpts let you check four parts of the story. The underlying repository and full conversations remain private. You can download the rows behind two of the counts. The files leave out the raw conversations. The archive has gaps. An exchange can establish who said something in that chat and still leave out work somebody did elsewhere.

<a id="record-review"></a>

<details><summary><span>02</span> The claim and the objection</summary>
<div class="record">
<p class="key">The claim sent to reviewers</p>
<blockquote>A second AI review is not automatically an independent review. Review value depends on whether the reviewer adds complementary error-detection capability, distinct evidence, calibrated uncertainty, or another genuinely different failure sensitivity rather than merely producing another model call.</blockquote>
<p class="key">After the early reviews</p>
<blockquote>A separate AI review should not be assumed to provide independent scrutiny or improved accuracy merely because it is another model call. Across the settings reviewed here, the incremental benefit of additional AI review varied with reviewer-task pairing, access to additional evidence, calibration or abstention, and sensitivity to particular failure modes.</blockquote>
<p>Two early ChatGPT reviews, later coded A11 and A02, said <em>support</em> and <em>revise</em> respectively. Both questioned whether the evidence established necessary conditions. ADAM 1 narrowed the claim on September 5. The later API comparison reused the original wording.</p>
<p class="key">One response in the later experiment</p>
<blockquote>No study jointly tests those properties as necessary or sufficient conditions for review value.</blockquote>
<p>Response A06 got the claim and evidence without the project's reasoning. Its objection illustrates the earlier problem. It came after the revision.</p>
<p>ADAM 1 grouped the complaints from 14 anonymous responses before seeing the key. The ten API results below exclude four older ChatGPT responses mixed into the packet.</p>
<table><caption>How many of the five responses in each group raised the objection?</caption>
<thead><tr><th scope="col">Objection</th><th scope="col">Evidence only</th><th scope="col">With reasoning</th></tr></thead>
<tbody>
<tr><th scope="row">Independence wasn't measured</th><td>5</td><td>5</td></tr>
<tr><th scope="row">“Depends on” goes too far</th><td>5</td><td>5</td></tr>
<tr><th scope="row">Our own rule adds no empirical evidence</th><td>0</td><td>5</td></tr>
</tbody></table>
<p>The extra material included the working rule “Artifact count is not evidence independence.” The counts tell us how one chat classified objections. They can't tell us how accurate the reviewers were.</p>
<p><a class="csvlink" href="../graphics/v6.7/records/AI-Work-Autopsy-10-reviews.csv">Download the 10 reviews as coded (CSV)</a><br>Each column from P01 to P17 is one objection. A 1 means ADAM 1 recorded it. Eight columns total ten.</p>
<p class="receipt">EXP-0002 · original stimulus and appendix<br>CLM-0001 · revision bb02f9a<br>EXP-0008 · A06 and coding groups P01, P02, P10</p>
</div></details>

<a id="record-framework"></a>

<details><summary><span>05</span> Why the arrows came out</summary>
<div class="record">
<p class="key">Criterion 4, written before retirement</p>
<blockquote>A simpler model explains the evidence just as well. Fewer concepts produce the same practical guidance.</blockquote>
<p class="key">Decision on September 5</p>
<blockquote>Do not keep the old framework merely because its words can be redefined broadly enough to fit the new evidence.</blockquote>
<blockquote>Do not adopt either the three-part or four-part replacement until a stronger framework-blind stress test is completed.</blockquote>
<p>ADAM 1 proposed folding collaboration into allocation. The other critic also treated collaboration as a choice about who does the job. The two accounts disagreed on whether adapting the arrangement deserved its own box. They saw the same evidence. Neither tested whether readers did better with a different diagram.</p>
<p class="key">A warning from the September 6 run</p>
<blockquote>Collapsing provenance, integrity, and semantic verification into one category would hide the difference between recording a consistent or digest-bound history and establishing that a claim is supported.</blockquote>
<p>In plain English, knowing the file's history and checking its contents are different jobs. This later warning illustrates the difficulty. It came a day too late to explain the original decision.</p>
<p class="receipt">Framework kill criteria · item 4<br>DEC-0009 · decision and reasons<br>EXP-0009 · first warning from the clustering run</p>
</div></details>

<a id="record-trials"></a>

<details><summary><span>07</span> The same 77 sources, twice</summary>
<div class="record">
<p>In the first trial, a source counted as mapped if the program proposed an answer for each of five fields. It could copy a value like <code>unclear</code>. A human still had to approve the proposal.</p>
<p>In the second trial, the program had to tie an answer to the right object. Each source appears once, under the most demanding action left. A source needing a decision could also have unanswered questions.</p>
<table class="matrix">
<caption>First trial down the left. Second trial across the top.</caption>
<thead><tr><th scope="col">First trial</th><th scope="col">Decision needed</th><th scope="col">Only gaps left</th><th scope="col">Total</th></tr></thead>
<tbody>
<tr><th scope="row">All five mapped</th><td><strong>28</strong></td><td>0</td><td>28</td></tr>
<tr><th scope="row">One or more gaps</th><td>21</td><td><strong>28</strong></td><td>49</td></tr>
</tbody><tfoot><tr><th scope="row">Total</th><td>49</td><td>28</td><td>77</td></tr></tfoot></table>
<p class="key">Follow one source</p>
<p>The record for the W3C PROV ontology, <code>dr-0002-prov-o</code>, said <code>unclear</code> under redistribution. The first run copied the word into the rights field. The second flagged a decision about exactly what the old rights statement covered. All 28 sources with five mappings in the first run needed a rights decision in the second.</p>
<p>Across all sources, 47 decisions concerned rights and two concerned which manuscript version a statement belonged to. The program could still map 1,116 individual statements mechanically. It couldn't finish any one source that way.</p>
<p>With four additional rules for recording the details, the revised design passed 12 constructed tests. The project accepted the policy. Neither simulation changed the source records or authorized a bulk conversion.</p>
<p><a class="csvlink" href="../graphics/v6.7/records/AI-Work-Autopsy-77-sources.csv">Download the 77 matched rows (CSV)</a><br>Rows use aliases. The W3C example is <code>source-41</code>. Filter for 1 in <code>trial_1_all_five_mapped</code> and check the rights decisions in trial two.</p>
<p class="receipt">DEC-0007 · read-only trials, September 6<br>First report 4226d5b · second report e75bd75<br>Matched by source ID for this edition</p>
</div></details>

<a id="record-attribution"></a>

<details><summary><span>09</span> Who designed the schema?</summary>
<div class="record">
<p class="key">Approved December 15 · V6.2</p>
<blockquote>So we designed a cleaner schema, which is just a set of rules for how a kind of information is stored.</blockquote>
<p class="key">What the earlier records show</p>
<ol>
<li><strong>Another ChatGPT session</strong> suggested separating four fields in its first review. It named them <code>review_status</code>, <code>version_status</code>, <code>artifact_status</code> and <code>publication_status</code>.</li>
<li><strong>ADAM 1</strong> wrote that proposal into the project record.</li>
<li><strong>ADAM 2</strong> raised redistribution rights before John gave the go-ahead. In the chat it called this “another independent dimension.”</li>
<li><strong>John</strong> replied “Okay my dude, take a wheel”. ADAM 2 added the fifth field, <code>rights_status</code>, and prepared a job for Astra.</li>
<li><strong>John</strong> ran the job through Astra and brought the results back. <strong>ADAM 2</strong> interpreted them, directed the follow-up and accepted the revised policy after the second trial.</li>
</ol>
<p class="key">The account in this edition</p>
<blockquote>I'd asked another ChatGPT session to look at the repository cold. It suggested splitting the field into four. Had the source been reviewed? Was the version pinned down? Did we have a copy? Was it a peer-reviewed paper, a preprint, documentation, or something else? ADAM 1 wrote up the proposal.<br><br>ADAM 2 wanted a fifth. Even if I had a copy of the paper, was I allowed to give you one?</blockquote>
<p>The export places the rights suggestion before the instruction. It can't tell us what John was thinking before he typed it.</p>
<p class="receipt">REV-0001 · first review<br>ADAM 1 · message 26<br>ADAM 2 · messages 4–8 and 16–18<br>Message numbers count both speakers in the saved exports.</p>
</div></details>

**Other evidence.** The Git history establishes when work entered the repository. It doesn't measure the hours spent doing it. The $3.79 and token counts are my account of the API usage. The two-call estimate uses the recorded list prices. Figure 3 uses the saved Markdown chats. The later reconstruction of ADAM 2 has one fewer reply. The December journal example is a later personal observation.
