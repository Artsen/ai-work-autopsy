# DEC-0007 — Separate source state dimensions instead of overloading one status

```yaml
id: DEC-0007
date: 2026-09-05
status: proposed
title: "Separate review, version, artifact, publication, and rights state for sources"

context: >
  The current source schema uses one overloaded status field (`candidate`, `reviewed`, `canonical`, `rejected`). That field
  cannot safely communicate several different facts that diverge in real research use: whether a source has been reviewed,
  whether the exact reviewed version is pinned, whether the reviewed artifact is locally retained or only externally
  available, what publication/maturity state the work has, and what redistribution/use rights have actually been established.
  DR-0002 made the problem concrete across 47 source records: exact work identity, reviewed-version identity, artifact
  availability, review completion, publication/maturity, historical citation correspondence, and redistribution permission
  repeatedly differed. A single scalar invites downstream systems and readers to infer properties that were never checked.

options_considered:
  - option: "Keep one source status field and explain caveats in prose"
    advantages:
      - no migration
      - compact records
    problems:
      - makes machine validation and filtering ambiguous
      - encourages `canonical` or `reviewed` to be overread as exact-version, rights, maturity, or artifact guarantees
      - DR-0002 already required supplemental fields to avoid exactly this ambiguity

  - option: "Replace the scalar with one large lifecycle state machine"
    advantages:
      - one machine-readable field
      - explicit transitions
    problems:
      - creates a combinatorial pseudo-order among properties that are not one lifecycle
      - implies, for example, that publication maturity determines review completion or that rights clearance follows artifact pinning
      - makes legitimate mixed states difficult to represent

  - option: "Use orthogonal state dimensions plus explicit provenance relations"
    advantages:
      - separates independent assertions
      - permits deterministic validation without pretending one dimension entails another
      - supports exact source/EVD dependency checks
      - accommodates papers, standards, mutable documentation, repositories, and locally retained artifacts without one false hierarchy
    problems:
      - requires a corpus migration and compatibility period
      - adds fields that must have precise semantics or they become new paperwork
      - some source-specific correspondence facts belong in provenance rather than global enums

decision: >
  PROPOSED. Deprecate the single source `status` field as an authority-bearing summary and replace it with orthogonal source
  state dimensions. The minimum canonical dimensions are `review_status`, `version_status`, `artifact_status`,
  `publication_status`, and `rights_status`. Treat exact historical/discovery correspondence as provenance rather than another
  global lifecycle status. Do not use the word `canonical` as a source trust state. A downstream record may depend on an exact
  source/version/artifact assertion only under the explicit fields and identifiers actually present. Migration must be
  mechanical, inspectable, reversible during the transition, and must emit unresolved cases instead of inventing state.

why:
  - "A work identifier, reviewed version, reviewed bytes, review completion, publication maturity, and redistribution permission are different assertions."
  - "DR-0002 produced real combinations that one scalar cannot represent without loss or misleading implication."
  - "Rights/redistribution is operationally consequential and must not remain hidden in free-text license notes while other dimensions become structured."
  - "Historical Deep Research citation correspondence is provenance about the relationship between artifacts, not a universal source lifecycle stage."
  - "Orthogonal state makes later integrity policy possible without turning structural checks into semantic truth judgments."

rejected_because:
  - "Keeping the existing scalar was rejected because observed source states already violate its implied ordering."
  - "A larger single state machine was rejected because the relevant properties are independent dimensions, not one progression."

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
```

## Proposed source-state model

The enums below are candidate migration policy, not yet accepted schema. The dry-run acceptance gate may require renaming or splitting values if real records do not map cleanly.

```yaml
review_status: discovered | screened | extracted | reviewed | rejected
version_status: pinned | mutable | superseded | unknown
artifact_status: locally_retained | externally_available | unavailable | unknown
publication_status: peer_reviewed | working_paper | preprint | standard | documentation | repository | vendor | framework | other
rights_status: redistribution_confirmed | limited_excerpt_only | metadata_only | unclear
```

### `review_status`

This describes **what review work has been completed on this source record**, not whether the underlying source is true or high quality.

- `discovered` — identified but not meaningfully screened;
- `screened` — identity/relevance screened, but no evidence extraction completed;
- `extracted` — source-bounded evidence or structured notes extracted, but no source-to-EVD adjudication completed;
- `reviewed` — the source-derived evidence used by the project has undergone the project's current review/adjudication requirement;
- `rejected` — source is intentionally excluded from active evidentiary use under recorded reason.

Do not encode `independent` into the enum. Independence is review provenance and reviewer relationship, not a lifecycle state.

### `version_status`

This describes whether the **reviewed version identity** is stable enough to resolve later.

