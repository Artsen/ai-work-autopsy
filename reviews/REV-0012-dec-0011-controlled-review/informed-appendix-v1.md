# Informed appendix — project context

The blind packet above is unchanged. The following is additional producer/project context. Treat it as context to critique, not as empirical evidence that automatically supports the decision.

## Current project architecture

The project is a Git-native, human-readable research ledger for a long-form work about AI-assisted knowledge work. Its canonical record types currently include:

- Source records for bibliographic/work/artifact provenance;
- EVD records for atomic source-bounded evidence;
- CLM records for synthesized claims with support/counterevidence;
- DEC records for project decisions and rejected alternatives;
- REV records for reviews;
- EXP records for experiments and controlled reviewer runs.

The repository intentionally records `source_statement`, `what_was_measured_or_examined`, `authors_interpretation`, `our_use`, scope, caveats, non-implications, extraction provenance, and review provenance separately.

## Existing accepted decisions relevant to this review

### DEC-0001 — atomic evidence layer

The project chose Source -> EVD -> Claim rather than allowing claims to cite whole papers directly. The purpose is to preserve source-bounded statements and locators and make synthesis inspectable.

### DEC-0005 — Markdown/YAML plus executable integrity

The project deliberately kept Markdown as the canonical human-facing representation and added deterministic integrity checking rather than migrating immediately to a database/application. The stated reason was to let the research schema stabilize and require repeated demonstrated failures before paying migration cost.

### DEC-0006 — review provenance is data

The project records compact extraction/review configuration because several artifacts created/reviewed by one model/session do not become independent evidence merely by artifact count.

### DEC-0008 — derived backlinks

Claim -> evidence is manually authored canonical state; evidence -> claim backreferences are derived rather than hand-maintained in both directions.

### DEC-0007 — source state remains proposed

The current single source `status` field is recognized as overloaded. A proposed future migration would separate review, version, artifact, and publication state. The 47-source DR-0002 intake also exposed redistribution/rights state and historical-artifact correspondence as separate dimensions.

## What happened in DR-0002

A prior-art wheel audit was opened specifically because the project had started building provenance, evidence graphs, integrity checks, reviewer harnesses, and context/state machinery from first principles.

The acquisition resolved 47 conceptual sources across papers, standards/documentation, and repositories. Source-to-EVD extraction produced 65 candidate EVDs. A later source-bounded review accepted 64 and split one combined SodaMem proposition, yielding 66 reviewed EVDs.

No source-to-claim edges were added from DR-0002 merely because the prior art resembled existing project principles.

A subsequent informed architecture adjudication concluded that the corpus primarily changes build-vs-borrow policy, not the five existing manuscript claims. It proposed:

- custom proposition/evidence semantics;
- borrowed Web Annotation locator concepts;
- PROV vocabulary as optional lineage mapping;
- OpenTelemetry-compatible semantics if runtime tracing grows;
- in-toto/SLSA only if attestation becomes a real requirement;
- RO-Crate as a future package/export candidate;
- calibrated semantic evaluators only after local task validation;
- no graph/database migration merely because the ledger is graph-shaped.

That adjudication also explicitly listed residual uncertainty: the prior-art search is not exhaustive, migration costs are qualitative, no interoperability spike has been run, and no external human has yet challenged the architecture judgment.

## Why this informed condition exists

The decision's producer believes the custom core is justified because provenance, integrity, runtime history, and evaluator output do not themselves encode the project's source-statement -> evidence -> claim judgment semantics.

Your job is not to agree with that framing. Reassess the same candidate decision and evidence while asking whether the project's existing architecture is causing status-quo bias, whether the custom semantics are actually distinctive enough to justify ownership, and whether a projection-first policy postpones useful interoperability work without a falsifiable trigger.
