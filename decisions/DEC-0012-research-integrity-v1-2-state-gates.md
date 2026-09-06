# DEC-0012 — Research Integrity V1.2 should enforce field-scoped state gates, not inferred trust

```yaml
id: DEC-0012
date: 2026-09-06
status: accepted
title: "Research Integrity V1.2 should enforce field-scoped state gates, not inferred trust"

context: >
  Research Integrity V1.1 validated references and several decision/evidence states, but a supported claim could satisfy
  its structural gate merely by naming one or more supporting EVDs even when none were reviewed. Issue #14 also asked
  whether recorded fingerprints could be checked deterministically and whether accepted-decision claim/source relations
  should inherit status gates. DEC-0007 now requires authority to live at the scope where an assertion is actually true,
  so V1.2 must not solve these gaps by creating another generic trust staircase.

options_considered:
  - option: "Gate every related record by one strongest status rule"
    advantages:
      - "simple implementation"
    problems:
      - "relation fields carry different predicates"
      - "generic context relations are not dependency relations"
      - "repeats the status-collapse problem rejected by DEC-0007"

  - option: "Require every EVD named on a supported claim to be reviewed"
    advantages:
      - "strict hygiene"
    problems:
      - "the current supporting_evidence field does not encode active-versus-historical membership"
      - "counterevidence and field evidence are not positive support"
      - "a superseded, disputed, or extracted item may remain visible without qualifying as current reviewed support"

  - option: "Enforce only predicates entailed by the specific field and explicit same-object identity bindings"
    advantages:
      - "deterministic and auditable"
      - "preserves historical and contested evidence without silently counting it as qualifying support"
      - "does not turn generic source/claim relations into trust dependencies"
      - "permits bounded fingerprint checks where object identity is explicit"
    problems:
      - "leaves genuinely ambiguous dependency and fingerprint scopes unenforced until the schema represents them"

decision: >
  ACCEPTED. Research Integrity V1.2 enforces positive-support state only for claims whose literal state is `supported`.
  Such a claim must name at least one resolvable EVD in `supporting_evidence` whose literal EVD state is `reviewed`.
  Other EVD states do not count toward that minimum, but their mere presence in `supporting_evidence` is a warning rather
  than an independent error because the field does not yet encode active-versus-historical membership. `counterevidence`
  and `field_evidence` remain reference-checked but do not inherit the positive-support state gate. Generic decision
  `related_claims` and `related_sources` remain structural/contextual relations and do not acquire claim-state or legacy
  source-trust gates. Fingerprint mismatch errors require an explicit same-object binding: V1.2 currently compares an EVD
  locator's `repository_file + commit + artifact_sha256` only against a linked source repository-file receipt for that same
  file and commit. Missing same-object receipts are informational. Hash agreement or review state never establishes truth,
  sufficiency, independence, quality, rights, maturity, or current availability.

why:
  - "A supported claim with zero reviewed EVDs in its positive-support field is mechanically inconsistent with the ledger's own evidence-state vocabulary."
  - "The field does not currently declare that every supporting_evidence member is active/current, so non-reviewed members cannot be made per-item errors without inventing temporal semantics."
  - "Counterevidence and field evidence express different relations and therefore must not inherit positive-support qualification rules."
  - "Generic decision relations do not distinguish context/history from dependency, so state gating them would invent authority not encoded by the schema."
  - "Legacy source status is explicitly non-authoritative under DEC-0007 and therefore cannot invalidate accepted decisions merely by appearing in related_sources."
  - "Different SHA-256 fields can identify different objects; mismatch is deterministic only when the same object and representation are explicitly bound on both sides."

rejected_because:
  - "Universal status staircases are rejected because relation semantics differ."
  - "Per-item errors for extracted/disputed/superseded support are rejected until active-versus-historical support is encoded."
  - "A source-wide bag of hashes is rejected as a fingerprint-comparability rule because it can create both false mismatches and false reassurance."
  - "Accepted-decision source-status errors are rejected for generic related_sources because legacy source status no longer carries trust authority."

supersedes: []
superseded_by: []
related_claims: []
related_sources: []
related_evidence: []
related_commits:
  - 36104b38c97ee3bb1277aea5a40629f84d444cfd
  - 17ceabe808d4c6478414f9684a323eff9f9b18b3
  - ebeabb22aa29fdf65afc7a37ee40783e160fc4a1
  - 83dc8eb4f69ec238e7ca1637914d2df8df4310bd
  - 5cea86640e44a392999400f6d0fa9b82a2faa298
```

