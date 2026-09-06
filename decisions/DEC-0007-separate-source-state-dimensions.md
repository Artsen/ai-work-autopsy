# DEC-0007 — Replace overloaded source status with scoped state and provenance

```yaml
id: DEC-0007
date: 2026-09-05
status: proposed
title: "Replace overloaded source status with scoped state and provenance"

context: >
  The current source schema uses one overloaded status field (`candidate`, `reviewed`, `canonical`, `rejected`). That field
  cannot safely communicate work identity, exact reviewed-object identity, artifact retention, review completion,
  publication/maturity, redistribution posture, or historical correspondence. DR-0002 made those distinctions concrete.
  A first read-only migration dry run across all 77 current sources then tested an attempted replacement using five flat
  source-level dimensions. Only 28/77 sources mapped completely under conservative rules; 49 had at least one unresolved
  cell. More importantly, the failures were not merely missing metadata. The dry run showed that review is target-scoped,
  version and artifact state can belong to individual reviewed representations, publication type and maturity are different
  properties, rights can vary by component/scope, and a recorded local-retention assertion is not the same thing as a fresh
  physical verification. Replacing one overloaded scalar with five new overloaded scalars would repeat the original error.

options_considered:
  - option: "Keep the legacy source status field and explain caveats in prose"
    advantages:
      - no migration
      - compact records
    problems:
      - machine validation and filtering remain ambiguous
      - "`canonical` and `reviewed` continue to invite unsupported trust/version/rights implications"
      - observed source records already require supplemental provenance to avoid those implications

  - option: "Replace status with five mandatory flat source-level enums"
    advantages:
      - simple filtering
      - superficially orthogonal review/version/artifact/publication/rights fields
    problems:
      - the 77-source dry run showed that several properties do not live at source-record scope
      - a source can contain multiple reviewed representations with different version/availability/rights facts
      - source-level `reviewed` can silently roll up EVD review, source-record review, extraction, and independent review
      - one publication scalar conflates source kind with venue/version maturity
      - one artifact scalar conflates a historical retention assertion with current physical verification

  - option: "Use scoped assertions and provenance, with derived summaries only where lossless"
    advantages:
      - matches the levels at which the repository actually records facts
      - permits deterministic integrity checks without inventing entailments
      - represents composite sources, mutable documentation, repositories, standards, papers, and corrected citations
      - allows unknown/unassessed legacy facts without fabricating state
      - preserves exact review and artifact targets instead of hiding them behind roll-ups
    problems:
      - more structured than five top-level enums
      - requires a compatibility migration and explicit target identifiers
      - some useful summary fields may need to be derived rather than hand-authored

decision: >
  PROPOSED. Deprecate the single source `status` field as an authority-bearing trust/lifecycle summary, but do not replace it
  with either one larger lifecycle state machine or five mandatory flat source-level enums. Canonical source records should
  instead preserve scoped assertions at the level where the fact is true: review events identify their exact target;
  reviewed-object records carry version/representation identity and artifact availability assertions; source kind remains
  distinct from publication/maturity metadata; rights posture is explicit and scope-bearing; and historical/discovery
  correspondence remains process-specific provenance. Derived summary fields are allowed only when their derivation and
  target set are explicit and lossless for the consumer. No source-state field may be treated as evidence that a proposition
  is true or supported. Migration must be mechanical where possible, preserve unresolved/unassessed facts rather than infer
  them, and retain legacy values during a compatibility window.

why:
  - "The dry run falsified the proposed five-flat-dimension schema as a safe automatic migration target."
  - "Review state is meaningless without saying what was reviewed: source packet, exact source representation, EVD set, claim, or decision."
  - "A fingerprinted project snapshot and an immutable upstream release are different version assertions."
  - "A recorded retention assertion and a fresh local byte/hash verification are different artifact assertions."
  - "Source kind and publication/maturity are different properties; W3C Recommendation, Development convention, retired specification, preprint, repository, and peer-reviewed article do not form one universal lifecycle."
  - "Rights classifications are only interpretable with scope, conditions, terms, and component boundaries."
  - "Historical research-artifact correspondence is provenance about two objects/processes, not a source lifecycle stage."

rejected_because:
  - "Keeping the legacy scalar is rejected because observed states already violate its implied trust ordering."
  - "The five-flat-enum replacement is rejected because the read-only dry run exposed scope collapse and 49/77 partially unresolved records."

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
```

