# AI Work Autopsy

> We used AI to write a report about using AI.
>
> That sounds like a terrible idea.
>
> So we kept the evidence.

This repository is the working record behind a research project about how people actually work well with generative AI when the work is complex enough that prompting tips stop being useful.

It contains the manuscript, research notes, source provenance, atomic evidence, experiments, rejected ideas, AI-assisted drafts, critiques, decision records, verification work, and eventually selected conversation transcripts showing how the conclusions changed over time.

The point is not just to publish the finished report.

**The point is to show how the report was made.**

If the paper argues that AI-assisted work should be grounded, inspectable, iterative, adversarial, and verifiable, this repository is where we try to prove that by doing it that way.

Some of this will be polished. Some of it will be wrong. Some of it will consist of an AI confidently suggesting something stupid and me enthusiastically agreeing with it before we both figure out what happened.

That is intentional.

The sausage factory is part of the product.

---

## What we're actually trying to figure out

The working question is:

> **What does competent AI-assisted knowledge work actually look like when you stop judging the prompt and start judging the work?**

The stronger emerging thesis is not that everyone needs a clever five-step prompt framework.

It is this:

> **When AI-assisted work becomes too large, fast, or persistent for one human to casually hold, inspect, and remember, the important skill is engineering the epistemic environment around the work: task allocation, context, provenance, verification, challenge, state, revision, and measurement.**

The current shorthand is:

**Choose -> Ground -> Collaborate -> Verify -> Compound**

That framework is provisional and is not the product. It exists to be attacked, merged, renamed, demoted, or killed if the evidence does not support it. The explicit kill conditions live in [`research/framework-kill-criteria.md`](research/framework-kill-criteria.md).

## This repo is also the playbook

Eventually this repository should serve three jobs:

1. **Report** — what we concluded.
2. **Receipts** — how we got there.
3. **Reference implementation** — a workflow someone else can fork, inspect, test, and adapt for their own AI-assisted project.

That means the process is a first-class deliverable. Commit history, source records, failed experiments, model critiques, decisions, corrections, and eventually integrity checks are not project debris. They are part of the evidence.

The important chain is:

```text
source -> atomic evidence -> claim -> manuscript
```

with decisions, research gaps, experiments, and review provenance surrounding that chain.

## Working style

The tonal reference is partly the old hacker/phreak zine tradition: explain the actual mechanism, show the weird parts, include enough detail to reproduce the work, and maintain a healthy level of hostility toward bullshit.

But this is not hacker-zine cosplay. It should sound like **my** version of that: informal, sarcastic, self-deprecating, technically precise when it matters, a little rough around the edges, and willing to make fun of itself when warranted.

The research can be rigorous without sounding like somebody tranquilized a management consultant and turned the transcript into a PDF.

See [`VOICE.md`](VOICE.md) for the working editorial guide.

## Core rules

- **Question yourself as hard as you question the AI.**
- Prefer primary evidence over descriptions of evidence.
- Separate what a source measured from what its authors concluded and from what we infer.
- Verification is **routing, not a staircase**: define the failure first, then use checks that can actually observe it.
- Deterministic checks are excellent only for the properties their oracle actually specifies.
- An AI critic is another fallible detector, not a magic truth machine.
- Reserve human attention for ambiguity, intent, expensive residual risk, and judgment that other checks cannot settle.
- Preserve rejected ideas and why they were rejected.
- Treat source provenance, source version, caveats, and review provenance as data rather than footnote cleanup.
- Keep the repository larger than any single model context; construct bounded context for bounded work.
- Measure whether this methodology saves errors or merely manufactures paperwork.
- Assume every committed byte may eventually become public.

See [`workflow/VERIFICATION.md`](workflow/VERIFICATION.md) for the current verification architecture.

## Current structure

```text
.
├── README.md
├── PROJECT_CHARTER.md
├── VOICE.md
├── decisions/
│   ├── DECISION_TEMPLATE.md
│   └── DEC-*.md
├── experiments/
│   └── EXP-*.md
├── research/
│   ├── README.md
│   ├── SOURCE_TEMPLATE.md
│   ├── EVIDENCE_TEMPLATE.md
│   ├── CLAIM_TEMPLATE.md
│   ├── framework-kill-criteria.md
│   ├── sources/
│   ├── evidence/
│   ├── deep-research/
│   ├── literature-map.md
│   └── research-gaps.md
└── workflow/
    ├── CONTEXT_PACKS.md
    └── VERIFICATION.md
```

This tree is now large enough that manually keeping indexes synchronized is itself becoming a research problem. One of the next project milestones is a small research-integrity engine that can parse the structured records, validate references and status rules, and generate reports instead of relying entirely on human/LLM conscientiousness.

That is not infrastructure cosplay. If the repo claims to teach inspectable AI-assisted work, its own state should eventually be mechanically inspectable too.

## Publication and privacy

This repository is private during active development, but the plan is to make it public after the report is released.

So the standing assumption is simple:

> **If it is committed, imagine a stranger reading it later.**

Raw private transcripts, confidential work material, credentials, personally sensitive information, and copyrighted source binaries without redistribution permission do not belong in Git history.

Where a source cannot be redistributed, we can still preserve provenance: canonical URL, DOI, retrieval date, version, hash when available, notes, licensing information, permitted excerpts, and the exact evidence extracted from it.

## Why "Autopsy"?

Because this project is not supposed to be another testimonial about how AI made everything amazing.

We are dissecting the work.

What actually helped? What only *felt* productive? Where did the model fail? Where did the human poison the reasoning first? What should be automated? What should be tested? What deserves independent review? What happens when generated output becomes too large to casually inspect? How much does all this verification cost? When does the methodology itself become the new bullshit?

The finished report should be whatever survives that process.
