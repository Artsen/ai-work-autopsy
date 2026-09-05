# DEC-0007 — Stop making one source status field carry four different meanings

```yaml
id: DEC-0007
date: 2026-09-05
status: proposed
title: "Separate review, version, artifact, and publication state for sources"

context: >
  The current source schema uses one status field: candidate, reviewed, canonical, rejected. A cold adversarial review
  correctly noted that 'canonical' is overloaded. A source can be canonically identified by DOI while the exact PDF bytes
  are unpinned, the extraction is incomplete, the paper is a mutable preprint, or independent review has not occurred.
  Those are different facts and downstream systems should not infer one from another.

options_considered:
  - option: "Keep the current single status field"
    advantages:
      - simple
      - no migration
    problems:
      - ambiguous trust semantics
      - encourages downstream systems to overread 'canonical'
      - cannot represent mutable preprints, unavailable artifacts, and review completion independently
  - option: "Replace it with orthogonal state dimensions"
    advantages:
      - explicit trust/version semantics
      - easier integrity checks
      - supports immutable source-version references from EVD records
    problems:
      - requires migration of existing source records
      - more fields can become paperwork if we model distinctions that never affect decisions

decision: >
  PROPOSED. Replace or deprecate the single source status field after the integrity engine can migrate and validate the
  corpus. Candidate dimensions are review_status, version_status, artifact_status, and publication_status. Reserve the
  word canonical, if retained at all, for a specific pinned source/version that downstream records are allowed to depend on
  under declared constraints.

why:
  - "A DOI identifies a work; it does not necessarily identify the exact bytes we reviewed."
  - "Review completion, publication type, artifact availability, and version mutability are independent properties."
  - "Migration should be mechanical rather than another hand-edited synchronization exercise."

rejected_because: []
supersedes: []
superseded_by: []
related_claims: []
related_sources: []
related_evidence: []
related_commits: []
```

## Candidate state model

```yaml
review_status: discovered | screened | extracted | independently-checked | rejected
version_status: pinned | mutable | superseded | unknown
artifact_status: archived | externally-available | unavailable | unknown
publication_status: peer-reviewed | working-paper | preprint | vendor | framework | other
```

Do not migrate manually yet. Let `DEC-0005` produce a parser/validator first, then perform the change as one inspectable migration with a report of unresolved records.
