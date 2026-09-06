# DEC-0007 — Replace overloaded source status with scoped assertions and provenance

```yaml
id: DEC-0007
date: 2026-09-05
status: proposed
title: "Replace overloaded source status with scoped assertions and provenance"

context: >
  The current source schema uses one overloaded status field (`candidate`, `reviewed`, `canonical`, `rejected`). That field
  cannot safely communicate source selection/disposition, exact object identity, review completion, artifact custody,
  current availability, publication/maturity, redistribution posture, or historical correspondence. DR-0002 made those
  distinctions concrete. A first read-only migration dry run across all 77 current sources then tested an attempted
  replacement using five flat source-level dimensions. Only 28/77 sources mapped completely under conservative rules;
  49 had at least one unresolved cell. More importantly, the failures were scope failures, not merely missing metadata.
  REV-0013 then adversarially reviewed a scoped replacement. Both valid same-model conditions returned REVISE and exposed
  remaining scalar collapse in object naming, version state, custody/availability, publication, rights, derived summaries,
  migration validation, and compatibility behavior. The review observations are provenance-distinct but not independent.

options_considered:
  - option: "Keep the legacy source status field and explain caveats in prose"
    advantages:
      - "no migration"
      - "compact records"
    problems:
      - "machine validation and filtering remain ambiguous"
      - "`canonical` and `reviewed` invite unsupported trust/version/rights implications"
      - "`rejected` also carries a narrower source-selection meaning that should not be lost when trust semantics are removed"

  - option: "Replace status with five mandatory flat source-level enums"
    advantages:
      - "simple filtering"
      - "superficially orthogonal review/version/artifact/publication/rights fields"
    problems:
      - "the 77-source dry run showed that several properties do not live at source-record scope"
      - "review applies to exact targets or target sets rather than a source-global scalar"
      - "mutability and supersession are different axes"
      - "custody assertions and time-bounded availability observations are different record types"
      - "source/work kind, publication manifestation, and maturity can coexist rather than form one enum"
      - "rights can differ by component, representation, behavior, and assessment scope"

  - option: "Use scoped assertions/provenance with narrow disposition semantics and non-authoritative derived views"
    advantages:
      - "matches the levels at which the repository actually records facts"
      - "preserves exact targets, observations, and assessment provenance without inventing entailments"
      - "permits deterministic structural integrity checks without turning provenance into truth"
      - "allows unknown/unassessed legacy facts without fabricating state"
      - "preserves the narrower rejected/excluded source-selection concern without reintroducing a trust lifecycle"
    problems:
      - "more structure and more explicit references"
      - "requires a compatibility migration, target identifiers, consumer inventory, and bounded synthetic fixtures"
      - "useful summary values must be derived rather than hand-authored as authority"

decision: >
  PROPOSED. Deprecate the single source `status` field as an authority-bearing trust/lifecycle summary. Do not replace it
  with one larger lifecycle state machine or a fixed set of mandatory source-global state enums. Canonical facts must be
  represented at the scope where they are true: source/work identity and exact source objects are separate from review
  events; mutability is separate from lifecycle relations such as supersession; custody/retention assertions are separate
  from time-indexed physical or external-availability observations; source/work kind is separate from repeatable publication
  manifestations and maturity assertions; rights are repeatable scoped project assessments; and historical/discovery
  correspondence remains process-specific provenance. Where the project needs a simple source-selection/disposition value,
  it must be a deliberately narrow field whose only authority is whether a source is eligible for a specified project use;
  it must not imply review completion, evidentiary support, quality, version pinning, rights, or availability. Derived
  summaries are noncanonical views/caches with exact dependencies, derivation semantics, and freshness rules. No source
  state, provenance receipt, publication label, rights assessment, or structural validation may be treated as evidence that
  a proposition is true or supported.

why:
  - "The first dry run falsified the five-flat-dimension schema as a safe automatic migration target."
  - "REV-0013 showed that the first scoped serialization still encoded several non-exclusive facts as scalars."
  - "Review is a relation/event against an exact target; object identity exists independently of review."
  - "A fingerprinted project snapshot, upstream mutability, and supersession are different assertions."
  - "A custody assertion, a physical byte/hash verification, and an external availability check are different assertions with different time semantics."
  - "Source/work kind, publication manifestation, and maturity are not one cross-domain lifecycle."
  - "Rights classifications are only interpretable with target, behavior, scope, conditions, basis, and assessment provenance."
  - "Historical research-artifact correspondence is provenance about two objects/processes, not a source lifecycle stage."
  - "The current validator has a narrow rejected-source consumer, so removing legacy status requires preserving that selection/exclusion meaning separately rather than silently deleting it."

rejected_because:
  - "Keeping the legacy scalar is rejected because observed states already violate its implied trust ordering."
  - "The five-flat-enum replacement is rejected because the read-only dry run exposed scope collapse and 49/77 partially unresolved records."
  - "The first scoped serialization is rejected as normative schema because REV-0013 identified overloaded axes and ambiguous canonical ownership."

supersedes: []
superseded_by: []
related_claims: []
related_sources: []
related_evidence:
  - EVD-0063
  - EVD-0067
  - EVD-0075
  - EVD-0083
  - EVD-0085
  - EVD-0096
related_commits:
  - 104adac53892a111a1cae3919eb34f29c1231bed
  - 4226d5bc3fc5fd2b86492b866cd4c53c8f5f8506
  - 7078041922845c5a8239001018b7649f034b2518
```

