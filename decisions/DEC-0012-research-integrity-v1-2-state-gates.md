# DEC-0012 — Research Integrity V1.2 should enforce field-scoped state gates, not inferred trust

```yaml
id: DEC-0012
date: 2026-09-06
status: proposed
title: "Research Integrity V1.2 should enforce field-scoped state gates, not inferred trust"

context: >
  The current validator catches broken references and some accepted-decision state problems, but REV-0008 and Issue #14
  identified deterministic gaps. A `supported` claim currently passes as long as `supporting_evidence` is non-empty even
  when every referenced EVD is extracted, disputed, or superseded. Recorded EVD/source fingerprints are not generally
  checked for deterministic agreement. Accepted decisions structurally validate `related_claims` but do not gate claim
  state. DEC-0007 has also now removed authority from the overloaded source `status` trust/lifecycle scalar, so V1.2 must
  not add new source-trust inference while fixing these gaps.

options_considered:
  - option: "Gate every related record by a single strongest status rule"
    advantages:
      - simple implementation
      - easy to explain as a hierarchy
    problems:
      - relation fields have different semantics
      - `related_claims`, counterevidence, and field evidence are not equivalent to supporting evidence
      - repeats the status-collapse mistake rejected by DEC-0007

  - option: "Require all evidence named anywhere on a supported claim to be reviewed"
    advantages:
      - very strict hygiene
    problems:
      - counterevidence can legitimately remain disputed or otherwise non-supporting
      - field evidence can be contextual without carrying the claim-support predicate
      - would make record placement imply more than the field actually means

  - option: "Enforce only predicates entailed by the specific field and record state"
    advantages:
      - deterministic and auditable
      - preserves counterevidence/context without silently counting it as support
      - aligns with DEC-0007's scoped-assertion principle
      - permits fingerprint consistency checks without inferring truth or source quality
    problems:
      - requires several explicit rules rather than one status ladder
      - leaves genuinely ambiguous dependency semantics unenforced until the schema distinguishes them

decision: >
  PROPOSED. Research Integrity V1.2 should enforce state only where the record field itself declares the relevant
  predicate. For a claim whose status is `supported`, `supporting_evidence` is the authoritative support field: the claim
  must have at least one existing supporting EVD in `reviewed` state. `extracted`, `disputed`, and `superseded` EVDs do not
  satisfy that support requirement. Extracted or superseded EVDs listed as current supporting evidence are errors. A
  disputed EVD may remain listed only as an explicitly visible warning when at least one reviewed supporting EVD still
  qualifies; disputed evidence alone cannot support a `supported` claim. `counterevidence` and `field_evidence` remain
  structurally validated but do not automatically enter the positive-support gate. Decision `related_claims` remains
  structural/contextual until a dependency-specific relation is defined. EVD/source fingerprint checks verify exact
  identity agreement only when comparable deterministic fingerprints are actually declared; they never infer truth,
  quality, support, legal status, or reviewer independence. Legacy source `status` must not be expanded as a trust gate;
  existing compatibility behavior should be narrowed or retired in favor of DEC-0007 semantics when a concrete consumer
  is migrated.

why:
  - "A field named supporting_evidence makes a narrower machine-checkable assertion than a generic relation to evidence."
  - "A supported claim with zero reviewed supporting EVDs is structurally inconsistent with the project's own evidence-state vocabulary."
  - "Counterevidence and field evidence can remain useful even when they do not qualify as positive support."
  - "A disputed support item is materially different from an extracted or superseded item: it can remain visible as contested support while not satisfying the support gate by itself."
  - "DEC-0007 requires authority to live at the scope where the assertion is true and prohibits legacy source status from becoming a new trust lifecycle."
  - "Fingerprint equality can establish object/representation agreement but cannot establish semantic truth or evidential support."
  - "`related_claims` does not currently distinguish context from dependency, so claim-state gating there would invent semantics not encoded by the schema."

rejected_because:
  - "A universal status staircase is rejected because record relationship fields encode different predicates."
  - "Requiring every evidence reference on a claim to be reviewed is rejected because it would erase the distinction between support, counterevidence, and field observations."
  - "Gating accepted decisions on `related_claims` is deferred because the field is not dependency-specific."

supersedes: []
superseded_by: []
related_claims: []
related_sources: []
related_evidence: []
related_commits:
  - 36104b38c97ee3bb1277aea5a40629f84d444cfd
```