- `pinned` — exact immutable version/release/commit/document identity is recorded;
- `mutable` — the reviewed representation is fingerprinted or dated, but its public locator is mutable and no immutable upstream version was identified;
- `superseded` — the recorded reviewed version remains part of provenance but a later version is now the active project target;
- `unknown` — version identity cannot currently be resolved adequately.

`pinned` does not imply that the artifact bytes are locally retained, that the publication is peer reviewed, or that redistribution is allowed.

### `artifact_status`

This describes availability of the **exact reviewed representation or a project-verifiable copy**, not work identity.

- `locally_retained` — exact reviewed bytes/snapshot are retained in the project's controlled local/private corpus with recorded fingerprint;
- `externally_available` — exact reviewed representation can currently be resolved externally, but is not retained locally under project control;
- `unavailable` — exact reviewed representation is known but unavailable to the project;
- `unknown` — exact artifact availability is unresolved.

Whether an artifact may be committed or redistributed is `rights_status`, not `artifact_status`.

### `publication_status`

This records the source/work's **publication or maturity class** at the reviewed version. It is descriptive, not a quality ranking.

`peer_reviewed | working_paper | preprint | standard | documentation | repository | vendor | framework | other`

Where a standard/specification has its own maturity vocabulary (for example Recommendation, Member Submission, Development, retired), preserve that exact status in source-specific metadata rather than pretending this enum captures all standards maturity.

### `rights_status`

This records the project's established **redistribution/use posture for tracked research artifacts and excerpts**, not an abstract copyright conclusion.

- `redistribution_confirmed` — explicit first-party terms establish the relevant redistribution permission subject to recorded conditions;
- `limited_excerpt_only` — project policy permits only the bounded excerpts/locators currently relied upon; no general redistribution grant is asserted;
- `metadata_only` — retain bibliographic/provenance metadata but no source text as project-distributed evidence;
- `unclear` — terms/scope are unresolved; do not infer permission from public availability.

The exact license, terms URLs, conditions, and third-party scope remain structured metadata alongside this classification.

## Provenance that must not become another global status

DR-0002 exposed a separate question: **is the artifact now in hand the same artifact/version that an earlier research process actually reviewed?**

That is not a lifecycle stage. Record it as an explicit provenance/correspondence assertion when relevant, for example:

```yaml
historical_correspondence:
  target_process: DR-0002-discovery
  status: exact | version_correspondence_only | unresolved | mismatch
  basis: "..."
```

This block is optional and process-specific. `unresolved` must not block use of a newly pinned source when the project clearly states which object it actually reviewed; it only prevents a false historical-equivalence claim.

## Invariants this decision is intended to enable

If accepted and implemented, downstream code may rely on the following **non-entailment rules**:

1. `review_status: reviewed` does not imply `version_status: pinned`.
2. `version_status: pinned` does not imply `artifact_status: locally_retained`.
3. `artifact_status: locally_retained` does not imply redistribution permission.
4. `rights_status: redistribution_confirmed` does not imply source quality, truth, or review completion.
5. `publication_status: peer_reviewed` does not imply project support for any proposition.
6. a matching DOI/work identity does not imply exact historical artifact correspondence.
7. no combination of these structural states establishes that an EVD supports a CLM; support remains an epistemic judgment recorded elsewhere.

## Compatibility and migration policy

Do **not** hand-edit the corpus one record at a time.

The migration should:

1. parse every existing source record under the current schema;
2. propose the five new dimensions from explicit existing metadata only;
3. preserve the legacy `status` during a compatibility window as deprecated/non-authoritative data;
4. emit an unresolved-record report for any mapping that requires interpretation;
5. make no silent rights, version, or review promotions;
6. update templates, indexes, and deterministic validation in the same bounded migration or an explicitly sequenced follow-up;
7. preserve exact pre-migration values so rollback/diff inspection is possible;
8. separate mechanical state derivation from semantic source adjudication.

## Acceptance gate before changing 47+ records

Do not accept this decision or migrate the corpus from prose alone.

Before changing `status` semantics:

- run a **read-only local dry run** across the complete current source corpus;
- produce a per-source proposed mapping for all five dimensions, with the exact fields used as evidence;
- report every unresolved/ambiguous mapping instead of choosing a convenient value;
- quantify how many existing records need interpretation versus deterministic migration;
- verify that the DR-0002 rights classifications map without information loss;
- verify that repository, paper, standard/specification, mutable documentation, and corrected-citation cases are all representable;
- run a bounded adversarial review of this decision plus the dry-run report before changing the canonical schema;
- only then decide whether to accept, revise, or reject DEC-0007 and authorize the mechanical migration.

This gate deliberately requires local execution. The orchestrator should prepare the policy/review question; Astra/Codex should perform the read-only corpus inspection and migration planning. No source files should be mutated during the dry run.
