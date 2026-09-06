# Project Charter

## What this is

AI Work Autopsy is a research project, working manuscript, and eventually public process archive about how people actually work with generative AI when the work is complex enough that prompting tips stop being useful.

The project starts from real AI-assisted work, dissects what helped and what failed, compares those observations against published research, and turns whatever survives that process into a practical operating model.

This is not intended to become another "10 prompts that will change your life" ebook.

## Core question

What does competent AI-assisted knowledge work actually look like when you stop judging the prompt and start judging the work?

## Working thesis

Prompting is an interface skill. AI fluency is a workflow skill.

The useful unit of analysis is not the prompt. It is the human-AI system around the task: how work is selected, grounded, constrained, delegated, challenged, verified, measured, remembered, and improved.

## Current organizing status

The project's original research scaffold was:

**Choose -> Ground -> Collaborate -> Verify -> Compound**

After the first five supported claim syntheses, Framework Autopsy V1 applied the project's explicit kill criteria and compared a producer synthesis against a blind external critique.

`DEC-0009` retires that five-verb chain as the project's **current organizing model**.

The underlying concerns did not all fail. Their boundaries changed enough that the original ontology no longer earned five peer boxes or arrow notation:

- collaboration is one possible allocation mode rather than a mandatory/top-level stage;
- allocation is a revisable hypothesis rather than a one-time correct choice;
- prompt context, intermediate state, and persistent memory cross the old GROUND/COMPOUND boundary;
- verifier adequacy is a cross-cutting evaluation problem rather than a late pipeline stage;
- deployment measurement/revision emerged as a feedback function the old framework handled poorly.

A producer synthesis temporarily described four provisional control problems:

- allocation/configuration;
- information/context/state conditioning;
- artifact evaluation/assurance;
- deployment measurement/feedback.

Those labels remain useful descriptive lenses, but they are **not a settled replacement framework**.

The framework-blind test that the project was waiting for has now been run. `EXP-0009` stripped project labels and claim mappings from the reviewed evidence corpus, asked a fresh model to cluster the evidence inductively, and separately searched upstream for omitted evidence. The blind clustering produced multiple overlapping structures rather than recovering the five-verb chain or one obvious compact replacement. The upstream search also found meaningful selection gaps that were later ingested and reviewed through Issue #24.

That follow-up expanded the claim ledger to seven supported claims, including two new non-equivalence boundaries: assisted performance versus later unaided human performance, and individual/local gains versus collective/organizational outcomes.

The current position is therefore intentional: **the old framework is dead enough to stop organizing the manuscript, while a replacement has not earned canonical status.** Reader-facing synthesis should organize the surviving evidence without converting editorial headings into a new ontology by accident.

The old five verbs remain in project history because they were useful research bait. The project does not get to preserve the diagram merely because it generated productive questions.

## First-class deliverables

1. A 30-50 page research-backed report/whitepaper written for intelligent practitioners, not AI consultants.
2. A public repository showing how the report was made.
3. A reusable playbook someone else can fork and apply to their own AI-assisted work.
4. An inspectable research trail: source provenance, claim records, experiments, rejected ideas, critiques, and revisions.

## The process is part of the product

The finished report is not the only artifact that matters.

This repository should eventually let a reader inspect how ideas were formed, challenged, revised, sourced, tested, rejected, and rewritten. Commits, decision records, experiments, review notes, and selected transcripts are evidence.

If the report argues that AI-assisted work should be grounded, inspectable, adversarial, iterative, and verifiable, this repository should demonstrate those principles rather than merely describe them.

The repo should also preserve where its own proposed methodology failed, was narrowed, or was killed. A framework component losing top-level status is a result, not an embarrassment to hide.

## Publication assumption

Assume every committed byte may eventually become public.

That means:

- sanitize private or identifying information before commit;
- never commit credentials or confidential work material;
- archive copyrighted sources only when redistribution is permitted;
- preserve citation, DOI, URL, retrieval date, version, hash when available, notes, licensing information, permitted excerpts, and the exact evidence extracted from it;
- keep raw conversation exports outside Git until reviewed for publication.

## Research standard

Personal experience is evidence about one person's workflow, not proof of a universal rule.

Where the report makes empirical claims, they should be traceable to external evidence. Where a conclusion is based on field notes, experiments, or personal experience, label it accordingly.

Important claims should record:

- what supports them;
- what weakens or contradicts them;
- scope and limitations;
- what the evidence does **not** establish;
- where the claim appears in the manuscript.

`Supported` should be read as supported at the claim's current wording and scope by the currently reviewed corpus—not as a synonym for universally established fact.

## Editorial standard

The report should sound like John, not like a corporation pretending to be a person.

The tonal reference is partly the old hacker-zine tradition: technical, direct, reproducible, mildly hostile to bullshit, and willing to show the machinery. But this is not hacker-zine cosplay. The actual voice must preserve John's existing habits: informal, sarcastic, self-deprecating, rough around the edges, technically precise when precision matters, and comfortable undercutting its own seriousness.

The research can be rigorous without sounding embalmed.

## One rule worth keeping visible

**Question yourself as hard as you question the AI.**

The human can provide a bad premise, selective evidence, a loaded framing, or an incorrect theory. Good AI-assisted work must challenge both sides of the conversation.
