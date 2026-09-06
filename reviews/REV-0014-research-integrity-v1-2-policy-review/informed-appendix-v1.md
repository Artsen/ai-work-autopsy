# Repository-specific appendix

This appendix is supplied only to the informed condition. The blind condition receives none of it.

## Current architecture

The repository is a human-readable Markdown/YAML research ledger with Source -> EVD -> CLM plus DEC/REV/EXP records and a deterministic Python integrity checker in CI.

Relevant accepted decisions include:

- **DEC-0005**: keep Markdown/YAML canonical and enforce only high-confidence deterministic integrity invariants. Semantic fairness, whether a claim overgeneralizes, and similar judgments stay outside the validator.
- **DEC-0006**: review provenance is data; multiple model calls are not automatically independent evidence.
- **DEC-0007**: the source-level `status` scalar (`candidate`, `reviewed`, `canonical`, `rejected`) is overloaded and no longer has authority as a general trust/version/rights lifecycle. Source/object identity, review events, custody observations, publication/maturity, rights assessments, disposition, and derived views are distinct scoped concerns. No blanket 77-source migration was authorized.
- **DEC-0011**: provenance, integrity, evidence semantics, evaluation, and execution tracing are different capabilities; structural conformance must not imply semantic support or truth.

## Current validator behavior relevant to Issue #14

The current checker:

1. validates Source/EVD/CLM/DEC reference existence and type;
2. warns when an EVD references a source whose legacy source `status` is `rejected` (unless the EVD is superseded);
3. reports informational missing-fingerprint findings for reviewed EVDs with no recorded fingerprint;
4. validates all claim references in `supporting_evidence`, `counterevidence`, and `field_evidence` for existence/type;
5. errors when a `supported` claim has no `supporting_evidence` at all;
6. **does not inspect EVD state when deciding whether a supported claim has qualifying support**;
7. for accepted decisions, errors when `related_sources` points to a source in legacy state `candidate` or `rejected`;
8. for accepted decisions, errors when `related_evidence` points to `extracted` or `superseded` EVDs and warns for `disputed` EVDs;
9. structurally validates `related_claims` but does not gate claim state.

The current decision template calls these generic relations `related_*`; DEC-0005 describes accepted-decision evidence/source relations as declared dependencies, but the schema does not currently provide an explicit dependency-vs-context distinction for claims.

## Why the source-status rule is under pressure

DEC-0007 was accepted after two read-only corpus dry runs and adversarial review. It explicitly says legacy source `status` must not satisfy new review/trust/version/rights/availability predicates. It also preserves the narrower historical `rejected`-source consumer as a compatibility concern to be replaced only when a declared-use source disposition mechanism exists.

Therefore the candidate V1.2 policy proposes not treating legacy `candidate` as an authority-bearing source weakness. It does **not** yet perform a source migration or invent new disposition assertions.

## Fingerprint shapes in the live corpus

There are legacy EVDs with no fingerprint fields at all and newer EVDs with explicit fingerprints.

For newer DR-0002 evidence, an EVD can contain the same exact SHA-256 in:

- `locator.artifact_sha256`;
- top-level `source_fingerprint`;
- `extraction.source_fingerprint`;
- a review receipt's `source_fingerprint`.

The linked Source can separately list exact hashes in fields such as:

- `reviewed_object.reviewed_representation_sha256`;
- `reviewed_object.repository_file_fingerprints[].sha256`;
- `artifact_manifest[].sha256`;
- `provenance.sha256`;
- `review_provenance.checked_against_fingerprint`.

One concrete source has a primary repository archive hash plus several exact selected repository-file hashes. Its EVDs bind to selected file hashes rather than the archive hash. This is why V1.2 proposes set membership against explicit exact fingerprint receipts rather than demanding equality with one source-global SHA.

The candidate rule still does not establish that every hash-bearing source field has identical semantic scope. The reviewer should challenge whether the proposed comparable-set definition is conservative enough.

## Current issue boundary

Issue #14 was opened because a supported claim could structurally rely on extracted/disputed/superseded support, accepted decisions do not gate claim-state relations, and recorded fingerprints are not generally verified.

The implementation note on the issue now says:

- keep semantic judgment out of the validator;
- do not trigger blanket source migration;
- distinguish positive support from counterevidence/field evidence;
- do not gate generic `related_claims` until dependency semantics exist;
- verify fingerprints only where an exact deterministic comparison is warranted;
- preserve the narrow rejected-source compatibility behavior without rebuilding source-status trust semantics.

## Planned process if policy survives

The policy is still proposed. No V1.2 code has been changed on this branch yet.

After this review, the orchestrator intends to:

1. adjudicate the objections;
2. revise or reject DEC-0012 if needed;
3. inspect current-corpus impact deterministically;
4. add tests for each accepted rule;
5. then modify `tools/research_integrity.py` only as much as those tests require.

The blind and informed calls are the same model/configuration family. They are provenance-distinct observations, not independent corroboration.
