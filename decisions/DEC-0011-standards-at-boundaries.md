# DEC-0011 — Keep project-specific evidence semantics; use standards at bounded interfaces

```yaml
id: DEC-0011
date: 2026-09-06
status: proposed
title: "Keep project-specific evidence semantics canonical and use mature standards at bounded interfaces"

context: >
  DR-0002 / Issue #17 audited prior art before the project added more custom research infrastructure. The reviewed corpus
  shows mature standards and systems for lineage, text selectors, software/content identity, runtime telemetry, typed
  attestations, check results, research packaging, evaluation, and temporal memory. It also repeatedly shows that those
  functions are distinct: a provenance graph can be structurally valid without establishing semantic support; a hash can
  identify bytes without making them true; an execution span can describe a logical operation without identifying every
  provider attempt; and an evaluator requires its own scope, calibration, and failure model. No reviewed system subsumes
  the project's full Source -> EVD -> CLM evidence semantics and decision/review provenance.

options_considered:
  - option: "Migrate the canonical ledger into a general provenance/graph platform"
    advantages:
      - mature graph/lineage tooling
      - standardized serialization and relationships
      - potential interoperability with external systems
    problems:
      - lineage/derivation semantics do not by themselves represent evidential support or validity
      - migration cost is unmeasured and would occur while the research schema is still evolving
      - risks making a graph database or RDF vocabulary the ontology simply because it is available
      - damages the current human-readable Git-native public artifact without a demonstrated compensating need

  - option: "Keep all infrastructure custom and ignore external standards"
    advantages:
      - complete local control
      - lowest immediate integration complexity
    problems:
      - needlessly rebuilds mature locator, telemetry, identifier, attestation, and packaging machinery
      - creates bespoke interoperability problems
      - makes future project mechanisms harder to justify under the wheel-audit success condition

  - option: "Keep the epistemic ledger custom; borrow/adapt standards at capability boundaries"
    advantages:
      - preserves the project's source/evidence/claim distinctions and human-readable Git history
      - avoids rebuilding mature commodity mechanisms
      - permits interoperability through derived mappings/exports rather than canonical-store migration
      - keeps provenance, integrity, execution tracing, evaluation, and evidence semantics explicitly separate
      - allows adoption to be triggered by a concrete requirement rather than standards tourism
    problems:
      - requires maintaining mappings between canonical records and external vocabularies where used
      - does not immediately deliver a universal query/runtime platform
      - some interoperability claims remain untested until concrete export/integration spikes are run

decision: >
  PROPOSED. Keep Source/EVD/CLM/DEC/REV/EXP Markdown/YAML records as the canonical project representation for now,
  especially for project-specific epistemic semantics. Treat external standards and libraries as bounded interface or
  projection candidates rather than replacement ontologies. Borrow mature vocabulary and conventions where they map
  cleanly; adapt an implementation only when a concrete requirement appears and the standard survives a local acceptance
  test. Do not build a custom substitute for mature lineage, selector, identifier, tracing, attestation, or research-package
  mechanisms without documenting the unmet requirement. Do not infer semantic support, truth, or verifier validity from
  provenance, reachability, integrity, execution history, or standard conformance alone.

why:
  - "Provenance says where something came from. Evidence semantics says whether something supports a proposition. Execution tracing says what caused an operation. Integrity says whether bytes and attestations are intact. Evaluation estimates semantic quality. None of these entails the others."
  - "The wheel audit found substantial prior art around the custom core, but not one existing system that replaces the project's evidence semantics without losing distinctions the project already uses."
  - "DEC-0005 already establishes Markdown/YAML plus executable integrity as the current canonical engineering choice; DR-0002 provides no demonstrated reason to pay a migration cost now."
  - "Web Annotation, PROV, OpenTelemetry, SWHID, in-toto/SLSA, and RO-Crate are more defensible defaults for their bounded problem classes than inventing parallel project-specific standards."
  - "A standard should enter the project because it solves a concrete capability gap, not because a wheel audit discovered that it exists."

rejected_because:
  - "Rejected a universal provenance/graph migration because structural lineage does not subsume evidence validity and no migration benchmark was run."
  - "Rejected fully custom infrastructure because mature standards already cover several surrounding functions and would make custom replacements difficult to justify."

supersedes: []
superseded_by: []

related_claims: []
related_sources: []
related_evidence:
  - EVD-0034
  - EVD-0058
  - EVD-0061
  - EVD-0062
  - EVD-0063
  - EVD-0066
  - EVD-0067
  - EVD-0070
  - EVD-0071
  - EVD-0073
  - EVD-0075
  - EVD-0079
  - EVD-0081
  - EVD-0082
  - EVD-0083
  - EVD-0085
  - EVD-0086
  - EVD-0096
  - EVD-0097
  - EVD-0098
related_commits: []
```

