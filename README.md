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

That sentence is a project synthesis, not a single literature result.

The project originally used this shorthand as a research scaffold:

**Choose -> Ground -> Collaborate -> Verify -> Compound**

After the first five evidence-backed claim syntheses, we ran the framework through its own kill criteria and a fresh blind external audit.

**It did not survive as the organizing model.**

`DEC-0009` retires the five-verb chain as the project's current framework. The verbs remain in the historical record because they generated useful research questions, but the evidence no longer supports treating them as five peer boxes in a sequence.

We then tested the upstream selection problem directly in `EXP-0009`: the reviewed corpus was stripped of project claim/framework labels and clustered blindly, while a separate stateless condition searched externally without seeing our corpus or current structure.

The blind clustering produced overlapping problem clusters rather than regenerating the five-verb chain or one uniquely obvious compact replacement. External discovery also found real omitted/progression gaps, which were later ingested and adjudicated through Issue #24. The result was **better claim boundaries and two new bounded claims, not a replacement framework**.

The current claim ledger contains seven supported claims covering:

- AI/model review versus actual epistemic independence;
- direct assistance versus alternative allocation/configuration;
- information availability/retrieval versus reliable use;
- verifier type versus verifier adequacy;
- transfer of AI effects across tasks, populations, designs, outcomes, and horizons;
- assisted performance versus later unaided human performance;
- individual/local gains versus collective or organizational improvement.

These are evidence boundaries, not seven steps.

The manuscript phase is now testing whether those surviving boundaries can be turned into a coherent practitioner argument **without** smuggling in another ontology just because readers like diagrams.

See:

- [`manuscript/`](manuscript/)
- [`research/claims/README.md`](research/claims/README.md)
- [`research/framework-kill-criteria.md`](research/framework-kill-criteria.md)
- [`research/framework-autopsy-v1-final.md`](research/framework-autopsy-v1-final.md)
- [`decisions/DEC-0009-retire-five-verb-framework.md`](decisions/DEC-0009-retire-five-verb-framework.md)
- [`experiments/EXP-0009/`](experiments/EXP-0009/)

## This repo is also the playbook

Eventually this repository should serve three jobs:

1. **Report** — what we concluded.
2. **Receipts** — how we got there.
3. **Reference implementation** — a workflow someone else can fork, inspect, test, and adapt for their own AI-assisted project.

That means the process is a first-class deliverable. Commit history, source records, failed experiments, model critiques, decisions, corrections, and integrity checks are not project debris. They are part of the evidence.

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
- Verification is treated as **routing/matching, not a staircase**: define the failure first, then use checks that can actually observe it. This is an evidence-informed operating policy, not a literature-proven universal architecture.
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
├── manuscript/
│   ├── README.md
│   ├── outline-v0.md
│   ├── claim-map-v0.md
│   └── support-audit-v0.md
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
│   ├── claims/
│   ├── deep-research/
│   ├── literature-map.md
│   └── research-gaps.md
├── reviews/
├── tools/
│   └── research_integrity.py
└── workflow/
    ├── CONTEXT_PACKS.md
    └── VERIFICATION.md
```

The repository crossed the point where manually keeping this graph synchronized was trustworthy, so it now has a small Research Integrity Engine and CI checks for deterministic invariants such as record IDs, references, status rules, derived claim/evidence backlinks, and ledger-index synchronization.

That tool intentionally does **not** decide whether a paper was interpreted fairly or whether a claim is true. One of the project's recurring lessons is that an executable oracle is useful only for the property it actually specifies.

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

The original five-verb framework is now one of the things on the table.

That is the point.

The finished report should be whatever survives that process.
