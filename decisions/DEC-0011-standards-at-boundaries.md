# DEC-0011 — Keep project-owned evidence semantics canonical; test standards at capability boundaries

```yaml
id: DEC-0011
date: 2026-09-06
status: accepted
title: "Keep project-owned evidence semantics canonical; test standards at capability boundaries"

context: >
  DR-0002 / Issue #17 audited prior art before the project added more custom research infrastructure. The reviewed corpus
  shows relevant external standards, specifications and implementations for lineage, text selectors, software/content
  identity, runtime telemetry, attestations, check results and research packaging. Their maturity, version status and local
  suitability vary. The corpus also repeatedly shows that these functions are distinct: a provenance graph can be
  structurally valid without establishing semantic support; a hash can identify bytes without making them true; an execution
  span can describe a logical operation without identifying every provider attempt; and an evaluator requires its own scope,
  calibration and failure model. No item in the bounded DEC-0011 review packet establishes that one external system replaces
  the project's full Source -> EVD -> CLM evidence semantics and decision/review provenance.

options_considered:
  - option: "Migrate the canonical ledger now into a general provenance/graph platform"
    advantages:
      - standardized serialization and relationships
      - mature tooling exists for some graph/lineage capabilities
      - potential interoperability with external systems
    problems:
      - lineage/derivation semantics do not by themselves represent evidential support or validity
      - migration cost is unmeasured while the research schema is still evolving
      - no mapping or round-trip interoperability spike has established that project-relevant distinctions would be preserved
      - risks making an available graph/RDF platform the ontology before a concrete consumer requires it

  - option: "Keep all surrounding infrastructure custom and ignore external standards"
    advantages:
      - complete local control
      - lowest immediate integration complexity
    problems:
      - needlessly rebuilds established locator, telemetry, identifier, attestation and packaging mechanisms
      - creates bespoke interoperability burdens
      - conflicts with the wheel-audit requirement that custom machinery explain the unmet requirement

  - option: "Retain the current project-owned canonical composition provisionally; evaluate external standards at capability boundaries"
    advantages:
      - preserves the project's current source/evidence/claim distinctions and human-readable Git history
      - avoids rebuilding general-purpose mechanisms where prior art already exists
      - permits interoperability through maintained mappings/exports before paying canonical-store migration cost
      - keeps provenance, integrity, execution tracing, evaluation and evidence semantics explicitly separate
      - makes both continued custom ownership and future migration falsifiable against concrete requirements
    problems:
      - requires maintaining mappings where external consumers are added
      - does not immediately deliver a universal query/runtime platform
      - current canonical fitness remains an engineering hypothesis rather than a demonstrated comparative optimum

decision: >
  ACCEPTED. Retain Source/EVD/CLM/DEC/REV/EXP Markdown/YAML records as the canonical project representation for now,
  especially for project-owned epistemic assertions and review/decision provenance. This is provisional continuity policy,
  not a claim that the current schemas are uniquely necessary or superior to every external representation. Before building
  a new general-purpose mechanism, identify the capability and check relevant prior art proportional to the mechanism's size.
  Treat external standards and implementations as candidates to evaluate at explicit capability boundaries rather than as
  automatic replacement ontologies or adoption mandates. Do not build a bespoke substitute for an established external
  mechanism without documenting the unmet requirement. Do not infer semantic support, truth or verifier validity from
  provenance, reachability, integrity, execution history, test passage or standard conformance alone.

why:
  - "Provenance says where something came from. Evidence semantics says whether something supports a proposition. Execution tracing says what caused an operation. Integrity says whether bytes and attestations are intact. Evaluation estimates semantic quality. None of these entails the others."
  - "The wheel audit found substantial prior art around the project-owned epistemic composition, but the bounded review packet did not establish one external replacement for that composition."
  - "DEC-0005 already establishes Markdown/YAML plus executable integrity as the current canonical engineering choice; DR-0002 did not measure a migration benefit large enough to overturn it now."
  - "Relevant standards provide useful capability vocabularies and implementation candidates, but capability description is not local adoption validation."
  - "REV-0012 required the retention policy to be falsifiable, the interface tests to be explicit, and named technologies to remain candidates rather than mandates."

rejected_because:
  - "Immediate universal provenance/graph migration is rejected because no migration benchmark, loss analysis or round-trip interoperability test was run."
  - "Fully custom surrounding infrastructure is rejected because prior art already covers several general-purpose capability classes and custom substitutes would require a documented unmet requirement."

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
related_commits:
  - c9cb894eb9bea9c7ec6d58f656cc1923cf918b0c
  - 076c90c07d4b106cccc0a11c8411ec71d0e39a58
```

## Operating rules

1. **Name the capability before choosing machinery.** Distinguish at least semantic support, lineage/provenance, runtime observation, integrity/attestation, evaluation, state/memory and packaging.
2. **Prior-art check proportional to mechanism size.** A project-wide mechanism needs a real wheel audit; a tiny local field does not need a dissertation.
3. **Keep the current canonical representation provisionally.** A maintained mapping/export is the first interoperability move when it adequately meets the requirement, not a permanent prohibition on migration.
4. **No entailment by infrastructure.** `derived_from`, `signed`, `reachable`, `retrieved`, `passed` and `supported` remain different assertions.
5. **Trigger implementation with a concrete consumer requirement.** Discovering a standard is not itself a backlog command.
6. **Reconsider canonical ownership when the evidence changes.** If an alternative representation can preserve or explicitly account for required distinctions and demonstrates a material advantage that maintained projections cannot adequately provide, compare it against the current canonical design rather than invoking `custom semantics` as a veto.
7. **Semantic evaluators require local validation.** No evaluator category or named tool becomes an oracle merely because it emits a score; operational use requires task-relevant calibration/validation and recorded failure boundaries.