## Proposed operating rules

If accepted, this decision means:

1. **Name the capability before choosing machinery.** Is the problem lineage, semantic support, runtime observation, integrity, evaluation, memory/state, or packaging?
2. **Prior-art check proportional to mechanism size.** A new project-wide mechanism requires a real wheel audit; a tiny local field does not need a literature review.
3. **Derived projection over canonical migration by default.** Export/mapping layers should not become a second source of truth unless repeated use proves they need to.
4. **No entailment by infrastructure.** `derived_from`, `signed`, `reachable`, `retrieved`, `passed`, and `supported` remain different assertions.
5. **Trigger implementation with an unmet requirement.** `borrow` may mean terminology only; `adapt-later` is not a backlog command to integrate everything discovered.

## Bounded default mappings

These are defaults to test if/when their capability is required, not accepted dependencies:

- **Lineage:** W3C PROV vocabulary/mapping before inventing a new general lineage ontology.
- **Text locators:** Web Annotation TextQuoteSelector/TextPositionSelector semantics before inventing another passage-selector scheme.
- **Runtime telemetry:** OpenTelemetry-compatible correlation before building a bespoke trace stack; preserve attempt identity separately where one logical span may include retries.
- **Software identity:** SWHID where an interoperable archived software identifier adds value; retain existing exact hashes/commits.
- **Attestation:** in-toto/SLSA if signed machine-check provenance becomes necessary.
- **Check-result shape:** in-toto Test Result as a useful model for binding check configuration and result.
- **Research packaging:** RO-Crate/ro-crate-py as a future export candidate rather than canonical storage.
- **Semantic evaluation:** FActScore/ARES/RAGChecker/Ragas only after project-specific calibration/validation rather than as imported truth oracles.
- **Temporal memory:** borrow provenance-role/time distinctions before selecting or building a long-term memory backend.

## What remains intentionally custom

The custom epistemic layer remains justified because it records distinctions not supplied as one validated package by the reviewed standards:

- exact source/version/artifact identity;
- atomic source-bounded evidence;
- source statement versus author interpretation versus project use;
- scope, caveats, and explicit non-implications;
- review/extraction provenance;
- claim-level supporting and counter evidence;
- project decisions and rejected alternatives;
- evidence-state and confidence judgments under project policy.

This decision does not claim those primitives are novel. It says their current composition is the canonical project interface until an external system can replace it without erasing the semantics that matter.

## Acceptance gate

Do not move this decision from `proposed` to `accepted` solely because the informed producer-side adjudication likes it.

Before acceptance:

- run one bounded blind critique of the decision against the relevant reviewed-EVD packet;
- ask specifically whether the decision overstates what the prior art establishes, hides a mature existing replacement, or uses `custom epistemic core` as an unfalsifiable excuse to avoid interoperability;
- adjudicate any material objection;
- keep specific library/standard implementations deferred unless separately triggered and tested.

The blind review should challenge the architecture decision, not re-run the entire 47-source literature review.