## Accepted V1.2 matrix

| Condition | V1.2 action | What it means |
| --- | --- | --- |
| supported claim has empty `supporting_evidence` | error | no declared positive support |
| supported claim has zero resolvable reviewed EVDs in `supporting_evidence` | error | no qualifying reviewed positive support |
| supported claim contains extracted/disputed/superseded support but also at least one reviewed EVD | warning for each nonqualifying item | item remains visible but does not count toward the minimum |
| `counterevidence` or `field_evidence` points to any valid EVD state | reference/type validation only | not positive support |
| accepted DEC `related_claims` points to any valid claim state | reference/type validation only | relation is not dependency-specific |
| accepted DEC `related_sources` points to legacy `candidate` or `rejected` source | no source-trust error | legacy scalar is not authoritative |
| accepted DEC `related_evidence` points to extracted/superseded evidence | existing error retained | this pre-existing relation already acts as an evidence dependency in current policy |
| accepted DEC `related_evidence` points to disputed evidence | existing warning retained | dependency is explicitly disputed |
| EVD repository locator and source repository-file receipt name same file+commit but hashes differ | error | explicit same-object identity disagreement |
| EVD repository locator names file+commit+hash but source has no same-file/same-commit receipt | info `FINGERPRINT_LINK_UNVERIFIABLE` | comparison is unavailable, not failed |
| reviewed EVD has no exact fingerprint anywhere in its record | info `MISSING_EVIDENCE_FINGERPRINT` | no deterministic identity receipt recorded |
| evidence references legacy `rejected` source | existing compatibility warning retained | bounded legacy consumer pending a narrow DEC-0007 disposition replacement |

## REV-0014 result and adjudication

Controlled run `20260906T192631Z-41794974` executed exactly one blind and one informed stateless GPT-5.6 Sol / High trial with no retries. Both returned `REVISE`. The calls are provenance-distinct same-model observations, not independent evidence.

Accepted objections were:

- the candidate incorrectly treated `supporting_evidence` as current-only;
- EVD fingerprint roles were conflated across possibly different objects;
- the proposed source-wide comparable hash set lacked same-object scope;
- the candidate did not explicitly remove the accepted-decision error for legacy `rejected` related sources;
- `unverifiable` needed a fingerprint-link-specific label.

Detailed adjudication: `reviews/REV-0014-research-integrity-v1-2-policy-review/adjudication-v1.md`.

No follow-up model review was run because the accepted changes are direct contractions of the reviewed policy rather than new stronger claims.

## Corpus and implementation gate

Before acceptance, V1.2 was implemented behind deterministic tests and run over the full current ledger. The test suite reached 101 passing tests after the historical DEC-0007 audit was correctly frozen against later validator/test evolution. The first full-ledger V1.2 execution found no new claim-support, decision-source, or fingerprint mismatch errors; its only error was this decision file's pre-existing YAML backtick quoting defect, corrected by the acceptance commit.

The current corpus has five supported claims. Their existing positive-support sets already contain reviewed EVDs, so the new minimum does not force a claim rewrite merely to satisfy the validator. The validator is testing a state invariant, not re-adjudicating whether those claims are substantively warranted.

## Explicit non-goals

V1.2 does not decide:

- whether reviewed evidence is true, fair, sufficient, or independently reviewed;
- how many EVDs substantively warrant a claim;
- whether counterevidence outweighs support;
- whether disputed evidence should ultimately be accepted;
- whether a generic decision relation is a dependency when the schema does not say so;
- whether two differently scoped fingerprint fields identify the same object;
- whether a source is trustworthy because it has a hash or a historical status label;
- whether hash agreement establishes support, quality, legal clearance, or current availability.

## Reconsideration triggers

Revisit this policy when the ledger adds any of the following:

- explicit active-versus-historical support membership;
- dependency-specific decision fields;
- typed source-object IDs or representation bindings usable across EVD/source records;
- DEC-0007 narrow source-disposition assertions replacing the legacy rejected-source consumer;
- evidence that the warning/error policy creates material false positives, stale-state failures, or excessive maintenance cost.
