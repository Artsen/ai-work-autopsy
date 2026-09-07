# `Human + AI` is not a treatment

*V3 chapter sketch v1 — not canonical manuscript text*

At some point during the weekend I gave ADAM one of the most important methodological constraints in the entire project:

> **lets make sure we only use astra when we need to (i gotta pay to use it :'( )**

There it is: the cutting edge of human-AI systems research. Money.

Astra was useful. It had access to my local checkout, private files, hashes, scripts, credentials, and the mechanical work the chat could not perform. It was also the wrong worker for a bunch of tasks ADAM could do directly, and I was paying for it. So the orchestration changed: ADAM kept GitHub-side reasoning, sequencing, adjudication, safe edits, and research decisions whenever it could; Astra became the expensive local hands for work that actually required local/private execution; I became the bridge when the two environments could not talk directly.

Nobody ran an A/B test proving this was the globally optimal arrangement. We changed the configuration because the task requirements and resource constraints changed. That sounds painfully ordinary, and it is much closer to what the research says than the phrase **human in the loop**.

## The plus sign hides the system

A huge amount of AI discussion treats `human + AI` as though it were a treatment. It is not. The human might draft while the AI critiques; the AI might draft while the human approves; the model might rank cases and send uncertain ones to a person; the system might summarize, highlight, retrieve, predict, generate options, check formatting, automate easy cases, coach the human, or do ninety percent of the task and ask for help when it gets weird.

Those are not cosmetic variations on one intervention. They change who has information, who has authority, which mistakes can propagate, how much work the human has to inspect, and what the system is optimizing. Calling all of that `human + AI` is like evaluating transportation under the experimental condition **person + vehicle**. Bicycle? Forklift? City bus? Is the person driving or standing in front of it? The plus sign is doing heroic amounts of concealment.

The current project claim is [CLM-0002](../../research/claims/CLM-0002-collaboration-is-not-interaction-intensity.md):

> **Routine direct human-AI assistance was not uniformly superior to alternative arrangements in the reviewed evidence.**

That is not an argument for removing humans. It is an argument for describing the actual arrangement before declaring it good.

## Helping the human is not the same as building the best system

The [Vaccaro, Almaatouq, and Malone meta-analysis](../../research/sources/vaccaro-2024-human-ai-synergy-meta-analysis.md) gave us vocabulary that cleaned up a lot of sloppy thinking. They distinguished **augmentation**, where the human does better with AI than without it, from **synergy**, where the human+AI combination beats whichever standalone actor was already better.

Across the literature they reviewed through June 2023, human+AI combinations improved on humans alone on average. Against the better standalone actor, however, the pooled result did not show synergy; the combination underperformed that stronger standalone benchmark on average. Some combinations did achieve synergy, and results varied with task type and relative human-versus-AI capability.

That is awkward if your product strategy is simply **put an AI next to every employee and call the result collaboration**. It is also not an argument for AI-only work. If the goal is to help a person perform better, augmentation matters. If the goal is maximum system accuracy, synergy against the better standalone actor matters. If the goal is learning, job quality, speed, risk reduction, organizational throughput, or keeping a human decision maker meaningfully involved, now we have even more objectives. The configuration that wins one comparison can lose another.

## A strong component can sit inside a weak combination

The radiology evidence made this concrete. In the reviewed experiment, AI predictions were more accurate than most participating radiologists. That sounds like the setup should be easy: show doctors the better prediction and improve the combination. Average diagnostic quality did not improve merely because the AI prediction was displayed; clinical-history information helped, and under the study's estimated environment, conditional assignment among human, AI, and assisted-human configurations was preferable for many cases to showing the AI output to everyone.

The conclusion is not `routing solves radiology`. The setting is structured, specialized, and not open-ended generative knowledge work. The useful result is smaller: **a strong component does not guarantee a strong combination.** Integration is part of the system.

A fact-checking experiment in our corpus points the same way from another direction. A policy that selectively automated cases and sent uncertain cases to humans performed statistically indistinguishably whether routed humans were shown the AI prediction or not. In that setup, extra direct assistance added negligible incremental value beyond the allocation policy. Again, not `never show the human the prediction`; it means the label **AI-assisted fact checking** would erase the thing the experiment was actually testing.

## Direct assistance can also be excellent

This book would be easy to dismiss if every chapter were a story about AI failing. The evidence does not cooperate with that either.

In the [Cybernetic Teammate](../../research/sources/dellacqua-2025-cybernetic-teammate.md) field experiment with Procter & Gamble professionals, individuals working with generative AI produced product-innovation solutions with quality comparable to two-person human teams without AI in the studied task environment, and AI assistance changed how people crossed functional knowledge boundaries. Other studies in the corpus show substantial speed or quality gains in customer support, writing, legal work, and other bounded tasks.

Then [METR's experienced open-source developer study](../../research/sources/metr-2025-experienced-oss-devs.md) went the other way: in that early-2025 experiment, 16 experienced developers working on real issues in mature repositories were slower with AI tools despite expecting AI to help them. That does **not** establish that AI slows software developers generally; the participants, repositories, tools, and time period are unusually specific. It does something more useful here: it makes `AI makes work faster` fail as a portable assumption.

The project eventually broadened that into [CLM-0005](../../research/claims/CLM-0005-ai-effects-are-conditional.md): effects should not be assumed to transfer uniformly across tasks, populations, assistance designs, outcomes, or time horizons. That claim is not a shrug; it is a demand that we stop using the word `AI` as if it names one intervention.

## Sometimes the interface is the treatment

One legal-work study in the corpus is useful because the AI role sounds almost trivial. Participants were law students, not practicing lawyers. The experiment compared AI-generated highlighting, summaries, and combinations of the two while participants performed the studied legal task. Highlighting helped where summaries alone did not; the combined condition had a different efficiency profile again.

Every condition could be lazily summarized as **people used AI for legal work**, and that summary would destroy the independent variable. The form of assistance was the point.

The same warning shows up elsewhere. Guardrailed tutoring and unrestricted GPT did not produce the same later-learning result in the mathematics study. Just-in-time feedback in peer-support writing is not the same intervention as having a model write the message. Showing a prediction is not the same as delegating a case. Summarizing a source is not the same as highlighting the relevant passage. The interface is not a decorative wrapper around `the AI`; sometimes the interface **is** the treatment.

## This is where the original framework started bleeding

`Choose` was supposed to answer who should do what, while `Collaborate` described human-AI joint work. The evidence kept making those categories bleed into each other. If direct assistance is only one possible allocation, `Collaborate` is not a mandatory stage; it is one configuration choice among delegation, automation, routing, critique, escalation, and other arrangements.

And if the best arrangement changes with task, population, interface, comparator, objective, model, cost, and time horizon, `Choose` is not something you do once at the beginning and get out of the way. The choice can need to change after you measure the system. That is one reason the original framework eventually lost its job.

The underlying question survived perfectly well:

> **Who should do this part, under this setup, for the outcome we actually care about?**

Useful question; bad box.

## Cost is part of configuration too

Our Astra rule is project-case evidence, not empirical support for the claims above. But it taught me something the academic discussion can make weirdly easy to forget: **the best configuration is partly economic and operational.** A setup can be slightly more accurate and ten times as expensive. A smarter model can require a local handoff every time. A human review step can catch rare defects while creating a queue that wipes out the generation speedup. A cheap automated reviewer can produce enough noise that somebody has to babysit it.

Those are not footnotes after `performance`; they are part of what makes a workflow usable. This project measured them badly at first. We got good at counting model/API costs and tiny pieces of command burden before measuring the much larger human reading, adjudication, and maintenance costs. Later we became stricter about saying **known cost** versus **unknown cost** instead of filling blanks with vibes.

The broader author estimate for direct model/Astra/run expense across the weekend is under $30. That is rough context, not an audited invoice and definitely not the total cost of the project. Human time dominates the unknown side of the ledger. The useful point here is simply that resource constraints actually changed which worker we used for which job.

## Describe the system before judging it

When somebody tells me `AI improved performance`, I now want the missing nouns. Which AI? Which human population? Which task? What did the AI actually do? What did the human still do? What information did each side see? Who had decision authority? What was the comparator? What outcome was measured, and for how long?

Those questions can sound like academic caveat spam if you dump them after every sentence. That is not how I want to use them; they are the minimum information needed to know what intervention we are talking about. `Human in the loop` is not a system description. It is a placeholder.

## What changed because of this

Before this project, I was much more willing to imagine AI use as a ladder: no AI → some AI → better AI → more integrated AI → agent → swarm → presumably enlightenment. I do not believe that anymore.

The configuration is a hypothesis. Sometimes direct assistance wins; sometimes selective automation wins; sometimes the human should remain primary and the model should only surface evidence or critique; sometimes the model should do the boring mechanical part and never be asked to make the substantive decision; sometimes the more capable model is not worth its cost for the step; and sometimes the right move is not to use AI at all.

There is no shame in that answer. The point of having options is not to select the most futuristic one; it is to select an arrangement that works for the job.

The next part of the story is where our original framework finally had to admit that these questions would not line up into the clean sequence we had drawn for them. We did not discover a better five boxes. We fired the boxes.

---

## Draft support / revision notes — remove before publication

- Restore conventional reader citations/endnotes for Vaccaro et al., Agarwal radiology/fact-checking, Dell'Acqua/P&G, Nielsen legal assistance, METR experienced OSS developers, Bastani, and HAILEY/peer-support evidence as used.
- Preserve Vaccaro literature window through June 2023 and do not imply the 106 experiments are 106 independent confirmations of this manuscript claim.
- Nielsen population must remain law students, not practicing lawyers.
- METR result is bounded to 16 experienced OSS developers, familiar mature repositories, and early-2025 tools; do not generalize `AI slows developers`.
- `configuration is a hypothesis` and `interface can be the treatment` are practitioner synthesis/writing, not shared measured constructs across every study.
- Broad author estimate `under $30` must remain labeled as an author estimate; do not merge it with EXP-0009's formal ~$1.48 list-price estimate or imply total labor cost.
- The Astra-cost scene is project case evidence about allocation under constraints, not empirical support for CLM-0002/0005.