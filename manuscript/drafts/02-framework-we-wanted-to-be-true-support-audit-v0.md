# Support audit — Section 2: The framework we wanted to be true

Status: **producer semantic-drift / support audit**

Draft audited: `manuscript/drafts/02-framework-we-wanted-to-be-true-v0.md`

Primary support:

- `research/framework-kill-criteria.md`
- `research/framework-autopsy-v1-final.md`
- `decisions/DEC-0009-retire-five-verb-framework.md`
- `experiments/EXP-0009/analysis/EXP-0009-blind-cluster-unblinding.md`
- `research/claims/CLM-0002-collaboration-is-not-interaction-intensity.md`
- relevant CLM-0001/0003/0004/0005 boundaries where the prose summarizes why the original boxes changed shape.

This audit distinguishes project-history/method results from external empirical claims. The section is mostly a history of **what this project did and why**, not a claim that the project's final ontology is universally correct.

## Section-by-section audit

### Opening description of the five verbs

**Basis:** historical project scaffold.

Supported as project history. The descriptions of Choose/Ground/Collaborate/Verify/Compound are faithful shorthand for how the scaffold was being used.

Interpretive flourishes such as `verbs are a warning sign somebody is about to make a slide deck` are voice, not empirical claims.

### Kill criteria / anti-loophole rule

**Basis:** `research/framework-kill-criteria.md`.

Directly supported. The draft accurately preserves the whole-framework triggers:

- simpler model;
- evidence clusters differently;
- operational distinctness failure;
- project experiments contradicting the diagram.

The `common sense with arrows` line is a reader-facing paraphrase of the kill criterion that the framework becomes tautological.

### Collaboration demotion

**Basis:** CLM-0002 + DEC-0009 + framework autopsy.

Supported with one revision already applied.

The initial draft said `Sometimes the AI alone outperformed the human+AI combination.` That was too loose relative to CLM-0002's actual comparison. The revised prose now says:

> Across the later meta-analytic evidence, the human+AI combination did not reliably beat whichever standalone actor was better.

That matches the augmentation-versus-synergy boundary without implying AI-only is generally superior.

`Collaboration is one possible configuration rather than a universal stage` is a project synthesis explicitly supported by DEC-0009.

### Ground / Compound overlap

**Basis:** framework autopsy + DEC-0009 + CLM-0003 / source-state work.

Supported as a methodological synthesis.

The examples about stale decisions, superseded sources, retained state, and relevant evidence existing without conditioning current work are illustrative project-level examples. They should not be read as independent external-study results.

The important factual project conclusion is directly supported: COMPOUND split across durable state/provenance/freshness concerns and deployment feedback/adaptation, so it no longer earned peer top-level status.

### Verification becoming cross-cutting

**Basis:** framework autopsy + CLM-0001 + CLM-0004.

Supported, but much of the prose is practitioner synthesis rather than one experimental finding.

The draft correctly preserves:

- another model call is not automatically independent scrutiny;
- verifier type does not establish verifier adequacy;
- deterministic checks are bounded by the property their oracle specifies;
- failed checks can trigger reallocation/escalation/revision rather than merely terminate a final verification stage.

The sentence `Sometimes verification changes whether AI should be trusted with the next step` is deliberately framed as workflow synthesis, not literature theorem.

### Arrow-chain failure

**Basis:** framework autopsy + DEC-0009.

Directly supported as project methodology/history.

The draft does not claim that all AI work is non-sequential. It says the project's own evidence/claims no longer warranted presenting these five concerns as one arrow sequence.

### Producer + blind framework autopsy

**Basis:** framework autopsy final + DEC-0009.

Supported with the critical independence caveat preserved.

The prose explicitly says the producer and blind critique were separate model-mediated analyses and that separate runs are provenance-distinct, **not independent evidence by default**.

This prevents the manuscript from turning procedural separation into fake corroboration.

### Replacement candidates

**Basis:** framework autopsy final + DEC-0009.

Directly supported:

Producer candidate:
- Allocate
- State
- Evaluate
- Adapt

Blind critic candidate:
- Allocate
- Condition
- Evaluate

The draft correctly says neither was canonized.

The phrase `framework design by aesthetic vote` is interpretive commentary on why a second same-packet critic was not considered a sufficient ontology-selection mechanism.

