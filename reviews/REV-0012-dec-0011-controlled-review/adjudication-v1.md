# REV-0012 — Controlled adversarial review of DEC-0011

```yaml
id: REV-0012
date: 2026-09-06
status: completed
review_type: controlled-bounded-architecture-critique
target: DEC-0011
reviewer:
  actor: model
  model: GPT-5.6 Sol
  reasoning_effort: high
run_id: 20260906T150342Z-1a4f0e12
conditions:
  - blind
  - informed
application_state: stateless
conversation_object_used: false
previous_response_id_used: false
tools_enabled: false
store: false
max_retries: 0
valid_trials: 2
independence_note: >
  The two outputs are provenance-distinct stateless calls from the same model/configuration. The informed condition adds
  project context to the unchanged blind packet. Their agreement is a context-sensitivity/convergence observation, not two
  independent lines of evidence and not an independent external reviewer.
inputs:
  - reviews/REV-0012-dec-0011-controlled-review/developer-v1.md
  - reviews/REV-0012-dec-0011-controlled-review/blind-stimulus-v1.md
  - reviews/REV-0012-dec-0011-controlled-review/informed-appendix-v1.md
  - reviews/REV-0012-dec-0011-controlled-review/results/api/20260906T150342Z-1a4f0e12/manifest.json
  - reviews/REV-0012-dec-0011-controlled-review/results/api/20260906T150342Z-1a4f0e12/01-blind-trial-01.json
  - reviews/REV-0012-dec-0011-controlled-review/results/api/20260906T150342Z-1a4f0e12/02-informed-trial-01.json
```

## Question

Does the bounded evidence packet warrant proposed `DEC-0011` at its current wording and level of specificity?

The blind condition is the acceptance-gate critique. The informed condition is a sensitivity check asking whether project context changes the criticism structure. It is not counted as an independent reviewer.

## Raw result

Both valid conditions returned **REVISE**.

The central architecture principle survived in both conditions:

- provenance, reachability, integrity, execution history, packaging, test results and semantic support are different assertions;
- the current ledger can reasonably remain canonical for now;
- prior art should be checked before inventing general-purpose infrastructure;
- standard conformance or integrity does not establish epistemic truth/support.

The review did **not** warrant the stronger maturity language, several technology-specific preferences, or a projection-first policy without explicit reconsideration and acceptance criteria.

## Normalized material objections and adjudication

### 1. Blanket `mature standards` language overstates the packet

**Criticism:** The packet establishes capabilities and useful prior-art candidates, not uniform maturity, production suitability, interoperability or local adoption fitness. The reviewed OpenTelemetry GenAI convention was Development-status, the reviewed SLSA page was retired, in-toto Test Result was v0.1, and ro-crate-py had no local conformance/round-trip test.

**Evidence basis:** direct.

**Materiality:** material.

**Adjudication:** **accept.** Revise the title, context and operating language to refer to external standards/prior-art candidates rather than collectively calling them mature. Require current version/status and local suitability checks before any candidate becomes preferred implementation machinery.

### 2. Retaining the project-owned canonical core was insufficiently falsifiable

**Criticism:** The packet warrants preserving the project's distinctions and continuing the current representation provisionally. It does not establish the superiority or unique necessity of the Markdown/YAML schemas, nor that no external representation or combination could preserve the same distinctions.

**Evidence basis:** direct for the corpus/migration limits; inferential for the architectural consequence.

**Materiality:** material.

**Adjudication:** **accept.** Make retention explicitly provisional. Add a reconsideration test: canonical ownership should be revisited when an alternative can preserve or explicitly account for required distinctions/identity/review provenance and demonstrates a concrete interoperability, maintenance, query, integrity or operational advantage that maintained projections cannot adequately provide.

### 3. `bounded interface` and `local acceptance test` were too vague

**Criticism:** Those phrases carried most of the decision's guardrail against both premature migration and indefinite customism, but the decision did not define what must be tested or recorded.

**Evidence basis:** direct/inferential from the proposed rules.

**Materiality:** material.

**Adjudication:** **accept.** Define a minimum interface acceptance record covering the authoritative representation, concrete consumer requirement, candidate and version/status, field/assertion mapping, intentional information loss, identity preservation, synchronization or round-trip expectations, failure behavior, interoperability/conformance result, relevant privacy/retention constraints, dependency/maintenance cost and a reconsideration trigger.

### 4. Named technology defaults had materially different evidentiary strength

**Criticism:** PROV, Web Annotation, OpenTelemetry, SWHID, in-toto and RO-Crate have capability evidence sufficient to justify evaluation, but generally not enough to justify adoption preference. The reviewed SLSA source was retired. A capability match is not an implementation mandate.

**Evidence basis:** direct.

**Materiality:** material.

**Adjudication:** **accept.** Recast named technologies as **first candidates to test** when their capability is triggered, not defaults to adopt. Remove SLSA from a coupled in-toto/SLSA preference; require a fresh current-version review before SLSA can become a candidate implementation choice.

### 5. Evaluator and temporal-memory specifics were unsupported by the bounded packet

**Criticism:** The blind decision packet named FActScore/ARES/RAGChecker/Ragas and a temporal-memory borrowing rule without supplying the corresponding decision-relevant EVDs. Those may be plausible project hypotheses, but the bounded review could not warrant them.

**Evidence basis:** unsupported-by-packet.

**Materiality:** material because the names were normative enough to shape later selection.

**Adjudication:** **accept.** Remove those named evaluator and memory recommendations from the normative decision. Keep only generic triggered rules: semantic evaluators require local validation/calibration, and operational long-term state/memory requires its own explicit requirements and prior-art/acceptance review. Do not spend another model call merely to preserve a longer technology shortlist.

### 6. `what remains custom` conflated project-owned semantics with bespoke mechanisms

**Criticism:** Exact identity and provenance distinctions can remain project-owned assertions while still using standard identifiers or vocabularies. Calling every item `custom` ambiguously authorized the kind of identifier/provenance reinvention the decision otherwise rejects.

**Evidence basis:** direct/inferential.

**Materiality:** material.

**Adjudication:** **accept.** Rename the concept to **what remains project-owned in the canonical composition**. Clarify that project ownership is about required distinctions, policy and canonical assertions; those fields may use standard hashes, commits, SWHIDs, vocabularies or mappings where suitable. A bespoke identifier or provenance mechanism still requires a documented unmet requirement.

## Context-sensitivity result

The informed condition did not overturn the blind review. It sharpened the same core objections: maturity overclaim, status-quo/custom-core falsifiability, vague migration/interface triggers, over-specific technology preferences, unsupported evaluator/memory specifics and ambiguity between project-owned semantics and bespoke mechanisms.

That convergence is useful because the criticisms survived the addition of producer/project context. It is **not** evidence independence: both outputs used the same model family/configuration and the informed call reused the same blind packet plus context.

## Disposition

**REVISE, THEN ACCEPT WITHOUT ANOTHER REVIEWER CALL.**

A second controlled challenge is not necessary if the decision revision is strictly narrower than the reviewed proposal and implements the resolving changes above without introducing new normative technology claims. The gate asked for one bounded blind critique and adjudication of material objections; it did not require recursively reviewing every wording correction.

Re-review `DEC-0011` only if a later revision:

- reintroduces blanket maturity/adoption claims;
- makes a named implementation a normative default without a local acceptance record;
- materially strengthens the case for permanent custom canonical ownership;
- or adds a migration/interop claim not represented in this packet.

The frozen raw outputs remain the source record for what the reviewer actually saw and said. This adjudication does not rewrite them.
