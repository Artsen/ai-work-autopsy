# 9. What we still do not know

The project now has several conclusions it can defend more carefully than when it started.

It also has a better list of things it still cannot answer.

That second list is not a ceremonial `more research is needed` section. These are gaps that would change real decisions if they were resolved.

## Does AI build durable capability or only assisted performance?

We now have direct evidence that those outcomes can diverge.

Bastani and colleagues showed students improving substantially during AI-assisted practice while one unrestricted-GPT group later performed worse than control after the tool was removed. Customer-support evidence points in another direction, with previously exposed workers appearing to retain some improved behavior when suggestions were unavailable.

That is enough to reject `better with AI = durable learning` as a shortcut.

It does not tell us the long-run skill story for professional knowledge work.

What happens to analysts, developers, researchers, designers, lawyers, and other workers after months or years of systems that draft, critique, search, summarize, and increasingly perform the hard middle of the task? Which interaction patterns teach reusable structure? Which create dependency? Does attempting a task before seeing AI output improve retention? How does expertise change the answer?

The current corpus stops before those questions.

## What happens when local gains become organizational redesign?

Individual and local gains are well represented in the literature. Organization-level redesign is much thinner.

A worker can save time on email without a detectable broad change in measured task composition. Writers can produce higher-rated stories while the pool of stories becomes more similar. A human can improve with AI without the combined system beating the strongest standalone actor.

Those results tell us to keep levels of analysis separate. They do not tell us what happens when a company changes staffing, approval paths, handoffs, incentives, training, or job boundaries because AI is available.

Do local savings accumulate, disappear into more work, or move the bottleneck? Does one group's gain create review burden for another? What happens to coordination when humans and agents generate far more intermediate material than before?

Most `AI productivity` arguments become more interesting when the unit stops being one person completing one task.

## Can people learn to choose good configurations?

Section 3 treats configuration as part of the intervention. Somebody still has to choose it.

The current evidence shows a jagged frontier: routing or selective automation can outperform routine direct assistance in some structured settings, while direct assistance produces large gains elsewhere.

What we know much less about is whether users can predict those boundaries in advance and improve that calibration over time.

Can people learn to recognize tasks where a model is likely to help, mislead, or require strong review? Does experience transfer across changing models and tasks? How should uncertainty be surfaced without turning every workflow into a cockpit full of warning lights?

The literature gives local comparisons, not a universal router.

## How much verification is enough?

We know why several shortcuts fail: reviewer count is not independence, tests are limited by their oracle, humans can inspect the wrong property, and model critics vary by failure type.

That supports property-first verification. It does not tell us the optimal budget.

For a real workflow, I would like a cost curve: what does each additional deterministic check, model critic, selective escalation step, or human review catch? How many false positives does it generate? How much delay and adjudication work does it create? How do those tradeoffs change across failure classes and stakes?

Our own method-cost work is one project-specific datapoint. It mostly taught us how much cost we had failed to measure.

There is no general answer yet for `how much checking should this workflow buy?`

## When does externalized project memory earn its cost?

This repository makes a practical bet on keeping sources, evidence, decisions, revisions, provenance, and failures outside any one model conversation.

The first half gives failure-mode reasons to care: relevant information can be present without being used; memory can retrieve updates while stale premises survive; large contexts can contain distracting state.

Those results do not validate our particular remedy.

The comparison I still want is boring and important: months-long professional work using raw chat history versus rolling summaries versus retrieval over authoritative artifacts versus structured editable memory with explicit supersession. Which improves real project outcomes? Which costs more to maintain than it saves? At what scale does explicit state management become worthwhile?

The repo is a field case, not a randomized trial of itself.

## What happens when AI can produce more than humans can review?

This is already a practical supervision problem.

One person can orchestrate several coding, research, or writing agents that collectively generate more material than that person can read line by line. Automated review can then generate more findings than the person can adjudicate.

The bottleneck becomes recursive.

We have evidence weakening `more agents = more safety`, plus evidence about reviewer instability, failure-specific auditing, noisy agentic state, and long delegated artifact degradation.

What is missing is the supervision curve.

How many concurrent agents can one person oversee before review quality collapses? What should be sampled? Which exceptions deserve escalation? How do correlated errors move through handoffs? When does automated review reduce burden, and when does it replace a pile of generated work with a pile of generated warnings?

For persistent AI-assisted work, this may become one of the most important open questions.

## The field will keep moving

Exact task-performance numbers, reviewer rankings, interface comparisons, and allocation policies can age quickly as models, tools, prices, and workplace practices change. Broader reasoning boundaries may age better.

That means the report should be versioned, and readers should be able to tell which conclusions depend heavily on fast-moving capability assumptions.

It also means a future compact operating model may eventually earn stronger authority than the provisional checklist in Section 7. The current evidence does not force that choice, and this V1 does not need to manufacture one.

## What should trigger the next experiment?

Not boredom. Not an empty slot in the bibliography. Not the existence of another benchmark on arXiv.

The next serious research run should be pulled by one of these boundaries because a real decision needs a stronger answer.

Right now I do not know the long-run skill effect of persistent AI use, the organization-level consequences of broad deployment, the optimal verification budget, the best external-memory architecture, or the supervision capacity of one human managing many agents.

Those are useful unknowns because they tell us where the current manuscript has to stop.