## Proposed acceptance matrix

| Record / field condition | Deterministic interpretation | V1.2 action |
| --- | --- | --- |
| `CLM.status == supported` and `supporting_evidence` empty | no declared positive support | error (existing rule retained) |
| `CLM.status == supported` and zero resolvable `supporting_evidence` EVDs are `reviewed` | no current qualifying support | error |
| supported claim lists an `extracted` EVD in `supporting_evidence` | unreviewed extraction is being asserted as current support | error |
| supported claim lists a `superseded` EVD in `supporting_evidence` | stale evidence is being asserted as current support | error |
| supported claim lists a `disputed` EVD in `supporting_evidence`, with at least one reviewed support also present | contested support remains visible but is not silently counted | warning |
| supported claim lists only disputed support | no qualifying reviewed support | error; disputed-support warning may also be emitted |
| `counterevidence` points to reviewed/disputed/extracted/superseded EVD | field records counter-pressure, not positive support | existence/type validation only in V1.2 |
| `field_evidence` points to reviewed/disputed/extracted/superseded EVD | field records observation/context, not positive support | existence/type validation only in V1.2 |
| accepted DEC `related_claims` points to proposed/contested/rejected/superseded claim | relation is not explicitly dependency-bearing | structural existence/type only; no state gate |
| EVD declares multiple fingerprint fields that disagree with each other | provenance identity is internally inconsistent | error |
| EVD declares a fingerprint and linked source declares a comparable exact fingerprint set, but no exact match exists | EVD is bound to an object not represented by the linked source's comparable fingerprint receipts | error |
| EVD declares a fingerprint but linked source has no comparable exact fingerprint receipt | identity cannot be deterministically checked | informational finding, not error |
| reviewed EVD declares no fingerprint | review provenance lacks deterministic object binding | informational finding (existing behavior retained) |
| accepted DEC references a source whose legacy `status` is merely `candidate` | legacy source status no longer establishes source weakness/trust | do not create or preserve an authority-bearing error solely from `candidate` |
| evidence references a source whose legacy `status` is `rejected` | legacy narrow exclusion behavior exists but is not a new trust ontology | retain only as explicit compatibility warning until a DEC-0007 disposition consumer replaces it |

## Comparable fingerprint contract for V1.2

V1.2 should compare hashes only when their record semantics are explicit enough for deterministic identity checking.

An EVD-side declared fingerprint may come from:

- top-level `source_fingerprint`;
- `extraction.source_fingerprint`;
- review receipts' `source_fingerprint` where present;
- locator `artifact_sha256` when the locator explicitly names the extracted artifact.

If more than one of these is present on the same EVD, V1.2 should require agreement unless the schema later adds explicit multi-object extraction semantics.

A linked source's comparable exact fingerprint set may be assembled from existing explicit receipts such as:

- `reviewed_object.reviewed_representation_sha256`;
- `reviewed_object.repository_file_fingerprints[].sha256`;
- `artifact_manifest[].sha256`;
- legacy `provenance.sha256` only as an exact recorded object fingerprint, not as trust/quality state;
- `review_provenance.checked_against_fingerprint` as a recorded exact-check target.

Membership in this set means only that the source record declares that exact fingerprint somewhere with object/provenance meaning. It does not mean every member was reviewed, authoritative for every EVD, legally redistributable, current upstream, or evidentially sufficient.

## Explicit non-goals

V1.2 must not deterministically decide:

- whether a reviewed EVD is intellectually correct;
- whether enough reviewed EVDs exist for a claim in a substantive sense;
- whether counterevidence outweighs support;
- whether a disputed EVD should ultimately be accepted or rejected;
- whether a reviewer is independent;
- whether fingerprint agreement proves truth;
- whether a source is high quality because it has a hash;
- whether an accepted decision's generic `related_claims` are dependencies.

## Acceptance gate

Before this decision is accepted and the validator is changed:

1. run a bounded adversarial blind/informed review of this policy and matrix;
2. adjudicate criticisms by underlying issue rather than reviewer vote;
3. inspect current corpus impact so V1.2 does not silently make existing accepted records impossible for accidental reasons;
4. add deterministic tests for every accepted invariant before changing the validator;
5. preserve semantic interpretation outside the integrity engine.
