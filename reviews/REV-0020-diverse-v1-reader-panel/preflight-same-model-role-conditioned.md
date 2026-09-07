# REV-0020 preflight — same-model role-conditioned manuscript review

Date: 2026-09-07  
Target manuscript: `manuscript/v1/AI-WORK-AUTOPSY-V1.md`  
Frozen target head: `ff65eb919b61558c040f6875d5070ef1365bbb77`

## Status and interpretation

This is **one GPT-5.6 Sol review process run through ten deliberately different reader lenses**. It is not ten independent reviewers and must not be treated as model/provider diversity, independent empirical evidence, or a substitute for outside human review.

The purpose is bounded: stress the manuscript's reader-facing narrative, method legibility, pacing, genre, and trust surface before the next edit.

## Cross-lens result

The same higher-order weakness recurred under nearly every lens:

> **The manuscript has a recoverable thesis and several strong chapters, but the project journey is distributed across the book instead of carrying the book.**

A reader can understand configuration, state, verification, outcomes, the field guide, and the method autopsy as separate arguments. What is harder to reconstruct is the causal sequence by which this project moved from an attractive five-stage framework to the current smaller set of questions, and why each later chapter became necessary because of an earlier failure.

The most important missing reader-facing layer is a clean distinction between:

1. **how to audit this specific project**, which V1 already supports reasonably well; and
2. **how to recreate a scaled version of the method on another project**, which remains mostly implicit.

## Narrative recovered by the preflight

The strongest recoverable story is:

1. The project began trying to describe competent AI-assisted work with `Choose -> Ground -> Collaborate -> Verify -> Compound`.
2. Because AI was materially participating in the research and writing, the project built provenance, review, falsification, and integrity machinery to make its own reasoning attackable.
3. The evidence and those controls weakened the framework: collaboration was not one universal best arrangement, verification did not belong at one terminal stage, and durable state crossed the Ground/Compound boundary.
4. Framework-blind challenge then exposed a more embarrassing internal failure: materially relevant evidence could already exist in the repository and still fail to progress into the reviewed synthesis path.
5. That failure made the larger work-system problem concrete and motivated the surviving boundaries around configuration, state, verification, and outcomes.
6. The five-stage framework was retired; a smaller provisional field guide survived.
7. The project then audited its own methodology and found that some controls earned their cost while others primarily generated maintenance and self-induced defects.
8. The practical conclusion became proportional: consequential AI-assisted work should be inspectable, falsifiable, revisable, and only as elaborate as the failure surface earns.

V1 contains essentially all of these events. The problem is not missing research; it is that the reader is not given the sequence early enough or often enough for later chapters to feel like consequences rather than categories.

## Lens-by-lens findings

| Lens | Recovered contribution | Main weakness | Verdict |
| --- | --- | --- | --- |
| Intelligent general reader | AI work should be judged as a work system, not only a prompt | Too many conceptual chapter starts; story arrives in fragments | major revision |
| Working AI practitioner | Useful distinctions and a practical field guide | Cannot yet copy the method without reverse-engineering the repo | major revision |
| HCI / CSCW researcher | Strong scope discipline and useful synthesis boundaries | Project chronology sometimes does rhetorical work that should remain clearly separate from empirical evidence | minor-to-major revision |
| Empirical methods reviewer | Good comparator/outcome/level/horizon discipline | Narrative transitions must not imply one causal theory across heterogeneous studies | minor revision if guardrails preserved |
| Software/reliability engineer | State/provenance/check matching are concrete and credible | Wants clearer operational pipeline, failure transitions, and minimum viable implementation | major revision |
| Open-science / research-integrity reviewer | Repository-backed traceability is unusually strong | Reader navigation explains where to inspect more clearly than how to reproduce | major revision |
| Narrative editor / long-form journalist | The framework dying under its own audit is a strong story | Inciting problem, reversal, and payoff are separated by topical essays | major revision |
| AI skeptic / labor-and-power critic | Manuscript avoids naive augmentation claims | Technical control framing could overshadow power/organizational questions if narrative overclaims universality | minor-to-major revision |
| AI-positive maximalist / impatient builder | Appreciates proportionality and anti-ceremony conclusion | Needs a much clearer statement of when none of this machinery is worth using | minor revision |
| Hostile academic reviewer | Transparent practitioner case with inspectable provenance | Genre/contribution and reproducible method need to be explicit enough to survive 'interesting blog post with a large repo' criticism | major revision |

## Common answers to the core questions

### What story does the manuscript tell?

Most lenses recover the pieces but only the narrative/editor lens naturally reconstructs the full journey. That is a warning sign. A manuscript with this much project history should not require a specialist reader to infer the dramatic structure.

### What did the project actually do, in chronological order?

Readers can usually recover:

`initial framework -> evidence review -> framework challenge -> framework retirement -> field guide -> method autopsy`

But they frequently miss or misplace the critical middle event:

`framework-blind selection challenge -> discovery/progression gap -> newly relevant evidence changes synthesis`

That event should be promoted because it is the strongest internal demonstration that 'information exists' is weaker than 'information controls the work.'

### Where does the narrative thread weaken?

The first clear break is after the framework autopsy. Section 3 begins as a new topical essay rather than as the consequence of `Collaborate` failing as a default stage. The same reset happens between later empirical chapters.

### Can a reader reproduce the method?

Not reliably from the manuscript alone. Readers can infer principles but not a stable sequence. A reproduction layer should explicitly separate:

- **reproduce this project** — repository/version, claim -> evidence -> source traversal, decisions/reviews/experiments, deterministic checks, failed/superseded history;
- **recreate the method** — bounded question, kill criteria, source versioning, atomic evidence, claim separation, synthesis, targeted challenge, adjudication, selection challenge, supersession, publication, cost accounting.

## Recommended structural edit

1. Add a short `How this project unfolded` chronology near the opening.
2. End Sections 2–6 with causal handoffs explaining why the next problem became unavoidable.
3. Use the dead framework and the already-present-but-unused Cui paper as recurring anchors.
4. Keep the empirical chapters largely intact; do not manufacture narrative unity by widening their evidence.
5. Add one explicit `How to recreate this` chapter or equivalent substantial section.
6. Give three process scales: light, medium, heavy.
7. Reframe the method-autopsy chapter as the payoff: **did the method earn its keep?**
8. Keep the final repository navigation, but add a short `start here depending on what you want` exit map.

## Guardrail

The next edit should create narrative unity through **chronology, transitions, incident selection, and method explanation**, not by turning configuration/state/verification/outcomes into one empirically established universal framework.

## Preflight verdict

**Major narrative revision; no new broad empirical research required.**

V1 is a strong compression baseline. The next draft should preserve its evidence discipline while making the journey visible enough that a fresh reader can explain both **what happened to the project's original idea** and **how to run a smaller version of the process themselves**.