## What makes an interface bounded

A capability boundary is not established by saying `use an adapter`.

Before an external mapping, library or service becomes part of the research infrastructure, record at least:

- the **authoritative representation** and which side remains canonical;
- the **concrete consumer requirement** being solved;
- the external **candidate, version/profile and maturity/status** reviewed at decision time;
- the **fields and assertion types mapped** between systems;
- any **intentional information loss** or semantics that do not round-trip;
- how **object identity** is preserved or translated;
- expected **synchronization / round-trip behavior** where applicable;
- **failure behavior** when the projection or external dependency is unavailable or invalid;
- the relevant **conformance/interoperability result** rather than merely the existence of a specification;
- **privacy, retention or disclosure constraints** when the boundary carries sensitive content;
- **dependency and maintenance cost** at a level proportional to the change;
- the **reconsideration trigger** for keeping, replacing or removing the boundary.

A one-way lossy export can be acceptable when the consumer only needs that subset. It must be described as lossy rather than silently promoted to a second source of truth.

## First candidates to test, not adoption defaults

The review packet supports these as sensible first candidates for their bounded capability classes. It does **not** establish that they are currently the best implementation for this repository.

- **Lineage vocabulary:** evaluate W3C PROV mappings before inventing a new general lineage ontology.
- **Text locators:** evaluate Web Annotation TextQuoteSelector/TextPositionSelector semantics before inventing another passage-selector model.
- **Runtime telemetry:** if current manifests stop being adequate, evaluate OpenTelemetry-compatible correlation while preserving provider-attempt identity separately where one logical span may contain retries.
- **Software identity:** evaluate SWHID when interoperable archived-software identity adds value; retain exact hashes/commits as project assertions where they remain appropriate.
- **Attestation/check results:** evaluate in-toto Statement/Test Result concepts if typed attestations or richer machine-check records become necessary. A separate current-version review is required before treating SLSA as an implementation candidate.
- **Research packaging:** evaluate RO-Crate/ro-crate-py as an export/package candidate if a concrete public interchange requirement appears.

Evaluation frameworks and long-term memory backends are **not selected by this decision**. If either becomes operational infrastructure, open a capability-specific requirement/prior-art/acceptance review rather than inheriting a technology shortlist from DR-0002.

## What remains project-owned in the canonical composition

Project ownership here means that these distinctions and policies remain authoritative in the ledger. It does **not** require bespoke identifier schemes, provenance vocabularies or storage primitives.

The canonical composition currently owns:

- exact source/version/artifact **identity assertions**, which may use hashes, commits, SWHIDs or other fit-for-purpose identifiers;
- atomic source-bounded evidence records;
- source statement versus author interpretation versus project use;
- scope, caveats and explicit non-implications;
- extraction/review provenance;
- claim-level supporting and counter evidence;
- project decisions and rejected alternatives;
- evidence-state and confidence judgments under project policy.

A future representation may replace some or all of this canonical composition if it preserves or explicitly accounts for the distinctions the project requires and earns the migration through a documented advantage. The project is not entitled to keep custom machinery merely because it already exists.

## Reconsideration test

Revisit this decision when a concrete alternative, alone or in combination with other standards/systems, can show all of the following at the level needed by the project:

1. required proposition/evidence/claim distinctions are represented or their loss is explicit and accepted;
2. exact artifact identity and required review/decision provenance survive the mapping;
3. caveats/non-implications and authored versus derived relationships are not silently collapsed;
4. the candidate passes a documented mapping/conformance/round-trip test appropriate to the use case; and
5. it offers a material interoperability, maintenance, query, integrity or operational advantage that the maintained projection approach cannot adequately provide.

Repeated use alone is neither necessary nor sufficient for migration.

## REV-0012 acceptance gate

`REV-0012` ran the frozen bounded critique through the controlled API harness. The blind and informed stateless conditions were provenance-distinct same-model calls and are **not** treated as independent evidence.

Both recommended `REVISE` while preserving the central separation principle. The adjudication accepted all material objections and narrowed this decision accordingly:

- removed blanket maturity claims;
- made current canonical ownership provisional and falsifiable;
- defined the minimum acceptance record for a bounded interface;
- changed named technologies from defaults/preferences to first candidates to test;
- removed unsupported evaluator and temporal-memory technology specifics from the normative decision;
- clarified that project-owned identity/provenance assertions may use external standards rather than requiring bespoke mechanisms.

Frozen review outputs and the adjudication are preserved under:

`reviews/REV-0012-dec-0011-controlled-review/`

No additional reviewer call was run after these revisions because the accepted changes strictly narrow and operationalize the reviewed proposal rather than adding a new architecture claim. Re-review is required if a later change materially strengthens the technology-specific defaults, permanence of custom ownership, or migration/interoperability claims.
