# REV-0008 adjudication

## Status

`REV-0008` is useful as a repository-wide adversarial review but **is not eligible as the blind critic for EXP-0007** because it inspected the current framework-autopsy branch and saw the producer's emerging replacement hypothesis.

Its value is therefore split into two classes:

1. **independent-ish convergence on repo-level concerns** that were formed before it opened REV-0001, according to the reviewer;
2. **new implementation/methodology criticisms** that can be checked directly against the repository.

## Material findings worth keeping

### 1. Upstream ontology-induced sampling is still weakly controlled

The claim-review machinery is strongest after evidence has already been selected. A blind critic can say that a frozen packet does not support a claim, but cannot detect literature that the project never found because the original framework influenced search terms, source discovery, evidence extraction, and gap definition.

This is a real gap distinct from downstream reviewer independence.

Action: add a framework-blind evidence-selection/clustering stress test after the current framework autopsy.

### 2. `confidence: medium` is underdefined

All five initial supported claims ended up at `medium`, but the repository currently lacks a calibrated rule for what that scalar means.

This risks presenting a multidimensional editorial judgment with the visual authority of measurement.

Action: either operationalize confidence or replace the scalar with explicit dimensions such as directness, evidence quality, independence, consistency, generalizability, and temporal stability. Public language should prefer `supported at its current wording and scope by the currently reviewed corpus`.

### 3. Research Integrity V1.1 has concrete state-gating gaps

The review's implementation criticism was checked against `tools/research_integrity.py` and is valid:

- a `supported` claim is required to have `supporting_evidence`, but the validator does not currently reject support from `extracted`, `disputed`, or `superseded` EVD states;
- accepted decisions validate source/evidence state but do not enforce an analogous state rule for `related_claims`;
- source/evidence fingerprints are recorded or warned about, but the engine does not generally verify that a stored EVD fingerprint still matches the reviewed source artifact.

These are deterministic enough to consider for a later integrity-engine version, with policy decisions required before choosing exact accepted states.

### 4. EXP-0001 measures catches better than cost

The project now records external-call count and human copy/paste burden, but focused synthesis time, review time, synchronization cost, and model/token cost are often unavailable.

That is a serious limitation because EXP-0001's question is fundamentally economic: does the method prevent enough important error to justify its burden?

Action: improve prospective timing/cost capture before the next large claim batch rather than reconstructing elapsed time afterward.

### 5. Auditability and reproducibility need separate promises

The repository can make deterministic artifacts reproducible and AI-assisted reasoning highly traceable/auditable, but a temporary-chat LLM review is not guaranteed to be byte-for-byte replayable later even with a preserved visible prompt.

Action: publication language should distinguish `traceable`, `inspectable`, `auditable`, `approximately replayable`, and `deterministically reproducible` rather than using reproducibility as an umbrella.

### 6. Adoption architecture lags research architecture

The repo is currently optimized for the person who wants all the machinery. A public release needs progressive disclosure:

1. five-minute explanation;
2. one canonical end-to-end autopsy;
3. full research machinery for people who want it.

This is primarily a product/editorial concern, not a research-integrity defect.

## Strong convergence with prior review / current work

REV-0008 independently-ish reinforces several points already in the repository:

- the process/autopsy apparatus is more distinctive than the five verbs;
- the framework risks tautology and may no longer deserve arrow notation;
- methodological overhead can become research theater;
- AI artifact count is not epistemic independence;
- Markdown has become an executable graph/database whether or not the project calls it one;
- a public account of killed ideas and failed rituals is more credible than a polished framework that appears to have been correct from the start.

These should not be counted as new discoveries merely because another reviewer restated them.

## Framework-autopsy relevance

REV-0008's framework conclusions are **context-exposed**. It saw the producer autopsy and the `ALLOCATE / STATE / EVALUATE / ADAPT` candidate, so it cannot independently validate that ontology.

However, one meta-warning is worth preserving for EXP-0007 adjudication:

> Do not replace one suspiciously elegant framework with another merely because the new one is cleaner.

A valid replacement should earn its boundaries through decisions it changes, not acronym quality or diagram symmetry.

## Bottom line

This is a strong review because it did more than praise the repo's self-correction. It identified four concrete next-order problems the project has not yet solved well:

- upstream evidence selection;
- confidence semantics;
- executable state gates/fingerprint verification;
- cost instrumentation.

Those are more valuable than another vote on whether the current framework is aesthetically convincing.
