# REV-0001 — Zero-context adversarial repository review

```yaml
id: REV-0001
date: 2026-09-05
status: reviewed
review_type: cold-adversarial-repo-review
reviewer_context: "Reviewer was given access to the private GitHub repository with no project backstory and instructed to explore independently."
raw_artifact_status: "Original response preserved in the working ChatGPT project/conversation; raw transcript export not yet mirrored into Git."
related_decisions:
  - DEC-0005
  - DEC-0006
  - DEC-0007
related_experiments:
  - EXP-0001
```

## Original prompt

> Review my newest repo on GitHub, which is set to private and with zero context and fresh eyes give me your honest feedback as to what I’m doing there take on a few different adversarial roles and critique deeply

## Why this review matters

This was intentionally not a collaborative review from a model already steeped in the project's framing. The reviewer had to infer the purpose and architecture from the repository itself. That makes failures of discoverability, stale state, ambiguous semantics, and accidental self-confirmation especially useful signals.

## Strongest critiques

### 1. The framework can survive by becoming unfalsifiably broad

The reviewer argued that repeated counterevidence could merely cause CHOOSE, GROUND, COLLABORATE, VERIFY, and COMPOUND to absorb more caveats until the framework becomes true by definition.

Action: created `research/framework-kill-criteria.md` with explicit merge/demote/kill conditions and whole-framework abandonment criteria.

### 2. The repository is already a graph/database implemented in Markdown

The reviewer identified Source, Evidence, Claim, Decision, ResearchGap, DeepResearchRun, Experiment, ManuscriptSection, and ContextPack as logical entities whose integrity rules are currently prose.

It also caught synchronization pressure in manually maintained state, including stale summary material.

Action: accepted `DEC-0005`. Keep Markdown as the human interface, but build a small parser/validator/generator for deterministic integrity checks before the next major ledger expansion.

### 3. Reproducibility/version semantics are weaker than the rhetoric

The reviewer noted empty source hashes and the ambiguity of `canonical` when an exact artifact version may be unpinned, mutable, incompletely extracted, or not independently checked.

Action: source template now records source version, artifact status, hash when available, and review provenance. `DEC-0007` proposes splitting source state into orthogonal dimensions rather than continuing to overload one status field.

### 4. Multiple AI artifacts can still be one epistemic event

A model can read a paper, make the source record, extract EVDs, interpret them, update the literature map, recommend a decision, and later review the claim. Counting those artifacts as independent review would be fake redundancy.

Action: accepted `DEC-0006`. New source/evidence/claim templates record compact extraction/synthesis/review provenance, including model/run/source fingerprint and whether a critic was blind to prior reasoning when known.

### 5. The five verbs are probably not the most novel product

The reviewer judged the standalone framework as much less novel than the total system. The stronger contribution is instrumenting AI-assisted intellectual work: provenance, state, allocation, verification, falsification, context, revision, and eventually measured failure/correction rates.

Action: README now explicitly says the five verbs are provisional shorthand, not the product, and elevates engineering the epistemic environment as the stronger emerging thesis.

### 6. Methodological rigor can become elaborate procrastination

The reviewer argued that the system may spend ten hours proving we did not need to spend one hour reading a paper.

Action: created `EXP-0001` to measure research-workflow overhead against important errors prevented, later rework, retrieval quality, and synchronization failures. The methodology does not get to declare itself useful without paying this bill.

### 7. The claim layer remains mostly untested

The reviewer correctly noted that source -> evidence is easier than synthesizing multiple heterogeneous EVDs into a useful, scoped, non-banal, non-overstated claim.

Action: no victory lap. Claim synthesis remains a future stress test, and the claim template now prefers evidence-level support and records synthesis/review provenance.

## Where the review was snapshot-stale

Some concrete examples reflected the repository state at the time of the cold read. In particular, research-gap tracking and the evidence ledger continued changing during the same work session. That does not weaken the general synchronization critique; if anything, rapid state change is why deterministic integrity checks are becoming necessary.

## Bottom line

The reviewer rated the total project much more highly than the novelty of the five-part framework and identified the central implementation risk as the gap between a conceptually rigorous research architecture and mechanically enforced integrity.

That critique is accepted.

The next infrastructure milestone is therefore not a full database application. It is the smallest executable research-integrity layer that can catch failures we can define deterministically, while leaving substantive judgment to evidence and review.