## Normative invariants

These invariants are the policy under review. The example serialization later in this file is **not** normative.

### 1. Legacy `status` loses authority; narrow source disposition is separate

During migration, preserve each legacy `status` value and the pre-migration record fingerprint as compatibility/history data. Legacy `status` must not satisfy any new review, version, custody, availability, publication, maturity, rights, or evidentiary gate.

The repository currently has a narrower use for `rejected`: the integrity tooling warns when evidence uses a rejected source. That meaning must not disappear accidentally when the overloaded scalar is retired. If a replacement is needed, define a narrowly scoped source-selection/disposition assertion such as `eligible`, `excluded`, or `unassessed` **for a declared project use**, with basis/provenance. Do not mechanically map `candidate`, `reviewed`, or `canonical` into trust-bearing replacement states. A legacy `rejected` value may only become a new exclusion assertion when the existing record or an explicit adjudication receipt establishes that narrower meaning.

### 2. Object identity is neutral; review is a relation/event

A source may contain or reference one or more source objects/representations whether or not they have been reviewed. Object records therefore must use neutral identity, not a container name such as `reviewed_objects`.

Each object that participates in review, rights, custody, correspondence, or derived views needs a stable target identifier plus enough revision/representation identity to resolve the exact target. Review receipts are canonical review events and reference the relevant object identifiers, fingerprints, source records, evidence sets, or other exact targets. Presence of an object record never implies review.

Each assertion has one canonical owner. Other records may reference or project it, but a duplicated projection is non-authoritative unless the project explicitly declares a deterministic synchronization contract.

### 3. Version identity, mutability, and lifecycle relations are different axes

Do not use one enum in which `immutable`, `mutable`, and `superseded` are alternatives. An exact object can be immutable and also later be superseded.

At minimum preserve separately:

- version/revision identity and its basis;
- representation identity such as fingerprint or immutable commit where available;
- mutability/stability assertion, if known;
- lifecycle relations such as `superseded_by`, each with its own target/basis when applicable.

A project SHA-256 snapshot proves identity of the retained bytes, not upstream immutability. A mutable landing page does not erase the identity of a separately pinned commit/specification.

### 4. Custody assertions and observations are different record types

Do not make a timeless canonical `available`, `unavailable`, `retained`, or `not_retained` scalar stand in for history.

Keep separate:

- project custody/retention assertions or decisions, with target, time/basis, and provenance;
- physical verification observations, such as an exact existence/hash check, with target, method, result, and observation time;
- external availability observations, with exact target/locator, method/result, and observation time.

`not checked`, `checked but inconclusive`, `not retained by policy`, `not found during a check`, and `known unavailable at a specific observation` are not interchangeable. Any "current" custody or availability value is a derived, time-qualified view over canonical assertions/observations.

### 5. Source/work kind, publication manifestations, and maturity are separate

Keep source/work classification separate from publication manifestations. A work may have zero, one, or multiple manifestations (for example repository, proceedings paper, report, specification, or documentation), and maturity assertions attach to the relevant work/version/manifestation and issuing body.

Do not require one cross-domain maturity vocabulary. Preserve source-native labels and basis where maturity matters. `repository`, `framework`, `paper`, `Development`, `Recommendation`, `retired`, `preprint`, and `peer reviewed` must not be forced onto one mutually exclusive axis.

### 6. Rights are repeatable scoped project assessments

Canonical rights data is a collection of project assessments, not one whole-source posture scalar. Each assessment must identify, as applicable:

- the exact target/component/representation;
- the project behavior being classified (for example redistribution of full artifact, excerpt, metadata, or another declared use);
- project posture;
- license/terms references, conditions, exclusions, and scope;
- assessment basis and process/actor;
- assessment time when known.

Absence of a completed assessment is `unassessed`; `unclear` requires an assessment that considered the available basis and retained unresolved uncertainty. "Confirmed" means confirmed for the declared project assessment and scope, not legal certainty.

A whole-source posture is canonical only when its declared scope genuinely covers the whole source. Otherwise a whole-source value may exist only as an explicitly derived conservative view.

