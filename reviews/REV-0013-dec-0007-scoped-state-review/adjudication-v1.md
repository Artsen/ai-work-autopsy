# REV-0013 adjudication — DEC-0007 scoped source-state policy

Date: 2026-09-06  
Decision under review: `DEC-0007`  
Valid run: `20260906T174444Z-ffb2c225`  
Review result commit: `7078041922845c5a8239001018b7649f034b2518`

## Execution status

The authorized replacement run completed exactly two valid calls: one informed and one blind. Both used `gpt-5.6-sol`, reasoning effort `high`, stateless application execution, `store: false`, no tools, one fresh client per request, and zero retries. Both returned `REVISE`.

The earlier run `20260906T172604Z-5bffa075` exhausted its output budget during the informed condition and produced zero valid trials. It remains preserved as failed execution provenance and contributes no verdict, objection count, convergence result, or reviewer vote here.

The valid blind and informed calls are provenance-distinct observations from the same model/configuration family. Their overlap is not independent corroboration. The unit of adjudication below is the underlying criticism.

## Adjudication standard

An objection is accepted when the packet or repository architecture establishes a real ambiguity, scope collapse, or missing authority rule that should change DEC-0007 before acceptance. Reviewer labels and counts are secondary. The smallest change that resolves the underlying problem is preferred over adding machinery for its own sake.

## Normalized objections

### A. Review is entangled with object identity

**Reviewer basis:** blind and informed; direct; material.  
**Adjudication:** ACCEPT.

`reviewed_objects` implies review as an intrinsic object property even though review is an event against an exact target. Known, retained, or identified objects also need representation before they are reviewed.

**Change:** DEC-0007 now uses neutral `source_objects`/representation identity. Review receipts reference exact target identifiers/fingerprints or target sets. Object presence never implies review. The policy also states that each assertion has one canonical owner; projections elsewhere are non-authoritative unless governed by a deterministic synchronization contract.

### B. Mutability and supersession are not one version enum

**Reviewer basis:** blind and informed; direct; material.  
**Adjudication:** ACCEPT.

An immutable revision can later be superseded. `immutable | mutable | superseded | unknown` therefore mixes a stability property with a lifecycle relation.

**Change:** DEC-0007 separates version/revision identity, representation identity, mutability/stability, and lifecycle relations such as `superseded_by`.

### C. Custody/retention assertions are different from current observations

**Reviewer basis:** blind and informed; direct; material.  
**Adjudication:** ACCEPT.

The first dry run already distinguished a tracked retention assertion from fresh physical verification and refused to treat a URL as proof of current exact-artifact availability. Canonical singular `retention.status` or `external_availability.status` would erase those time semantics.

**Change:** DEC-0007 now separates project custody assertions/decisions, physical verification observations, and external-availability observations. Each observation is target-bound and time-qualified. Any "current" availability/custody status is explicitly derived rather than timeless canonical state.

### D. Publication form still mixed work kind, manifestation, and maturity

**Reviewer basis:** blind and informed; direct; material.  
**Adjudication:** ACCEPT.

The candidate `publication.form` enum repeated the original axis collapse because repository/framework/paper/specification and maturity labels can coexist.

**Change:** source/work kind is separate from repeatable publication manifestations. Maturity assertions bind to the relevant work/version/manifestation and preserve source-native labels/basis rather than forcing a universal cross-domain maturity enum.

### E. Rights remained effectively whole-source

**Reviewer basis:** blind and informed; direct; material.  
**Adjudication:** ACCEPT.

A source can contain components/representations with different terms and project postures. A single `project_posture` plus free-text scope leaves authority ambiguous and does not adequately distinguish unassessed from assessed-but-unclear.

**Change:** canonical rights data becomes repeatable scoped project assessments. Each assessment records target/behavior, posture, terms/conditions/exclusions, basis/process, and assessment time when known. Absence of an assessment means unassessed; `unclear` requires an assessment that actually encountered unresolved uncertainty. Whole-source posture is canonical only when its declared scope genuinely covers the whole source; otherwise it is a derived view.

### F. Derived summaries lacked exact dependency and freshness semantics

**Reviewer basis:** blind and informed; direct/inferential; material.  
**Adjudication:** ACCEPT.

"Lossless for the consumer" is too subjective and does not prevent stale roll-ups when EVD or representation membership changes.

**Change:** derived summaries are noncanonical views/caches. They require exact dependencies/revisions, target-set selection semantics, derivation identifier/version, as-of/computation time where relevant, and a named predicate/consumer contract. Dependency changes require invalidation or recomputation, and one scope cannot satisfy another gate.