## Proposed scoped model

This section defines the minimum semantics the next dry run must test. It is still proposed policy, not an accepted migration schema.

### 1. Legacy `status` becomes compatibility data, not authority

During migration, preserve the exact legacy value and its original record fingerprint. Do not mechanically translate `canonical` into `reviewed`, `pinned`, `peer_reviewed`, or any other trust-bearing property.

If the project later needs a simple source-selection/disposition field, define it only for that narrow purpose. It must not imply review completion, evidence support, version pinning, publication quality, rights, or artifact availability.

### 2. Review is provenance with an explicit target

`review_provenance` remains authoritative. A review receipt must identify what it actually reviewed, for example:

```yaml
review_provenance:
  reviews:
    - target:
        kind: source_record | source_representation | evidence_set | other
        ids: []
        fingerprints: []
      actor: human | model | mixed | unknown
      model: ""
      run_id: ""
      blind_to_prior_reasoning: true | false | unknown
      criteria: ""
      result: pass | revise | dispute | unknown
      reviewed_at: ""
```

Do **not** infer a source-global `reviewed` state merely because all currently known EVDs have review receipts. Adding or removing an EVD would silently change the target set. Source-to-EVD adjudication, source-record review, independent review, extraction, and claim use remain different events.

A derived review summary may exist for display/query only if it records the exact target set and derivation rule used.

### 3. Version and artifact assertions attach to reviewed objects/representations

A source can have one or more relevant reviewed objects. Preserve them separately rather than forcing a bundle-wide scalar.

At minimum, a reviewed-object assertion should be able to record:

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

The exact field names may change after review/dry-run validation. The required distinctions may not.

Important non-entailments:

- a project SHA-256 snapshot does not prove the upstream locator is immutable;
- `asserted_retained` does not mean the bytes were freshly rechecked in the current run;
- an upstream immutable version does not mean a local copy exists;
- an externally resolvable landing page does not establish exact reviewed-artifact availability.

### 4. Source kind is not publication maturity

Keep the broad source/work classification (`type`, or a future normalized `source_kind`) separate from publication/version maturity.

Do not create one universal `publication_status` enum that mixes `repository`, `framework`, `vendor`, `preprint`, `peer_reviewed`, `standard`, `Development`, and `retired` as though they were mutually exclusive states on one axis.

Where maturity matters, preserve the source-native assertion with enough structure to query it, for example:

```yaml
publication:
  venue_or_body: ""
  form: paper | standard | documentation | repository | report | framework | other | unknown
  maturity_label: ""   # e.g. peer reviewed, preprint, W3C Recommendation, Member Submission, Development, retired
  maturity_basis: ""
```

A later controlled vocabulary can be added only if real consumers require one and mappings are tested against the corpus.

### 5. Rights posture must distinguish unassessed from assessed-but-unclear

The project-level distribution posture is:

```yaml
rights:
  project_posture: unassessed | redistribution_confirmed | limited_excerpt_only | metadata_only | unclear
  scope: ""
  license: ""
  conditions: ""
  terms_urls: []
  scoped_components: []
```

`unassessed` means the project has not completed the relevant rights classification. `unclear` means the project assessed the available terms/scope and retained unresolved uncertainty. Those are not interchangeable.

When code, documentation, paper, dataset, or bundled third-party material have different terms, retain scoped component assertions rather than flattening them into a falsely precise whole-source license. A conservative aggregate posture may be derived for publishing decisions, but the scoped receipts remain canonical.

### 6. Historical/discovery correspondence remains process-specific provenance

