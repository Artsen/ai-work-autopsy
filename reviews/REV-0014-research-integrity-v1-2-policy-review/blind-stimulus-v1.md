# Candidate policy under review

A research ledger contains four record classes:

- **Source** records identify research sources and provenance.
- **Evidence (EVD)** records extract bounded propositions from one source. EVD state is one of `extracted`, `reviewed`, `disputed`, or `superseded`.
- **Claim (CLM)** records have state `proposed`, `supported`, `contested`, `rejected`, or `superseded`, and may reference EVDs through distinct fields: `supporting_evidence`, `counterevidence`, and `field_evidence`.
- **Decision (DEC)** records may reference sources, evidence, and claims using generic `related_*` fields.

The validator already checks reference existence/type. A `supported` claim currently needs a non-empty `supporting_evidence` list, but the states of those EVDs are not gated.

The candidate policy is:

## 1. Positive claim support is field-scoped

For `CLM.status == supported`, `supporting_evidence` is the positive-support field.

- At least one resolvable supporting EVD must have state `reviewed`.
- `extracted`, `disputed`, and `superseded` EVDs do not count toward that minimum.
- An `extracted` EVD listed as current support is an error.
- A `superseded` EVD listed as current support is an error.
- A `disputed` EVD may remain in `supporting_evidence` as visible contested support if at least one `reviewed` EVD also qualifies; it produces a warning and does not count toward the minimum.
- If disputed EVDs are the only support, the claim fails because it has zero qualifying reviewed support.

`counterevidence` and `field_evidence` continue to receive existence/type validation but do not automatically enter the positive-support state gate.

The policy does **not** claim that one reviewed EVD is substantively sufficient to justify a claim. It only says a `supported` record cannot structurally rely on zero reviewed positive-support EVDs.

## 2. Generic decision-to-claim relations are not dependency gates

An accepted decision's generic `related_claims` field remains structural-only. A proposed, contested, rejected, or superseded related claim does not automatically invalidate the decision because the relation does not distinguish dependency from context/history.

A future dependency-specific field could have a state gate, but this policy does not invent one.

## 3. Fingerprint checks establish identity agreement only

EVDs can contain exact SHA-256 fingerprints in several provenance locations, such as a top-level source fingerprint, extraction fingerprint, review fingerprint, or locator artifact hash.

Sources can contain exact SHA-256 fingerprints in provenance/object/artifact records.

Candidate fingerprint rules:

- If multiple fingerprint fields on one EVD disagree, report an error unless future schema explicitly declares a multi-object extraction.
- If an EVD declares a fingerprint and the linked source declares a comparable exact fingerprint set, at least one exact match must exist; otherwise report an error.
- If the EVD has a fingerprint but the source has no comparable exact fingerprint receipt, report informational `unverifiable`, not failure.
- If a reviewed EVD has no fingerprint, retain an informational missing-fingerprint finding.

Comparable source fingerprints may be collected from explicit exact-hash receipts such as reviewed representations, repository-file fingerprints, artifact manifests, a legacy provenance SHA when used only as object identity, or a recorded checked-against fingerprint.

Membership in the comparable set means only "this exact fingerprint is declared by the linked source." It does not imply review, truth, quality, legal clearance, current upstream availability, or sufficient support.

## 4. Legacy source status is not a new trust gate

The source layer historically used an overloaded state such as `candidate`, `reviewed`, `canonical`, or `rejected`. The project has separately decided that this source scalar must no longer be treated as a general trust/version/rights lifecycle.

Therefore the new validator policy must not create an error merely because an accepted decision references a source whose legacy state is `candidate`.

A pre-existing warning when evidence references a legacy `rejected` source may remain temporarily as a compatibility signal until a narrower source-selection/disposition mechanism replaces that consumer. It must not be generalized into a trust hierarchy.

# Proposed acceptance matrix

| Condition | Action |
| --- | --- |
| supported claim has empty `supporting_evidence` | error |
| supported claim has no reviewed supporting EVD | error |
| extracted EVD in supported claim's `supporting_evidence` | error |
| superseded EVD in supported claim's `supporting_evidence` | error |
| disputed EVD in support plus >=1 reviewed support | warning; disputed item does not count |
| only disputed support | error for zero qualifying reviewed support; warning may also appear |
| non-reviewed EVD in `counterevidence` or `field_evidence` | no state error solely from that field |
| accepted DEC has non-supported `related_claims` | no claim-state gate |
| EVD fingerprint fields disagree internally | error |
| EVD fingerprint has comparable source hashes but none match | error |
| EVD fingerprint has no comparable source hash | informational |
| reviewed EVD has no fingerprint | informational |
| accepted DEC references legacy `candidate` source | no source-trust error solely from legacy state |

# Explicit non-goals

The validator must not decide whether:

- reviewed evidence is correct;
- the quantity/quality of reviewed evidence substantively warrants a claim;
- counterevidence outweighs support;
- disputed evidence should ultimately be accepted;
- reviewers are independent;
- fingerprint equality proves truth;
- source hashes prove quality;
- a generic `related_claims` reference is a dependency.

Adversarially audit this policy. Do not treat stricter validation as automatically better.
