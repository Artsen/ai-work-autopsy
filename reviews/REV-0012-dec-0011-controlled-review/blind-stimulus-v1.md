# Blind review packet — proposed DEC-0011

You are reviewing a proposed architecture decision using only the bounded evidence below. You are not told the producer's prior rationale, project history, or earlier review conclusions.

## Candidate decision

**Title:** Keep project-specific evidence semantics canonical and use mature standards at bounded interfaces.

**Proposed decision:**

Keep Source/EVD/CLM/DEC/REV/EXP Markdown/YAML records as the canonical project representation for now, especially for project-specific epistemic semantics. Treat external standards and libraries as bounded interface or projection candidates rather than replacement ontologies. Borrow mature vocabulary and conventions where they map cleanly; adapt an implementation only when a concrete requirement appears and the standard survives a local acceptance test. Do not build a custom substitute for mature lineage, selector, identifier, tracing, attestation, or research-package mechanisms without documenting the unmet requirement. Do not infer semantic support, truth, or verifier validity from provenance, reachability, integrity, execution history, or standard conformance alone.

**Proposed operating rules:**

1. Name the capability before choosing machinery: lineage, semantic support, runtime observation, integrity, evaluation, memory/state, or packaging.
2. Perform a prior-art check proportional to the size of a new methodological mechanism.
3. Prefer a derived mapping/export over canonical-store migration unless repeated use establishes a stronger need.
4. Keep `derived_from`, `signed`, `reachable`, `retrieved`, `passed`, and `supported` as different assertions.
5. Trigger implementation with a concrete unmet requirement. Borrowing a vocabulary or convention does not itself require adding a dependency.

**Proposed bounded defaults if a capability is later required:**

- lineage: test W3C PROV vocabulary/mappings before inventing a general lineage ontology;
- text locators: test Web Annotation selector semantics before inventing another passage-selector model;
- runtime telemetry: prefer OpenTelemetry-compatible correlation before a bespoke trace stack, while preserving provider-attempt identity separately;
- software identity: use SWHID where interoperable archived software identity adds value, while retaining exact hashes/commits;
- attestation: prefer in-toto/SLSA if signed machine-check provenance becomes necessary;
- check-result records: consider in-toto Test Result's separation of check configuration from result;
- research packaging: test RO-Crate/ro-crate-py as a future export rather than canonical storage;
- semantic evaluation: require project-specific validation/calibration before using FActScore/ARES/RAGChecker/Ragas as operational evaluators;
- temporal memory: borrow provenance-role/time distinctions before selecting or building a long-term memory backend.

**What the decision proposes to keep custom:**

- exact source/version/artifact identity;
- atomic source-bounded evidence records;
- source statement versus author interpretation versus project use;
- scope, caveats, and explicit non-implications;
- extraction/review provenance;
- claim-level supporting/counter evidence;
- project decision records and rejected alternatives;
- evidence-state/confidence judgments under project policy.

The decision does **not** claim these primitives are novel. It claims that no reviewed item in this bounded packet establishes that one external system replaces this composition without losing project-relevant distinctions.

## Evidence packet

The records below have already undergone source-to-EVD review. `Source statement` is what the reviewed source/specification/framework says. `Boundary` records what that evidence does not establish.

### EVD-0034 — execution provenance vs evidence-support projection

**Source statement:** A 2026 survey defines execution provenance as a typed graph of an agent execution and evidence tracing as the projection onto evidence-support relations.

**Boundary:** This is the survey authors' organizing definition, not an empirical equivalence test; the taxonomy does not validate individual support edges or require another project to adopt it.

### EVD-0058 — structural reachability vs semantic support

**Source statement:** VeriGraph defines structural traceability through graph reachability from raw sources to terminal claims while assessing semantic support separately through claim-level evidence evaluation.

**Boundary:** A reachable claim is not necessarily supported; semantic evaluation remains an additional procedure.

### EVD-0061 — PROV-DM entity

**Source statement:** PROV-DM defines an entity as a physical, digital, conceptual, or other kind of thing with fixed aspects.

**Boundary:** Provenance roles describe origin/responsibility, not whether a proposition is supported.

### EVD-0062 — PROV-O qualified relations

**Source statement:** PROV-O provides qualified relations for describing additional aspects of provenance relationships.

**Boundary:** An OWL relation or qualification does not validate an epistemic support judgment.

### EVD-0063 — PROV structural/history validation

**Source statement:** PROV-CONSTRAINTS defines validation intended to ensure that a PROV instance represents a consistent history.

**Boundary:** A consistent asserted history need not be an accurate account of reality.

### EVD-0066 — Web Annotation TextQuoteSelector

