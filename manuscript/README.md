# Manuscript layer

This directory is the reader-facing synthesis layer of AI Work Autopsy.

It is deliberately **not** the canonical evidence ledger, source archive, experiment log, or decision graveyard. Those layers already exist elsewhere in the repository. The manuscript's job is to explain what survived them.

## Current reader-facing manuscript

John Crafts approved **V6.7** on December 16, 2026. The [standalone reading proof](graphics/v6.7/reading-proof.html) is frozen for human review. Download it and open it in a browser. It includes the cover, ten illustrations, four expandable records and two CSV downloads.

[Markdown manuscript](v3/AI-WORK-AUTOPSY-V3.1-READER-DRAFT-v6.7.md) · [Acceptance record](v3/V3.1-V6.7-AUTHOR-ACCEPTANCE-2026-12-16.md) · [Version history](v3/README.md)

## Historical V1 / EDIT-0003

The earlier assembled edition remains under [`manuscript/v1/`](v1/).

Start with:

- [`v1/README.md`](v1/README.md) — version, title, reading order, and authority boundary;
- [`v1/AI-WORK-AUTOPSY-V1.md`](v1/AI-WORK-AUTOPSY-V1.md) — assembled manuscript;
- [`v1/REFERENCES.md`](v1/REFERENCES.md) — reader-facing source navigation;
- [`v1/EDIT-0003-AUDIT.md`](v1/EDIT-0003-AUDIT.md) — REV-0019 adjudication implementation and semantic-drift audit.

The earlier section drafts remain under [`drafts/`](drafts/) as preserved manuscript history. They should not be silently rewritten to make V1 look inevitable.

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

## Receipt map

A reader should be able to move down from prose into progressively lower-level receipts:

- **Current claims:** [`research/claims/README.md`](../research/claims/README.md)
- **Claim records:** [`research/claims/`](../research/claims/)
- **Atomic evidence:** [`research/evidence/`](../research/evidence/)
- **Source provenance:** [`research/sources/`](../research/sources/)
- **Research map/gaps:** [`research/literature-map.md`](../research/literature-map.md), [`research/research-gaps.md`](../research/research-gaps.md)
- **Experiments:** [`experiments/`](../experiments/)
- **Adversarial reviews:** [`reviews/`](../reviews/)
- **Decisions / framework graveyard:** [`decisions/`](../decisions/), especially `DEC-0009`
- **Verification architecture:** [`workflow/VERIFICATION.md`](../workflow/VERIFICATION.md)
- **Integrity tooling:** [`tools/research_integrity.py`](../tools/research_integrity.py)
- **Method-cost work:** [`experiments/EXP-0001/`](../experiments/EXP-0001/)

The existence of receipts is not proof that the conclusions are correct. It is an invitation to inspect how they were produced and attack them at the right layer.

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

## Preserved architecture documents

- `outline-v0.md` — the architecture used to start the prose phase, not the V1 manuscript.
- `claim-map-v0.md` — editorial relationship map for the seven supported claims; explicitly not an ontology.
- `support-audit-v0.md` — the original section-by-section support audit before full-manuscript editing.

V1 is downstream of those documents and REV-0019. The canonical evidence authority still lives below the manuscript layer.
