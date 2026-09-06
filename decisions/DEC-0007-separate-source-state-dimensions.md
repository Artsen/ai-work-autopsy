# DEC-0007 — Replace overloaded source status with scoped assertions and provenance

```yaml
id: DEC-0007
date: 2026-09-05
status: accepted
title: "Replace overloaded source status with scoped assertions and provenance"

context: >
  The current source schema uses one overloaded status field (`candidate`, `reviewed`, `canonical`, `rejected`). That field
  cannot safely communicate source selection/disposition, exact object identity, review completion, artifact custody,
  current availability, publication/maturity, redistribution posture, or historical correspondence. DR-0002 made those
  distinctions concrete. A first read-only dry run across all 77 current sources tested an attempted replacement using five
  flat source-level dimensions and showed scope collapse rather than merely missing metadata. REV-0013 then adversarially
  reviewed a scoped replacement; both valid same-model conditions returned REVISE and exposed remaining scalar collapse in
  object naming, version state, custody/availability, publication, rights, derived summaries, migration validation, and
  compatibility behavior. After those objections were adjudicated into normative invariants, a second deterministic
  read-only corpus-plus-fixture dry run tested all 77 sources and 12 adversarial fixtures. The literal candidate YAML still
  needed four serialization-only bindings, but no normative invariant was shown to require fabricated state, silent scope
  collapse, opaque catch-all storage, or material provenance loss.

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
      - "requires target identifiers, compatibility handling, consumer inventory, and bounded structural fixtures"
      - "useful summary values must be derived rather than hand-authored as authority"

decision: >
  ACCEPTED. Deprecate the single source `status` field as an authority-bearing trust/lifecycle summary. Do not replace it
  with one larger lifecycle state machine or a fixed set of mandatory source-global state enums. Canonical facts must be
  represented at the scope where they are true: source/work identity and exact source objects are separate from review
  events; mutability is separate from lifecycle relations such as supersession; custody/retention assertions are separate
  from time-indexed physical or external-availability observations; source/work kind is separate from repeatable publication
  manifestations and maturity assertions; rights are repeatable scoped project assessments; and historical/discovery
  correspondence remains process-specific provenance. Where the project needs a simple source-selection/disposition value,
  it must be a deliberately narrow assertion whose only authority is eligibility for a specified project use and exact
  target. Derived summaries are noncanonical dependency-bound views/caches. No source state, provenance receipt,
  publication label, rights assessment, or structural validation may be treated as evidence that a proposition is true or
  supported. This decision accepts the semantic invariants, not a universal public serialization and not an immediate
  migration of all source records.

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
  - "The second dry run exercised all 77 sources plus 12 adversarial fixtures and found no failure of the normative distinctions; its remaining S1-S4 gaps were serialization bindings already required by those invariants."

rejected_because:
  - "Keeping the legacy scalar is rejected because observed states already violate its implied trust ordering."
  - "The five-flat-enum replacement is rejected because the read-only dry run exposed scope collapse and 49/77 partially unresolved records."
  - "The first scoped YAML is rejected as normative schema because REV-0013 and the second dry run identified overloaded or underspecified bindings."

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
  - e75bd75bbef2f65e057415f9c13a14117274a09a
```

## Normative invariants

These invariants are the accepted policy. Concrete field names and storage layout are implementation details unless separately accepted.

### 1. Legacy `status` loses authority; narrow source disposition is separate

During migration, preserve each legacy `status` value and the pre-migration record fingerprint as compatibility/history data. Legacy `status` must not satisfy any new review, version, custody, availability, publication, maturity, rights, or evidentiary gate.

The repository currently has a narrower use for `rejected`: the integrity tooling warns when evidence uses a rejected source. That meaning must not disappear accidentally when the overloaded scalar is retired. If a replacement is needed, define a narrowly scoped source-selection/disposition assertion such as `eligible`, `excluded`, or `unassessed` **for a declared project use and exact target**, with basis/provenance. Do not mechanically map `candidate`, `reviewed`, or `canonical` into trust-bearing replacement states. A legacy `rejected` value may only become a new exclusion assertion when the existing record or an explicit adjudication receipt establishes that narrower meaning.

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
- lifecycle relations such as `superseded_by`, each with its own target, basis, and receipt/provenance when applicable.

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

- exact dependency identifiers paired with the relevant revision/fingerprint semantics;
- target-set selection semantics;
- derivation rule identifier/version;
- computation/as-of time when time-sensitive;
- the named predicate/consumer contract for which the summary is valid;
- explicit noncanonical/view authority.

A dependency change invalidates or requires recomputation of the summary. A summary valid for one target set or predicate cannot satisfy a differently scoped gate. "Lossless for the consumer" is not sufficient policy language by itself.

### 9. Structural integrity invariants are mandatory; semantic truth remains out of scope

Once the new representation is authoritative, deterministic validation must enforce the structural authority boundary at minimum:

- target identifiers used by canonical assertions are unique and resolvable;
- references identify the intended revision/representation semantics rather than ambiguous unordered hash bags;
- review/assessment/observation receipts resolve to their declared targets;
- derived views have complete dependency metadata and valid scope references;
- legacy compatibility data cannot silently satisfy new authority-bearing predicates.

The precise validator implementation, severity policy, and accepted-decision gates belong to Research Integrity V1.2. These checks establish structural agreement and provenance only; they do not infer source truth, evidence support, quality, independence, or legal correctness.

## Serialization disposition after the second dry run

DEC-0007 does **not** canonize one universal YAML schema. The second dry run demonstrated that the earlier illustrative YAML was insufficient without four bindings. Those findings are accepted as serialization constraints because they directly implement the normative invariants above rather than add new semantic policy:

1. **S1 — typed target and receipt binding.** Any implementation must provide unique typed target identities for the source record/work, source objects/representations, evidence sets, publication manifestations, process relations, and other referenced targets as needed. Revision/fingerprint identity must be bound to the intended target. Canonical receipt ownership must be explicit; projections reference the canonical receipt rather than silently duplicating authority. Source/work kind and compatibility/history data remain separate concerns.
2. **S2 — lifecycle edges carry provenance.** Supersession and similar lifecycle relations are edges with their own target, basis, and receipt/provenance. They are not bare IDs and are never folded into mutability.
3. **S3 — disposition is target-scoped.** A selection/exclusion assessment must identify the target to which the declared project use applies, in addition to use, state, basis, and receipt.
4. **S4 — derived dependencies are paired and consumer-bound.** A derived view records each dependency as a target/revision pair, plus exact target-set semantics, derivation identity/version, noncanonical authority, and the named consumer contract. Freshness is evaluated by reselecting the dependency set and comparing all relevant revisions.

The dry-run implementation under `tools/source_state_scoped_dry_run.py` is evidence that these constraints can be represented deterministically for the tested corpus/fixtures. Its internal representation is not automatically the repository's final migration schema.

## Second dry-run result and adjudication basis

The second read-only audit is preserved at:

- `research/audits/DEC-0007-scoped-state-dry-run-v2.json`
- `research/audits/DEC-0007-scoped-state-dry-run-v2.md`
- `research/audits/DEC-0007-scoped-state-dry-run-v2-validation.md`
- commit `e75bd75bbef2f65e057415f9c13a14117274a09a`

It tested all 77 current source records plus 12 bounded synthetic/adversarial fixtures.

Source-level mapping classes use the **highest required action**, so `mechanical: 0` is not evidence that nothing is mechanically representable. The same report contains 1,116 mechanical assertions, 506 unresolved/unassessed slots, and 49 adjudication-required slots. The 49 adjudication-required slots are 47 existing rights blocks whose prose scope/behavior cannot safely be assigned to exact component targets without judgment, plus two legacy final/alternative-manuscript target selections. These are legitimate migration/adjudication limits rather than failures of the accepted policy.

The dry run also:

- accounted for all 5,741 source YAML leaves exactly once across proposed structure, compatibility/history, canonical receipt references, unresolved/unassessed, and adjudication-required categories;
- passed all 12 required adversarial fixtures, including expected structural rejection cases;
- produced zero per-record structural errors under S1-S4 and globally unique target IDs;
- preserved EVD review as review of its canonical exact target rather than promoting it to source/object review;
- kept custody assertions separate from fresh observations;
- preserved component rights conflicts, multiple publication manifestations, immutable-plus-superseded objects, historical mismatch/correction, narrow exclusion, and derived-view invalidation without cross-axis promotion;
- reported the S1-S4 limitations explicitly instead of hiding them in raw text or `unknown` values.

No normative distinction was shown to be impossible or unsafe to represent. Therefore the policy passes its acceptance gate. The earlier literal candidate serialization does not.

## Compatibility and migration policy

Acceptance does **not** authorize hand-editing all source records or a blanket migration merely to make the corpus look uniform. Implementation should be driven by concrete consumers and may be incremental.

Any authorized migration must:

1. preserve every legacy `status` value and pre-migration source fingerprint as compatibility/history data;
2. treat legacy `status` as non-authoritative for every new predicate from the moment the new representation becomes authoritative;
3. add only assertions supported by explicit existing metadata or an explicit new adjudication/assessment receipt;
4. preserve missing/unassessed/unknown facts without fabricating values or timestamps;
5. preserve multiple source objects, component scopes, and historical mismatch/correction provenance;
6. never roll EVD review up into source/object review without an exact target-set rule and receipt;
7. generate a proposed patch plus per-record migration receipt before changing canonical files;
8. make no claim-support, EVD-state, or decision-state changes as a side effect;
9. remain deterministic and reversible until the compatibility exit conditions pass;
10. preserve any narrow source exclusion/selection behavior currently supplied by legacy `rejected` before retiring that legacy consumer;
11. distinguish migration mechanics from the 49 source-level judgments currently requiring new adjudication rather than forcing those judgments into a bulk transformation.

### Compatibility exit conditions

The compatibility window ends only after all of the following are true:

- authority-bearing readers/writers of source `status` have been inventoried;
- no new authority-bearing logic writes or interprets legacy `status` as review/trust/version/rights/availability state;
- all integrity gates and documented consumers that need source selection/exclusion use the accepted narrow replacement or an explicit compatibility adapter;
- conflicts between legacy and new assertions are reported rather than silently resolved from legacy status;
- tests demonstrate that removing legacy authority does not change intended new-schema predicates;
- rollback/history receipts are retained.

The compatibility field may then be archived or removed in a separate authorized change. No fixed date is required.

## Implementation boundary

The accepted decision is a semantic contract, not a mandate to build a universal provenance platform or to normalize every historical fact immediately.

The next implementation work should identify the smallest concrete consumers that need these semantics. Research Integrity V1.2 may consume the target/fingerprint/disposition/derived-dependency invariants it actually needs. Publication, custody, rights, or other structures should not be made mandatory merely because DEC-0007 can describe them; they should become authoritative when a real repository consumer requires them and the corresponding migration/adjudication cost is justified.

A canonical source migration remains a separate authorized change with its own patch/receipts/tests. DEC-0007 acceptance alone does not authorize it.