### EXP-0009 setup

**Basis:** `EXP-0009-blind-cluster-unblinding.md` and frozen corpus receipts.

Directly supported:

- framework-scrubbed corpus;
- 98 reviewed EVD records;
- 73 opaque source families;
- canonical project identifiers / interpretive fields withheld from the blind corpus;
- blind inductive clustering after the freeze.

No prose claim depends on the external-discovery half of EXP-0009 here; that is fine because this section's job is the framework-selection-bias test.

### EXP-0009 result

**Basis:** `EXP-0009-blind-cluster-unblinding.md`.

Directly supported:

- 15 clusters;
- 0 orphans;
- cross-cutting relations;
- forced-fit warnings;
- compact-ontology verdict `ambiguous`.

The draft explicitly rejects the invalid inference `15 clusters = 15 true categories of AI work`.

It also preserves the important corpus-composition caveat: DR-0002 methodological infrastructure occupies a substantial portion of the blind map.

### Claim correspondence after unblinding

**Basis:** EXP-0009 correspondence table.

Supported:

- allocation / CLM-0002 recovered cleanly;
- context/state / CLM-0003 cleanly or partially recovered across C07/C10;
- evaluation/reviewer reliability partially corresponds to CLM-0001/0004;
- task fit / heterogeneity cleanly corresponds to CLM-0005;
- C14 critical-thinking / trust / metacognition had no single current canonical claim counterpart.

The prose correctly presents this as correspondence, not independent corroboration.

### What EXP-0009 changed

The first draft risked saying EXP-0009 itself `answered the framework question`, which could imply it killed the original framework after the fact.

Revised wording now says it answered the **remaining replacement question**:

> EXP-0009 gave us no warrant to canonize another compact framework yet.

This matches project chronology. DEC-0009 had already retired the five verbs; EXP-0009 stress-tested whether a replacement should be canonized and whether framework-shaped evidence selection had distorted the corpus.

### `Research bait` and usefulness of failure

**Basis:** framework autopsy final explicitly calls the original scaffold useful research bait / a useful first scaffold.

Supported as project-method interpretation.

The draft initially said the framework generated `search terms`; the canonical history more clearly supports useful questions, hypotheses, and organization of the first research batch. The V1 prose narrows to `hypotheses, boundaries, and questions`.

### `What survived instead`

**Basis:** DEC-0009 / framework autopsy / current claim map.

This is **practitioner synthesis**, not a replacement ontology.

The draft explicitly says the four recurring problems are not universal stages, exhaustive components, or a new framework. That caveat is necessary because this is the highest-risk paragraph for smuggling ALLOCATE/STATE/EVALUATE/ADAPT back in through reader-friendly prose.

Current wording is acceptable because it frames them as recurring questions and immediately denies framework status.

## Risks checked

### Causality

No major unsupported causal claim introduced.

The chapter says what the project changed in response to its evidence/reviews; it does not claim the old framework caused empirical outcomes.

### Quantification

Only EXP-0009 receipt counts are used quantitatively: 98 records, 73 source families, 15 clusters, 0 orphans. These are direct run/artifact facts.

### Universality

The chapter repeatedly scopes conclusions to **this project's organizing model** and refuses to promote the replacement candidates into universal AI-work ontology.

### Reviewer independence

Preserved correctly: blind/producer separation is provenance, not automatic epistemic independence.

### Framework smuggling

Current risk: **controlled but nonzero**.

The final four bullets could easily become a replacement framework during later editing. Preserve these protections:

- call them recurring problems/questions;
- do not brand or number them as stages;
- do not add arrows;
- do not say EXP-0009 discovered exactly these four categories;
- allow overlapping claims and additional themes such as trust/metacognition to remain visible.

## Audit result

**PASS WITH REVISIONS APPLIED.**

The V1 draft stays inside the canonical project-method record. Its central reader-facing argument is warranted:

> The five-verb scaffold was useful enough to generate research, but once the project's own supported claims and explicit kill criteria stopped matching the five peer boxes and arrow sequence, the project retired it. A later framework-blind clustering stress test did not warrant immediate canonization of a compact replacement.

No new empirical claim is required for this chapter.

No new blind/API review is warranted for this chapter alone. The next reader review should evaluate multiple prose sections together so it can test argument continuity rather than isolated chapter preference.