For relationships such as the DR-0002 discovery citation versus the exact object later acquired/reviewed, use an explicit relation such as:

```yaml
historical_correspondence:
  - target_process: DR-0002-discovery
    status: exact | version_correspondence_only | unresolved | mismatch
    basis: ""
    source_object_fingerprints: []
    target_object_fingerprints: []
```

A wrong-work discovery artifact can therefore remain preserved as mismatch evidence without making the corrected current source `rejected` or `superseded`.

## Integrity policy this decision may enable

If accepted, deterministic code may check that required assertions exist and that identifiers/fingerprints/enum values are internally consistent. It must continue to avoid semantic truth judgments.

In particular:

1. evidence review gates should inspect EVD state and its exact source-object/fingerprint dependency, not a source-global `reviewed` shortcut;
2. accepted decisions may require stronger source/evidence provenance, but the exact policy belongs in Research Integrity V1.2 rather than being guessed from this decision;
3. a fingerprint check can establish object agreement, not source truth or evidence support;
4. rights posture controls redistribution behavior, not epistemic weight;
5. publication/maturity metadata must not become a surrogate evidence-quality score;
6. no derived source summary may silently become canonical truth when the underlying scoped assertions disagree.

## What the first dry run established

The read-only V2 audit is preserved at:

- `research/audits/DEC-0007-source-state-dry-run.md`
- `research/audits/DEC-0007-source-state-dry-run.json`
- commit `4226d5bc3fc5fd2b86492b866cd4c53c8f5f8506`

It parsed all 77 sources without mutating them. Under the superseded five-flat-dimension proposal:

- 28/77 sources mapped completely;
- 49/77 had at least one unresolved cell;
- unresolved cells: review 29, version 25, artifact 30, publication 30, rights 30;
- 47 DR-0002 records had tracked local-retention assertions, but those assertions were not fresh physical existence/hash checks;
- all 47 DR-0002 rights classifications mapped, but only while license/scope/conditions remained attached;
- the other 30 legacy sources did not contain enough explicit metadata for lossless automatic rights/review/artifact migration;
- composite version targets and publication type/maturity conflicts were observed directly.

The correct conclusion is not `fill in 49 records by hand`. It is that the proposed schema must represent missing, unassessed, scoped, and composite facts without pretending they were known.

## Compatibility and migration policy

Do **not** hand-edit all source records or authorize a migrator yet.

A later migration must:

1. preserve legacy `status` and all pre-migration source fingerprints during a compatibility window;
2. add only assertions supported by explicit existing metadata or an explicit new adjudication receipt;
3. preserve `unassessed`, `unknown`, and unresolved correspondence as legitimate information states rather than migration failures;
4. never roll EVD review up into source review without an explicit target-set rule and receipt;
5. preserve multiple reviewed objects when one source packet contains multiple relevant representations/components;
6. retain rights scope/conditions and component differences;
7. generate a proposed patch and migration receipt before changing canonical files;
8. update templates/validator/tests only after the policy is accepted;
9. make no claim-support, EVD-state, or decision-state changes as a side effect;
10. keep the migration deterministic and reversible until the compatibility window closes.

## Revised acceptance gate

The first dry run rejected the five-flat-enum implementation hypothesis but strengthened the underlying principle that one overloaded source status must go.

Before accepting this revised decision or changing canonical source records:

1. subject this revised scoped model **and the first dry-run report** to a bounded adversarial review using the controlled API reviewer harness;
2. adjudicate every material objection without treating same-model calls as independent evidence;
3. if the reviewed policy survives, update the read-only dry-run tool to test the revised scoped model across all 77 sources;
4. acceptance does **not** require every legacy fact to become known; it requires every legacy record to be representable without fabricated state, silent scope collapse, or loss of material provenance;
5. only after that second read-only dry run should DEC-0007 be accepted/rejected and a separate mechanical migration be authorized.

The orchestrator owns policy, review design, and adjudication. Astra/Codex performs local corpus simulation and later mechanical migration only when explicitly authorized.