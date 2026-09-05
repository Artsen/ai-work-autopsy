# AI Work Autopsy

> We used AI to write a report about using AI.
>
> That sounds like a terrible idea.
>
> So we kept the evidence.

This repository is the working record behind a research project about how people actually work well with generative AI.

It contains the manuscript, research notes, source provenance, experiments, rejected ideas, AI-assisted drafts, critiques, decision records, verification work, and eventually selected conversation transcripts showing how the conclusions changed over time.

The point is not just to publish the finished report.

**The point is to show how the report was made.**

If the paper argues that AI-assisted work should be grounded, inspectable, iterative, adversarial, and verifiable, this repository is where we try to prove that by doing it that way.

Some of this will be polished. Some of it will be wrong. Some of it will consist of an AI confidently suggesting something stupid and me enthusiastically agreeing with it before we both figure out what happened.

That is intentional.

The sausage factory is part of the product.

---

## What we're trying to figure out

The working question is:

> **What does competent AI-assisted knowledge work actually look like when you stop judging the prompt and start judging the work?**

The current working model is:

**Choose -> Ground -> Collaborate -> Verify -> Compound**

That framework is not sacred. If the research or the work itself proves part of it wrong, the repo should show us killing the bad idea rather than quietly pretending we always knew better.

## This repo is also the playbook

Eventually this repository should serve three jobs:

1. **Report** — what we concluded.
2. **Receipts** — how we got there.
3. **Reference implementation** — a workflow someone else can fork, inspect, and adapt for their own AI-assisted project.

That means the process is a first-class deliverable. Commit history, source records, failed experiments, model critiques, decisions, and corrections are not project debris. They are part of the evidence.

## Working style

The tonal reference is partly the old hacker/phreak zine tradition: explain the actual mechanism, show the weird parts, include enough detail to reproduce the work, and maintain a healthy level of hostility toward bullshit.

But this is not hacker-zine cosplay. It should sound like **my** version of that: informal, sarcastic, self-deprecating, technically precise when it matters, a little rough around the edges, and willing to make fun of itself when warranted.

The research can be rigorous without sounding like somebody tranquilized a management consultant and turned the transcript into a PDF.

See [`VOICE.md`](VOICE.md) for the working editorial guide.

## Core rules

- **Question yourself as hard as you question the AI.**
- Prefer primary evidence over descriptions of evidence.
- Push verification toward the cheapest reliable layer available.
- Do not make humans manually inspect things a deterministic test can settle.
- Preserve rejected ideas and why they were rejected.
- Treat source provenance and caveats as part of the data, not footnote cleanup.
- Keep the repository larger than any single model context; build small context packs for bounded tasks.
- Assume every committed byte may eventually become public.

## Current structure

```text
.
├── PROJECT_CHARTER.md
├── VOICE.md
├── decisions/
│   └── DECISION_TEMPLATE.md
├── research/
│   ├── README.md
│   ├── SOURCE_TEMPLATE.md
│   └── CLAIM_TEMPLATE.md
└── workflow/
    ├── CONTEXT_PACKS.md
    └── VERIFICATION.md
```

This is deliberately small right now. The structure should grow because the project needs it, not because making sixteen empty folders feels productive.

## Publication and privacy

This repository is private during active development, but the plan is to make it public after the report is released.

So the standing assumption is simple:

> **If it is committed, imagine a stranger reading it later.**

Raw private transcripts, confidential work material, credentials, personally sensitive information, and copyrighted source binaries without redistribution permission do not belong in Git history.

Where a source cannot be redistributed, we can still preserve provenance: canonical URL, DOI, retrieval date, hash, notes, licensing information, permitted excerpts, and the exact claims it supports.

## Why "Autopsy"?

Because this project is not supposed to be another testimonial about how AI made everything amazing.

We are dissecting the work.

What actually helped? What only *felt* productive? Where did the model fail? Where did the human poison the reasoning first? What should be automated? What should be tested? What deserves independent review? What happens when generated output becomes too large to casually inspect?

The finished report should be whatever survives that process.
