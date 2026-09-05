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

## Current working model

**Choose -> Ground -> Collaborate -> Verify -> Compound**

The five verbs are a working map, **not a mandatory sequential maturity ladder**.

`CHOOSE` includes choosing the human/AI allocation itself: human-only, AI-only, asking, exploration, collaboration, delegation, routing, or escalation. `COLLABORATE` remains an important mode when the task benefits from sustained complementary interaction, but current evidence does not support treating more human-AI interaction as inherently more advanced or more effective. See `DEC-0004`.

This framework remains provisional. It exists to be attacked, tested, split, renamed, or killed if the evidence does not support it.

## First-class deliverables

1. A 30-50 page research-backed report/whitepaper written for intelligent practitioners, not AI consultants.
2. A public repository showing how the report was made.
3. A reusable playbook someone else can fork and apply to their own AI-assisted work.
4. An inspectable research trail: source provenance, claim records, experiments, rejected ideas, critiques, and revisions.

## The process is part of the product

The finished report is not the only artifact that matters.

This repository should eventually let a reader inspect how ideas were formed, challenged, revised, sourced, tested, rejected, and rewritten. Commits, decision records, experiments, review notes, and selected transcripts are evidence.

If the report argues that AI-assisted work should be grounded, inspectable, adversarial, iterative, and verifiable, this repository should demonstrate those principles rather than merely describe them.

## Publication assumption

Assume every committed byte may eventually become public.

That means:

- sanitize private or identifying information before commit;
- never commit credentials or confidential work material;
- archive copyrighted sources only when redistribution is permitted;
- preserve citation, DOI, URL, retrieval date, hash, notes, and permitted excerpts when the source binary cannot be redistributed;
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

## Editorial standard

The report should sound like John, not like a corporation pretending to be a person.

The tonal reference is partly the old hacker-zine tradition: technical, direct, reproducible, mildly hostile to bullshit, and willing to show the machinery. But this is not hacker-zine cosplay. The actual voice must preserve John's existing habits: informal, sarcastic, self-deprecating, rough around the edges, technically precise when precision matters, and comfortable undercutting its own seriousness.

The research can be rigorous without sounding embalmed.

## One rule worth keeping visible

**Question yourself as hard as you question the AI.**

The human can provide a bad premise, selective evidence, a loaded framing, or an incorrect theory. Good AI-assisted work must challenge both sides of the conversation.