### G. Normative policy, candidate serialization, and migration oracle were blurred

**Reviewer basis:** informed; inferential; material.  
**Adjudication:** ACCEPT.

The previous DEC said exact field names could change while simultaneously presenting concrete YAML as "minimum semantics." That made it unclear what acceptance would actually ratify and allowed a future dry run to pass by preserving raw text or marking everything unknown.

**Change:** DEC-0007 now has three explicit layers: normative invariants, a non-normative candidate serialization for testing, and a separate second-dry-run acceptance gate. Passing requires per-record receipts, mechanical/unresolved/manual classification, round-trip provenance accounting, structural checks, and explicit reporting of any distinction that cannot be represented without fabrication or scope collapse.

### H. Structural integrity checks cannot remain merely optional

**Reviewer basis:** blind; inferential; material.  
**Adjudication:** ACCEPT WITH BOUNDARY.

If exact target identity and dependency binding are the authority boundary, uniqueness/resolution/reference checks are not optional. However, DEC-0007 should not absorb the full Research Integrity V1.2 enforcement policy.

**Change:** DEC-0007 now makes a bounded set of structural invariants mandatory once the new representation becomes authoritative: unique/resolvable targets, unambiguous revision/representation semantics, valid receipt-to-target references, complete derived dependencies, valid scope references, and prohibition on legacy status satisfying new predicates. Exact validator implementation, severity, and accepted-decision gates remain Issue #14 / Research Integrity V1.2 work. Semantic truth/support remains explicitly out of scope.

### I. The live 77-record corpus does not exercise every required state

**Reviewer basis:** blind; direct; material.  
**Adjudication:** ACCEPT.

The first audit had no clean positive fixture for some exact external-only/unavailable cases, so corpus fit alone cannot test all semantic branches.

**Change:** the second dry run must test all 77 live sources **and** bounded synthetic/adversarial fixtures covering multi-object bundles, changing EVD sets, simultaneous immutable+superseded state, retained-without-fresh-check, available/unavailable/inconclusive external checks, conflicting component rights, multiple publication manifestations, historical mismatch/correction, narrow source exclusion, and derived-view invalidation.

### J. Compatibility window lacked an exit/precedence rule

**Reviewer basis:** blind; inferential; material.  
**Adjudication:** ACCEPT.

Declaring legacy `status` non-authoritative is insufficient if old readers continue to use it indefinitely or if conflicts are silently resolved from it.

**Change:** DEC-0007 now requires an inventory of authority-bearing readers/writers, prohibits legacy status from satisfying new predicates, requires explicit conflict reporting, and ends compatibility only after gates/consumers migrate or use an explicit adapter and tests show intended predicates are unchanged. Rollback/history receipts remain preserved.

## Additional repository-grounded issue found during adjudication

### K. Retiring legacy `status` must not silently delete its narrow rejected-source behavior

**Basis:** direct repository inspection, not a REV-0013 reviewer objection.

Current `tools/research_integrity.py` explicitly warns when an EVD uses a source whose source `status` is `rejected` (`EVIDENCE_USES_REJECTED_SOURCE`). Therefore legacy `status` is not only overloaded trust/curation state; one value also has a concrete source-selection/exclusion consumer.

**Adjudication:** MATERIAL and accepted into the revision.

**Change:** DEC-0007 now requires a deliberately narrow source-selection/disposition assertion for declared project use when that behavior is needed. It must not imply review, quality, support, version, rights, or availability. The migration may not mechanically translate `candidate`, `reviewed`, or `canonical`, and it may translate a legacy `rejected` value only when existing metadata or an explicit adjudication establishes the narrower exclusion meaning. Compatibility cannot end until the existing rejected-source consumer is migrated or intentionally replaced.

## Overall adjudication

REV-0013's `REVISE` verdict was warranted. The central decision survived: the overloaded source status should lose authority, and source state should be expressed as scoped assertions/provenance rather than a larger lifecycle scalar. The reviewers correctly identified that the first scoped serialization still repeated several scalar/scope mistakes.

The revision was narrowing/clarifying rather than a new architecture claim. No additional model review was required merely to count another vote. The next useful falsification step was the second read-only corpus-plus-fixture dry run against the revised normative invariants and non-normative test serialization.

That second dry run is now complete and has been separately adjudicated at:

`research/audits/DEC-0007-scoped-state-dry-run-v2-adjudication.md`

Its result supports **accepting DEC-0007's normative policy**, while rejecting the earlier literal candidate YAML as sufficient without the S1-S4 serialization bindings. Canonical source migration remains a separate authorization.
