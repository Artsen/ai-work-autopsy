# REV-0013 / Blind stimulus — DEC-0007 scoped source-state policy

## Review question

Does the supplied evidence warrant replacing the legacy overloaded source `status` with the proposed scoped source-state/provenance policy at its current wording and level of specificity?

Do not review whether every eventual migration detail is solved. Review whether the architecture policy is justified and whether it avoids merely replacing one overloaded scalar with a more elaborate but still misleading model.

## Current problem

The current source schema uses one source-level field:

`status: candidate | reviewed | canonical | rejected`

The project found that this field is being asked to carry multiple distinct meanings, including source review, exact version identity, artifact retention/availability, publication/maturity, rights posture, and general authority/curation.

A first proposed redesign attempted five flat mandatory source-level dimensions:

```yaml
review_status: discovered | screened | extracted | reviewed | rejected
version_status: pinned | mutable | superseded | unknown
artifact_status: locally_retained | externally_available | unavailable | unknown
publication_status: peer_reviewed | working_paper | preprint | standard | documentation | repository | vendor | framework | other
rights_status: redistribution_confirmed | limited_excerpt_only | metadata_only | unclear
```

## Read-only dry-run result

A deterministic read-only tool parsed all 77 current source records using only existing tracked repository metadata. It made no source mutations and no outside lookups.

Results under the five-flat-dimension proposal:

- 77 sources total
- 28 fully mapped
- 49 with at least one unresolved field
- 144 unresolved cells of 385
- review: 46 proposed `reviewed`, 2 `extracted`, 29 unresolved
- version: 47 `pinned`, 5 `mutable`, 25 unresolved
- artifact: 47 `locally_retained`, 30 unresolved
- publication: 47 classified across proposed values, 30 unresolved
- rights: 23 `redistribution_confirmed`, 6 `limited_excerpt_only`, 1 `metadata_only`, 17 `unclear`, 30 unresolved

The dry run reported the following material schema pressures:

1. **Review scope.** Forty-six DR-0002 sources have current EVDs whose adjudication receipts match reviewed fingerprints, but that only establishes review of an exact EVD set. It does not establish full-source verification, independent review, source-record review, or claim use. A zero-EVD companion source cannot be called reviewed by vacuous roll-up. Adding/removing an EVD would silently alter a source-global roll-up.

2. **Publication type versus maturity.** Source kind and maturity can coexist rather than forming one axis. A repository can contain Development-status conventions; a framework can also have a journal/proceedings version; W3C Recommendation, Member Submission, Development, retired, preprint, working paper, vendor report, and repository are not mutually exclusive stages.

3. **Version target and bundles.** Some source records contain multiple relevant objects: an ontology version plus mutable landing page, a specification plus an unversioned overview, or a repository commit plus other documentation. A single source-level `version_status` cannot always choose a correct bundle-wide target.

4. **Artifact retention.** Forty-seven DR-0002 source records explicitly assert a locally retained acquired corpus with fingerprints. That is a tracked retention assertion, not a fresh physical existence/hash verification in the current run. The other 30 records do not establish fingerprinted controlled retention.

5. **Exact external availability.** Existing tracked metadata did not provide clean positive fixtures for exact-external-only or exact-unavailable states. A URL alone was not treated as a current exact-artifact availability check.

6. **Rights.** The 47 DR-0002 rights classifications map only while preserving license, scope, conditions, terms URLs, third-party exclusions, and sometimes component-specific terms. The other 30 legacy records often contain license prose but no explicit project rights posture. `unclear` after assessment and `unassessed` are different states.

7. **Correspondence/corrections.** Some records preserve wrong-work discovery artifacts plus corrected canonical sources. Historical discovery-artifact correspondence is a relation between processes/objects, not a current source lifecycle stage.

8. **Legacy status compatibility.** `canonical`, `reviewed`, and `candidate` contain mixed historical meanings that cannot be reconstructed losslessly into the five new flat fields from existing metadata alone.

The dry run therefore concluded that a lossless fully automatic five-flat-field migration is not justified.

## Candidate revised policy

The candidate decision keeps the core principle that the legacy `status` should lose authority, but rejects the five-flat-field implementation hypothesis.

### Decision statement