**Source statement:** Web Annotation TextQuoteSelector identifies selected text using a required normalized exact quote and optional surrounding context.

**Boundary:** Matching text identifies a passage but does not show the passage supports a proposition.

### EVD-0067 — Web Annotation TextPositionSelector

**Source statement:** Web Annotation TextPositionSelector represents a text selection with an inclusive start and exclusive end position.

**Boundary:** Offsets depend on the exact text representation and can change with edits.

### EVD-0070 — Trusty URI integrity

**Source statement:** The reviewed Trusty URI overview describes URIs containing a hash value for verifying the referenced resource.

**Boundary:** Only an overview/example was reviewed; integrity is not factual truth.

### EVD-0071 — OpenTelemetry correlation

**Source statement:** The OpenTelemetry overview describes correlating traces, metrics, and logs through shared context.

**Boundary:** This is an observability capability description, not a normative conformance or performance result.

### EVD-0073 — RO-Crate

**Source statement:** RO-Crate describes research objects through a JSON-LD metadata document connecting data entities and contextual entities.

**Boundary:** Package metadata does not reproduce an experiment or validate conclusions.

### EVD-0075 — SWHID

**Source statement:** SWHID core identifiers bind software objects to cryptographic hashes with object-type-specific construction rules.

**Boundary:** A SWHID uses specified object encodings and is not interchangeable with an arbitrary file SHA-256; identity is not truth.

### EVD-0079 — in-toto Statement

**Source statement:** in-toto Statement v1 binds attestations to subject artifacts matched by digest and identifies the predicate type.

**Boundary:** Digest binding does not verify the predicate claim or replace trust in the attesting party.

### EVD-0081 — in-toto Test Result invocation

**Source statement:** in-toto Test Result v0.1 models one test-suite invocation and can include results for multiple individual tests.

**Boundary:** Passing tests establish only the checks actually specified; the format does not define research truth.

### EVD-0082 — test configuration + result

**Source statement:** in-toto Test Result requires both the run result and the configuration used for the test invocation.

**Boundary:** Producer and consumer still need shared test semantics and an adequate policy.

### EVD-0083 — SLSA definition vs run

**Source statement:** SLSA provenance separates buildDefinition inputs from runDetails for a particular build execution.

**Boundary:** The reviewed SLSA v1.1 page is marked retired; no current-version adoption is implied.

### EVD-0085 — GenAI logical span and retries

**Source statement:** The reviewed OpenTelemetry GenAI span convention recommends covering a logical operation, including all automatic retries, within one span.

**Boundary:** The convention was Development-status; one logical span must not automatically be treated as one provider attempt.

### EVD-0086 — GenAI input content

**Source statement:** The reviewed OpenTelemetry GenAI inference-span convention marks input-message content as an opt-in attribute.

**Boundary:** Opt-in metadata is not a redaction implementation or proof of safe retention.

### EVD-0096 — ro-crate-py versions

**Source statement:** The reviewed ro-crate-py implementation defaults metadata to RO-Crate 1.2 and enumerates support for 1.0, 1.1, and 1.2 variants.

**Boundary:** Static version declarations are not a conformance or round-trip interoperability test.

### EVD-0097 — CWLProv separation

**Source statement:** CWLProv separates execution-resource packaging, Research Object relationships, and W3C PROV execution provenance into three profile parts.

**Boundary:** An informal workflow profile does not prove scientific reproducibility or automatically apply to non-workflow research.

### EVD-0098 — CWLProv payload integrity

**Source statement:** The CWLProv BagIt profile requires payload checksums in every manifest and does not permit consumers to assume content-derived filenames.

**Boundary:** Payload completeness and byte integrity do not show that a research conclusion follows.

## Corpus boundary

This packet is a decision-relevant subset of a 47-source prior-art intake that produced 66 reviewed evidence records across provenance/lineage, execution tracing, evidence semantics, integrity/attestation, evaluation, memory/state, and research-compendium practice. It is **not** evidence that the literature search was exhaustive, that every cited standard is mature enough for immediate implementation, that migration costs were empirically measured, or that no unreviewed system could replace the proposed custom core.

## Audit question

Does the supplied packet warrant the candidate architecture decision and its level of specificity?

Pay particular attention to:

- whether the decision properly distinguishes evidence semantics from lineage/integrity/tracing/packaging;
- whether it overclaims the maturity or adoption suitability of external standards;
- whether `keep the epistemic core custom` is actually justified or is an unfalsifiable escape hatch;
- whether `use standards at bounded interfaces` is too vague to constrain future engineering;
- whether the proposed defaults are warranted by the packet or merely plausible engineering preferences;
- whether any part should be split into a weaker accepted principle and separate implementation hypotheses.
