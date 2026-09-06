# REV-0013 / Informed appendix — project context

Use this appendix only for the informed condition. The blind stimulus remains unchanged.

## Current project architecture

- The repository keeps human-readable Markdown/YAML records for Source, EVD, CLM, DEC, REV, and EXP objects.
- DEC-0005 accepts the executable research ledger as the current engineering representation.
- DEC-0006 treats review provenance as data and explicitly warns that reviewer/artifact count is not evidence independence.
- DEC-0008 prefers derived backreferences rather than manually synchronized graph edges.
- DEC-0011, accepted after controlled adversarial review, keeps project-owned epistemic semantics canonical provisionally while testing external standards at explicit capability boundaries. It requires prior-art checking proportional to mechanism size and rejects using provenance/integrity/standard conformance as a proxy for semantic truth.

## Why DEC-0007 exists

DEC-0007 predates the 47-source DR-0002 ingestion. It was originally proposed after a cold review noticed that `canonical` could be overread. DR-0002 then created concrete examples where exact source identity, reviewed version, artifact availability, review completion, publication/maturity, historical correspondence, and redistribution permission diverged.

REV-0011 concluded that DEC-0007 had material new pressure and specifically recommended adding rights/redistribution state while keeping historical DR correspondence as provenance rather than another global status.

The first DEC-0007 V2 implementation hypothesis used five flat source-level enums. The local read-only dry run then falsified that as a safe universal migration target: only 28/77 current records were fully mapped under conservative deterministic rules, and the important failures involved scope/target mismatch rather than just missing values.

## Relationship to later integrity work

Issue #14 / Research Integrity V1.2 is open. It asks, among other things, how a supported claim should gate supporting EVD states, how accepted decisions should treat claim/source dependencies, and which fingerprints can be deterministically verified.

DEC-0007 should define source-state semantics cleanly enough that the integrity engine can consume them later. It should **not** smuggle those later gate policies into this architecture decision.

## Status of the candidate decision

The revised DEC-0007 remains `proposed`. No source records, templates, or existing integrity rules have been migrated to the scoped model. The branch contains only the proposed decision plus the read-only audit/tooling and this review setup.

## Challenge against status-quo bias

The current Markdown/YAML representation is not privileged merely because it exists. If the scoped model is needlessly elaborate, poorly bounded, or merely records facts already represented adequately elsewhere, say so. If a smaller policy change would solve the observed failure without schema expansion, identify it.

Conversely, do not require every legacy source to have every new fact populated. `unknown`, `unassessed`, absent optional scoped assertions, and unresolved correspondence may be legitimate information states if they prevent fabricated certainty.

## Required interpretation

Compare your objections with the blind condition conceptually, but do not treat agreement as independent evidence. Both conditions use the same reviewer model/configuration and differ only in supplied context.