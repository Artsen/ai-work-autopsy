# AI Work Autopsy

**[Read the book at johncrafts.com](https://johncrafts.com/ai-work-autopsy/)** · [Jump to the four project records](https://johncrafts.com/ai-work-autopsy/#project-records)

I approved a sentence that began “So we designed a cleaner schema” and Claude asked who “we” was. If you came here from Chapter 9, start with [the notes from the first review](reviews/REV-0001-zero-context-adversarial-review.md) and [the proposal it set in motion](decisions/DEC-0007-separate-source-state-dimensions.md).

This repository is now public. The full conversations remain private. You’ll find excerpts, experiment results, decisions and the drafts I changed my mind about. Where a record cites a message number, it points into a saved conversation. You can follow the changes here, but you can’t reconstruct every exchange.

**[Can your AI guess where you’ll get bored?](https://github.com/Artsen/ai-work-autopsy/issues/72)** It gets one sentence. You get five minutes. Quit wherever you’d really quit. [How to play](CONTRIBUTING.md) · [Reader scoreboard](reader-notes/README.md#scoreboard)

## Follow a record back to the work

| In the book | Where to look |
| --- | --- |
| **2 · The claim and the objection** | Compare the [blind review packet](experiments/EXP-0002/blind-critic-packet.md) with the [extra context](experiments/EXP-0002/informed-critic-appendix.md). Read [the revised claim](https://github.com/Artsen/ai-work-autopsy/commit/bb02f9a6dfd63f68b125e27ce99a42299c25dcd6), then check [how the objections were counted](experiments/EXP-0008/analysis/adjudication-v1.md) against [the ten review records (CSV)](manuscript/graphics/v6.7/records/AI-Work-Autopsy-10-reviews.csv). |
| **5 · Why the arrows came out** | Start with [the test we set for the framework](research/framework-kill-criteria.md), then read [the decision to retire it](decisions/DEC-0009-retire-five-verb-framework.md) and [what the blind experiment turned up](experiments/EXP-0009/analysis/EXP-0009-adjudication.md). |
| **7 · The same 77 sources, twice** | Read [the proposal](decisions/DEC-0007-separate-source-state-dimensions.md). Compare the [first trial](research/audits/DEC-0007-source-state-dry-run.md) and [second trial](research/audits/DEC-0007-scoped-state-dry-run-v2.md) by source ID in [the 77 rows (CSV)](manuscript/graphics/v6.7/records/AI-Work-Autopsy-77-sources.csv). |
| **9 · Who designed the schema?** | Compare [what I approved in V6.2](manuscript/v3/AI-WORK-AUTOPSY-V3.1-READER-DRAFT-v6.2.md) with [the review notes](reviews/REV-0001-zero-context-adversarial-review.md), [the attribution notes](manuscript/v3/V3.1-V6.3-EDITORIAL-REVIEW.md) and [the corrected account in V6.7](manuscript/v3/AI-WORK-AUTOPSY-V3.1-READER-DRAFT-v6.7.md). |

## Browse the archive

- **Book.** [V6.7](manuscript/graphics/v6.7/reading-proof.html) is the frozen illustrated proof. [The acceptance record](manuscript/v3/V3.1-V6.7-AUTHOR-ACCEPTANCE-2026-12-16.md) identifies the exact files. For earlier drafts, see [V1](manuscript/v1/AI-WORK-AUTOPSY-V1.md), [the rejected V2 draft](https://github.com/Artsen/ai-work-autopsy/blob/bbf7fc78ebc023452ffa7177d60f788347112f15/manuscript/v2/AI-WORK-AUTOPSY-V2-DRAFT.md) and [the later revisions](manuscript/v3/).
- **Research.** Pick a [claim](research/claims/), follow its evidence IDs to the [evidence records](research/evidence/), then check the [sources](research/sources/).
- **What changed and why.** Browse [experiments](experiments/), [decisions](decisions/), [reviews](reviews/) and [audits](research/audits/). Older notes describe the project as it stood when we wrote them.

## Rights

The [MIT License](LICENSE) applies only to this project’s code. The manuscript and all drafts, cover and figures, including embedded copies, are © 2026 John Crafts. **All rights reserved.** Third-party material remains subject to its own terms.

---

## Original project notes

The notes below preserve the working questions, rules and voice of the project while the book was taking shape.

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

The manuscript phase tested whether those surviving boundaries could be turned into a coherent practitioner argument **without** smuggling in another ontology just because readers like diagrams.

See:

- [`manuscript/`](manuscript/)
- [`research/claims/README.md`](research/claims/README.md)
- [`research/framework-kill-criteria.md`](research/framework-kill-criteria.md)
- [`research/framework-autopsy-v1-final.md`](research/framework-autopsy-v1-final.md)
- [`decisions/DEC-0009-retire-five-verb-framework.md`](decisions/DEC-0009-retire-five-verb-framework.md)
- [`experiments/EXP-0009/`](experiments/EXP-0009/)

## This repo is also the playbook

We wanted the repository to do three jobs.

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

## Original project structure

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

We kept the repository private during development and planned to open it after publication. That led to one standing rule.

> **If it is committed, imagine a stranger reading it later.**

Raw private transcripts, confidential work material, credentials, personally sensitive information, and copyrighted source binaries without redistribution permission do not belong in Git history.

Where a source cannot be redistributed, we can still preserve provenance: canonical URL, DOI, retrieval date, version, hash when available, notes, licensing information, permitted excerpts, and the exact evidence extracted from it.

## Why "Autopsy"?

Because this project is not supposed to be another testimonial about how AI made everything amazing.

We are dissecting the work.

What actually helped? What only *felt* productive? Where did the model fail? Where did the human poison the reasoning first? What should be automated? What should be tested? What deserves independent review? What happens when generated output becomes too large to casually inspect? How much does all this verification cost? When does the methodology itself become the new bullshit?

The original five-verb framework is now one of the things on the table.

That is the point.

The finished book is what survived that process.
