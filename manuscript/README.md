# Manuscript layer

This directory is the reader-facing synthesis layer of AI Work Autopsy.

It is deliberately **not** the canonical evidence ledger, source archive, experiment log, or decision graveyard. Those layers already exist elsewhere in the repository. The manuscript's job is to explain what survived them.

## What belongs here

Reader-facing material may use four kinds of assertions:

1. **Claim-backed empirical synthesis** — traceable to a supported `CLM-*` record and its reviewed `EVD-*` support.
2. **Methodological result** — traceable to a project experiment, review, decision, or integrity failure/correction.
3. **Field observation** — explicitly labeled as an observation from this project's own work rather than external evidence.
4. **Interpretation / practitioner implication** — an argument drawn from the evidence or project experience, labeled as interpretation rather than quietly promoted into an empirical fact.

Open questions remain open questions. The manuscript should not invent a claim simply because a chapter would read more smoothly if one existed.

## Traceability rule

The useful chain remains:

`source -> atomic evidence -> claim -> manuscript`

A manuscript sentence does not need to reproduce the ledger, but important empirical assertions should be easy to trace back to the claim and evidence that warrant them.

Methodological claims about *this project* should point to the relevant experiment, review, decision, or commit-level receipt rather than being rewritten as folklore after the fact.

## The graveyard stays visible

The original five-verb scaffold — `Choose -> Ground -> Collaborate -> Verify -> Compound` — is historical material, not the current manuscript outline.

Its retirement is part of the result. The manuscript should explain:

- why the scaffold initially seemed useful;
- what evidence/review pressure broke it;
- what underlying concerns survived;
- why the project refused to immediately replace it with another neat diagram.

Do not silently rewrite earlier project stages as if the current view was obvious from the beginning.

## No framework smuggling

Editorial organization is not automatically a framework.

Chapters may group related problems for readability, but those groupings should not become a new ontology merely because they have headings. In particular:

- the seven current claims are not seven sequential steps;
- overlapping claims may appear in multiple chapters;
- cross-cutting variables such as assistance/interface design can remain cross-cutting;
- a useful practitioner checklist does not have to pretend to be a universal causal model.

If a future replacement framework emerges, it must earn that status separately.

## Three reader depths

The eventual project should support three depths without forcing every reader through the full archive:

### 5-minute layer

What changed our mind? What survived? What should a competent practitioner stop assuming?

### 30-minute layer

The main empirical claims, the framework autopsy, the most important experiments, and the practical consequences.

### Full archaeology

The repository itself: source provenance, EVDs, claims, reviews, experiments, decisions, failed ideas, integrity checks, and selected process receipts.

The manuscript should point downward into the archaeology rather than trying to reproduce all of it.

## Current status

`outline-v0.md` and `claim-map-v0.md` are architectural working documents, not polished report prose. Their job is to expose missing logic and bad narrative shortcuts before we spend time making sentences pretty.
