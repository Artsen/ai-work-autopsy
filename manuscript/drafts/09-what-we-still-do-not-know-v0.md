# 9. What we still do not know

Status: **prose pilot V0 — reader-facing open-problems section, not final manuscript**

At this point the report has accumulated enough evidence to say several things with more confidence than we started with.

It has also accumulated enough evidence to make some tempting conclusions harder to defend.

That second category matters just as much.

A good research project should leave behind a sharper map of what it **cannot** currently answer. Otherwise every bounded result slowly gets promoted into a worldview and the caveats become decorative trim.

So here are the questions I would still be nervous answering strongly.

## Does AI make people better at the work, or better only while AI is there?

We now have direct evidence that those are different outcomes.

Bastani and colleagues showed a setting where students looked much better during AI-assisted practice and the unrestricted-GPT group later performed worse than control after the tool was removed. The customer-support evidence points in another direction: workers previously exposed to AI appeared to retain some improved behavior during periods when suggestions were unavailable.

That is enough to reject the shortcut `better with AI = durable learning`.

It is nowhere near enough to tell us the long-run skill story for professional knowledge work.

I would like to know what happens to analysts, developers, researchers, designers, lawyers, and other workers after months or years of using systems that draft, critique, search, summarize, and increasingly perform the hard middle of the task. Which interaction patterns teach reusable structure? Which encourage dependency? Does trying first and seeing AI output second change retention? Does expertise protect against atrophy, or simply change where it occurs?

The current corpus does not settle those questions.

That is why this report stops at a non-equivalence claim instead of saying `AI deskills people` or its equally premature opposite.

## What happens when individual gains meet the organization?

We have evidence for individual and local gains. We also have examples where those gains do not cleanly answer broader questions.

A worker can save time on email without a detectable broad reorganization of measured task activity. Writers can produce higher-rated stories while the collection of stories becomes more similar. A human can perform better with AI without the combined system beating the best standalone actor.

Those results tell us to keep levels of analysis separate.

They do not give us a mature theory of organizational transformation.

The harder questions are about redesign. What happens when a company changes staffing, approval paths, handoffs, incentives, training, or job boundaries because AI is available? Do local time savings accumulate, disappear into more work, or move the bottleneck somewhere else? Does one group's gain create review burden for another? What happens to coordination when multiple workers and agents generate far more intermediate material than before?

Most `AI productivity` arguments become much more interesting once the unit stops being one worker completing one task.

We are not there yet.

## Can people learn to choose the right human-AI configuration?

Section 3 argued that configuration is part of the intervention. That leaves a practical problem: somebody still has to choose the configuration.

The jagged-frontier evidence tells us that task/model fit can vary in ways that are not obvious. Structured experiments in fact-checking and radiology show that routing or selective automation can outperform routine direct assistance in particular settings. Other experiments show large benefits from direct assistance.

What we do not know well is whether ordinary users can predict those boundaries before they get burned by them.

Can people learn to recognize tasks where the model is likely to help, mislead, or require strong review? Does experience improve that calibration across changing models and tasks? How should uncertainty be surfaced without turning every workflow into a cockpit full of warning lights?

A universal router would be convenient. The evidence currently gives us local comparisons, not one.

## How much verification is enough?

We know several things that do **not** answer this question.

More reviewers are not automatically independent. A deterministic test is only as complete as its oracle. Human review can inspect the wrong property. A strong model critic can be excellent for one failure and weak for another.

Those boundaries support property-first verification.

They do not tell us the optimal economics.

For a real workflow, I would like a cost curve: if I add a deterministic check, one model critic, selective escalation, or full human review, how many important failures does each catch, how many false positives does it create, and how much time does it consume? How does that change across error classes and stakes?

Our own method-cost experiment is one project-specific datapoint. It is useful mostly because it showed how much cost remained unmeasured and how quickly methodology can create its own burden.

There is no general answer yet for `how much checking should this kind of work buy?`

## When does externalized project memory actually help?

This repository is making a large practical bet on externalized state.

We keep sources, evidence records, decisions, revisions, provenance, and historical failures outside any one model conversation. The first half explains why that feels necessary: relevant information can be present without being used, persistent memory can retrieve new facts while stale premises survive, and large contexts can contain distractors.

Those are failure-mode results. They do not validate our particular solution.

I still want the boring comparison nobody has handed us cleanly: months-long professional work using raw chat history versus rolling summaries versus retrieval over authoritative artifacts versus structured editable memory with explicit supersession. Which one improves actual project outcomes? Which costs more to maintain than it saves? At what project size does explicit state management become worthwhile?

The repo is a field case. It is not a randomized trial of itself.

## What happens when AI can produce more than humans can review?

This problem is already practical.

One person can now orchestrate several coding, research, or writing agents that collectively generate more material than that person can read line by line. The obvious response is more automated review. Then the review system can generate more findings than the person can adjudicate.

Congratulations, the bottleneck has become recursive.

We have evidence weakening the idea that more agents or more debate automatically creates safety. We have evidence about reviewer instability, failure-specific auditing, noisy agentic state, and long delegated artifact degradation.

What is missing is the supervision curve.

How many concurrent agents can one person oversee before review quality collapses? What should be sampled? Which exceptions deserve escalation? How do correlated errors move through agent handoffs? When does automated review reduce human burden, and when does it simply replace a pile of generated work with a pile of generated warnings?

For the kind of work this project is actually interested in, that may become one of the central questions.

## Does a better high-level operating model eventually emerge?

We killed one framework and resisted immediately canonizing another.

That does not mean the permanent answer is `there can never be a useful framework`.

Maybe more evidence eventually supports a stable compact model. Maybe different domains develop different useful operating patterns. Maybe configuration, state, verification, and outcome evaluation remain overlapping control problems that are better represented as a graph than a sequence. Maybe Section 7's checklist turns out to be a decent practical compression without deserving scientific authority.

Right now, the evidence does not force the choice.

That ambiguity is not a hole I want to fill with branding.

## The field will move underneath this report

There is one final uncertainty that has nothing to do with our research design: the object itself changes quickly.

Model capability changes. Context windows change. Tool use improves. Interfaces change. Prices change. Organizations learn how to deploy the systems differently. A result involving a 2023 model can remain conceptually useful while becoming a poor estimate of 2026 performance.

Some findings should age better than others. `A test only establishes what its oracle specifies` is not especially model-version-sensitive. Exact task-performance numbers, reviewer rankings, interface comparisons, and allocation policies can be much more fragile.

That means this report needs version awareness even after publication. The receipts matter partly because readers should be able to tell which conclusions depend on fast-moving capabilities and which are broader measurement or reasoning boundaries.

## Uncertainty is allowed to remain expensive

The project started with a strong temptation to turn a messy subject into a memorable framework.

The better outcome has been narrower claims and sharper unanswered questions.

I do not know the universal human-AI allocation rule. I do not know the long-run skill effect of persistent AI use. I do not know the optimal verification budget. I do not know whether structured project memory earns its maintenance cost across domains. I do not know the supervision capacity of one human managing many agents. I do not know whether a stable replacement framework will eventually deserve to exist.

Those are not reasons to ignore the evidence we do have.

They are boundaries around what we should build on top of it.

The next good experiment should be pulled by one of those boundaries because a real decision needs a stronger answer. It should not exist because the PDF folder looked lonely.