### 7. Historical/discovery correspondence remains process-specific provenance

Relationships such as a DR-0002 discovery citation versus the exact object later acquired/reviewed are explicit relations between objects/processes. A mismatch may remain preserved as historical evidence without making the corrected current source itself `rejected` or `superseded`.

### 8. Derived summaries are noncanonical dependency-bound views

A derived summary may exist only as a view/cache over canonical assertions. It must record enough information to reproduce or invalidate it:

- exact dependency identifiers and relevant revisions/fingerprints;
- target-set selection semantics;
- derivation rule identifier/version;
- computation/as-of time when time-sensitive;
- the predicate/consumer contract for which the summary is valid.

A dependency change invalidates or requires recomputation of the summary. A summary valid for one target set or predicate cannot satisfy a differently scoped gate. "Lossless for the consumer" is not sufficient policy language by itself.

### 9. Structural integrity invariants are mandatory; semantic truth remains out of scope

Once the new representation is authoritative, deterministic validation must enforce the structural authority boundary at minimum:

- target identifiers used by canonical assertions are unique and resolvable;
- references identify the intended revision/representation semantics rather than ambiguous unordered hash bags;
- review/assessment/observation receipts resolve to their declared targets;
- derived views have complete dependency metadata and valid scope references;
- legacy compatibility data cannot silently satisfy new authority-bearing predicates.

The precise validator implementation, severity policy, and accepted-decision gates belong to Research Integrity V1.2. These checks establish structural agreement and provenance only; they do not infer source truth, evidence support, quality, independence, or legal correctness.

## Non-normative candidate serialization for the second dry run

The second dry run needs a concrete representation to test. This example is a **test serialization**, not an accepted public schema. Field names may change if the dry run demonstrates a better representation while preserving the normative invariants above.

```yaml
source_disposition:
  assessments:
    - use: evidence_selection
      state: eligible | excluded | unassessed
      basis: ""
      receipt: ""

source_objects:
  - object_id: ""
    roles: []
    identity:
      version_identifier: ""
      fingerprints: []
      immutable_commit: ""
      locators: []
    mutability:
      state: immutable | mutable | unknown
      basis: ""
    lifecycle_relations:
      superseded_by: []

review_provenance:
  reviews:
    - target:
        kind: source_record | source_object | evidence_set | other
        ids: []
        fingerprints: []
      actor: human | model | mixed | unknown
      model: ""
      run_id: ""
      blind_to_prior_reasoning: true | false | unknown
      criteria: ""
      result: pass | revise | dispute | unknown
      reviewed_at: ""

custody_assertions:
  - target_id: ""
    assertion: retained | not_retained_by_policy | unknown
    basis: ""
    asserted_at: ""

observations:
  - target_id: ""
    kind: physical_verification | external_availability
    locator: ""
    method: ""
    result: present | absent | available | unavailable | inconclusive | unknown
    observed_at: ""

publication_manifestations:
  - target_id: ""
    form: ""
    venue_or_body: ""
    maturity_label: ""
    maturity_basis: ""

rights_assessments:
  - target_id: ""
    behavior: ""
    project_posture: redistribution_confirmed | limited_excerpt_only | metadata_only | unclear
    license: ""
    conditions: ""
    exclusions: ""
    terms_urls: []
    basis: ""
    assessor_or_process: ""
    assessed_at: ""

historical_correspondence:
  - target_process: ""
    status: exact | version_correspondence_only | unresolved | mismatch
    basis: ""
    source_object_ids: []
    target_object_ids: []

derived_views:
  - predicate: ""
    dependency_ids: []
    dependency_fingerprints: []
    target_set_rule: ""
    derivation_id: ""
    derivation_version: ""
    computed_at: ""
```

Notes for this test serialization:

- an absent rights assessment is `unassessed`; `unassessed` is therefore not required as a rights-assessment result row;
- empty timestamps are permitted when the tracked metadata does not establish a time; migration must not invent one;
- roles are non-exclusive;
- free text may preserve source-native labels/basis but cannot be used as an opaque dumping ground to claim structural representability;
- the second dry run may propose a smaller serialization if it demonstrates that the same normative distinctions are preserved losslessly.

## What the first dry run established

The read-only V2 audit remains frozen at:

- `research/audits/DEC-0007-source-state-dry-run.md`
- `research/audits/DEC-0007-source-state-dry-run.json`
- commit `4226d5bc3fc5fd2b86492b866cd4c53c8f5f8506`

Under the now-rejected five-flat-dimension proposal:

- 28/77 sources mapped completely;
- 49/77 had at least one unresolved cell;
- unresolved cells: review 29, version 25, artifact 30, publication 30, rights 30;
- 47 DR-0002 records had tracked local-retention assertions, but those assertions were not fresh physical existence/hash checks;
- all 47 DR-0002 rights classifications mapped only while license/scope/conditions remained attached;
- the other 30 legacy sources did not contain enough explicit metadata for lossless automatic rights/review/artifact migration;
- composite version targets and publication kind/maturity conflicts were observed directly;
- there were no clean positive current-corpus fixtures for some exact external-only/unavailable cases.

The correct conclusion is not `fill in 49 records by hand`. It is that missing, unassessed, scoped, composite, and time-bound facts must remain representable without pretending they were known.

## REV-0013 adjudication effect

REV-0013's valid replacement run (`20260906T174444Z-ffb2c225`) produced REVISE in both blind and informed conditions. The two calls used the same model/configuration family and are not independent evidence. Their objection structures strongly overlapped, but the reason to revise is the substance of the objections, not reviewer count.

The accepted material criticisms are addressed above: neutral object identity; separate mutability/supersession; separate custody assertions and observations; repeatable publication manifestations; scoped rights assessments; dependency-bound derived views; mandatory structural invariants; explicit migration fixtures/oracles; and compatibility exit rules. A separate adjudication record preserves the normalized objection-by-objection disposition.

No additional reviewer call is required merely because the policy was revised. The next falsification gate is the second read-only corpus/fixture dry run.

## Compatibility and migration policy

Do **not** hand-edit source records or authorize a canonical migrator yet.

A later migration must:

1. preserve every legacy `status` value and pre-migration source fingerprint as compatibility/history data;
2. treat legacy `status` as non-authoritative for every new predicate from the moment the new representation becomes authoritative;
3. add only assertions supported by explicit existing metadata or an explicit new adjudication/assessment receipt;
4. preserve missing/unassessed/unknown facts without fabricating values or timestamps;
5. preserve multiple source objects, component scopes, and historical mismatch/correction provenance;
6. never roll EVD review up into source/object review without an exact target-set rule and receipt;
7. generate a proposed patch plus per-record migration receipt before changing canonical files;
8. make no claim-support, EVD-state, or decision-state changes as a side effect;
9. remain deterministic and reversible until the compatibility exit conditions pass;
10. preserve any narrow source exclusion/selection behavior currently supplied by legacy `rejected` before retiring that legacy consumer.

### Compatibility exit conditions

The compatibility window ends only after all of the following are true:

- authority-bearing readers/writers of source `status` have been inventoried;
- no new authority-bearing logic writes or interprets legacy `status` as review/trust/version/rights/availability state;
- all integrity gates and documented consumers that need source selection/exclusion use the accepted narrow replacement or an explicit compatibility adapter;
- conflicts between legacy and new assertions are reported rather than silently resolved from legacy status;
- tests demonstrate that removing legacy authority does not change intended new-schema predicates;
- rollback/history receipts are retained.

The compatibility field may then be archived or removed in a separate authorized change. No fixed date is required.

## Second dry-run acceptance gate

Before accepting DEC-0007 or changing canonical source records, run a second **read-only** test against the normative invariants and candidate serialization.

The test must include both the complete 77-source corpus and bounded synthetic/adversarial fixtures for distinctions not adequately exercised by the live corpus.

Required fixture classes include at least:

1. multi-object bundle with different roles/versions;
2. zero-EVD source and a source whose EVD target set changes;
3. immutable object that is also superseded;
4. retained assertion without fresh verification;
5. external exact-artifact available, unavailable, and inconclusive observations;
6. component-specific rights with conflicting postures/conditions;
7. one work with multiple publication manifestations/maturity labels;
8. historical discovery mismatch followed by corrected current object;
9. narrow source exclusion/disposition behavior independent of review/quality;
10. derived view invalidation after a dependency revision.

The dry run must produce:

- a per-record/per-fixture mapping report with exact repository receipts;
- explicit classification of each mapping as mechanical, unresolved/unassessed, or requiring new human adjudication;
- round-trip accounting showing that material legacy metadata/provenance is preserved or deliberately referenced rather than hidden in opaque free text;
- structural checks for unique/resolvable targets, exact receipt targets, scope references, and derived-view dependencies;
- a report of which normative distinctions could not be represented without fabrication or scope collapse.

Passing does **not** require every legacy fact to become known. It does require that the model can represent each corpus case and fixture without fabricated state, silent scope collapse, opaque catch-all dumping, or loss of material provenance. Human/orchestrator adjudication remains required for semantic-loss questions a deterministic tool cannot decide.

Only after that dry run and adjudication should DEC-0007 be accepted or rejected. Migration authorization remains a separate decision.

The orchestrator owns policy, review design, and adjudication. Astra/Codex is needed only for the local/private corpus simulation and later mechanical migration if explicitly authorized.