> Deprecate the single source `status` field as an authority-bearing trust/lifecycle summary, but do not replace it with either one larger lifecycle state machine or five mandatory flat source-level enums. Canonical source records should instead preserve scoped assertions at the level where the fact is true: review events identify their exact target; reviewed-object records carry version/representation identity and artifact availability assertions; source kind remains distinct from publication/maturity metadata; rights posture is explicit and scope-bearing; and historical/discovery correspondence remains process-specific provenance. Derived summary fields are allowed only when their derivation and target set are explicit and lossless for the consumer. No source-state field may be treated as evidence that a proposition is true or supported. Migration must be mechanical where possible, preserve unresolved/unassessed facts rather than infer them, and retain legacy values during a compatibility window.

### Proposed minimum semantics

**Legacy status**

- Preserve it during compatibility.
- Treat it as historical/non-authoritative data.
- Do not map `canonical` mechanically to reviewed/pinned/peer-reviewed/etc.

**Review provenance**

A review receipt identifies an explicit target, e.g. source record, exact source representation, evidence set, or another scoped object. It records actor/model/run, criteria, result, date, and target identifiers/fingerprints.

A source-global `reviewed` summary is not canonical merely because all currently known EVDs passed review. Any derived summary must state its exact target set and derivation rule.

**Reviewed objects / representation state**

A source may have multiple relevant reviewed objects. Candidate structure:

```yaml
reviewed_objects:
  - role: primary | metadata | repository | specification | other
    version:
      identifier: ""
      upstream_status: immutable | mutable | superseded | unknown
    representation:
      sha256: []
      immutable_commit: ""
      external_locator: ""
    retention:
      status: asserted_retained | not_retained | unknown
      asserted_at: ""
      last_physically_verified_at: ""
    external_availability:
      status: available | unavailable | unknown
      checked_at: ""
```

The policy explicitly states that exact field names may change after review/dry-run validation; the distinctions are what the decision proposes to preserve.

**Publication / maturity**

Keep source/work kind separate from publication/version maturity. Candidate representation:

```yaml
publication:
  venue_or_body: ""
  form: paper | standard | documentation | repository | report | framework | other | unknown
  maturity_label: ""
  maturity_basis: ""
```

The policy does not yet impose one cross-domain maturity vocabulary.

**Rights**

Candidate project posture:

```yaml
rights:
  project_posture: unassessed | redistribution_confirmed | limited_excerpt_only | metadata_only | unclear
  scope: ""
  license: ""
  conditions: ""
  terms_urls: []
  scoped_components: []
```

`unassessed` means the project has not completed the classification; `unclear` means an assessment occurred but uncertainty remains. Component-specific rights may remain canonical when a whole-source scalar would mislead.

**Historical correspondence**

Process-specific relation, for example:

```yaml
historical_correspondence:
  - target_process: DR-0002-discovery
    status: exact | version_correspondence_only | unresolved | mismatch
    basis: ""
    source_object_fingerprints: []
    target_object_fingerprints: []
```

### Integrity boundary

The decision says deterministic validation may check presence, enum validity, identifiers, fingerprints, and internal consistency. It may not infer truth or evidence support.

It also says:

- EVD gates should inspect EVD state and exact source-object/fingerprint dependencies rather than a source-global `reviewed` shortcut.
- accepted-decision gating details belong in a later Research Integrity policy, not this decision.
- rights posture controls redistribution behavior, not epistemic weight.
- publication/maturity must not become a quality score.

## Proposed migration gate

The candidate decision does **not** authorize migration yet.

Before acceptance and migration:

1. run this bounded adversarial review;
2. adjudicate material objections;
3. update the read-only dry-run tool to test the revised scoped model across all 77 sources;
4. require that every legacy record be representable without fabricated state, silent scope collapse, or loss of material provenance — not that every fact becomes known;
5. only then accept/reject DEC-0007 and separately authorize a mechanical migration.

## Known limitations of the packet

- The dry run is a repository-fit test, not an empirical study of alternative provenance architectures.
- No migration-performance benchmark or interoperability test is supplied.
- No external human reviewer is part of this packet.
- The candidate scoped structures are examples/minimum semantics, not frozen final field names.
- The packet does not establish that more structure will improve research quality; it only tests whether the current and proposed representations preserve distinctions needed by this project.

## Required output

Adversarially audit the candidate decision. Do not reward it merely for being more nuanced than the failed five-flat-field proposal.

For every material objection, provide criticism, evidence basis, materiality, and smallest resolving change. End with `ACCEPT`, `REVISE`, or `REJECT`.