# REV-0011 — DR-0002 build-vs-borrow and claim-pressure adjudication

```yaml
id: REV-0011
date: 2026-09-06
status: completed
review_type: informed-architecture-and-claim-pressure-adjudication
target: DR-0002 / Issue #17 / PR #18
reviewer:
  actor: model
  model: GPT-5.6 Sol
  configuration: informed project-context review
inputs:
  - REV-0010 source-to-EVD adjudication
  - 66 reviewed DR-0002 EVDs, EVD-0034 through EVD-0099
  - DR-0002 build-vs-borrow intake matrix and source crosswalk
  - current CLM-0001 through CLM-0005
  - current DEC-0001, DEC-0003, DEC-0005 through DEC-0008
  - Issue #17 wheel-audit requirements
external_web_used: false
live_inference_calls: false
```

## Question

Now that the DR-0002 source-to-EVD layer has been reviewed, what should actually change?

The important distinction is between three different possible effects:

1. a new EVD may materially change a canonical manuscript/research claim;
2. prior art may materially change a project architecture decision without becoming manuscript evidence;
3. prior art may merely provide a useful vocabulary or interoperability option that is not worth implementing now.

Those are not interchangeable outcomes.

## Result

### Claim ledger

**No existing claim should gain a canonical support/counterevidence edge from DR-0002 at this stage.**

The corpus contains useful adjacent evidence and design examples, but its primary purpose was infrastructure prior art. Adding EVDs merely because they resemble existing project principles would blur the exact boundary the project is trying to preserve.

### Architecture

DR-0002 does materially change the project's confidence about what should remain custom versus what should be borrowed.

The strongest architecture conclusion is:

> **Keep project-specific evidence semantics as the canonical core. Borrow mature standards at bounded interfaces where they already solve lineage, location, integrity, telemetry, attestation, or packaging problems. Do not build or adopt one universal provenance system and pretend it also supplies evidence validity.**

This is recorded separately as proposed `DEC-0011` pending an appropriately independent challenge.

### Existing decisions

- `DEC-0001` survives unchanged. External claim/evidence systems reinforce the usefulness of proposition-level units, but they do not supply this project's exact Source -> EVD -> CLM semantics.
- `DEC-0003` survives unchanged. FEVER, ARES, RAGChecker, in-toto Test Result and ECP add examples of property-specific evaluation and bounded verifier semantics; none proves a universal routing architecture.
- `DEC-0005` survives and is strengthened as an engineering choice. The prior art makes a wholesale database/graph migration less—not more—urgent because interoperability can be projected from human-readable canonical records.
- `DEC-0006` survives unchanged. F(AI)²R and SodaMem provide additional reasons to retain producer/reviewer/evaluator configuration, but artifact count still must not be treated as epistemic independence.
- `DEC-0007` receives **material new pressure**. The 47-source ingestion made the overloaded single source state concrete: exact artifact identity, extraction/review completion, publication/version state, historical correspondence, and redistribution permission diverged repeatedly. Any accepted revision should add rights/redistribution state to the candidate dimensions rather than treating licensing as a note attached to one global status.
- `DEC-0008` survives unchanged. External graph/RDF conventions do not create a reason to hand-maintain relationships that can be derived from canonical authored edges.

## Claim-pressure adjudication

### CLM-0001 — A second AI review is not automatically independent scrutiny

Relevant DR-0002 material:

- `EVD-0099`: SodaMem's same-model self-grading configuration;
- `EVD-0050`: ARES calibration with human labels;
- `EVD-0043`-`0044`: F(AI)²R review/provenance separation.

**Disposition: no claim edge.**

`EVD-0099` is useful evidence that evaluator identity/dependence can matter, but it is not a study of producer/reviewer error independence or incremental second-review utility. Adding it as direct support for CLM-0001 would recreate the same construct-slippage that EXP-0008's critics objected to. It is better used as architecture/process evidence for recording evaluator provenance.

### CLM-0002 — Direct assistance is not uniformly the best allocation

Relevant DR-0002 material:

- `EVD-0042`: PaperTrail changed reported trust/caution without an aggregate change in continued editing reliance.

**Disposition: no claim edge.**

PaperTrail studies a scholarly editing/provenance interface. It does not compare task-allocation policies in the sense used by CLM-0002. The result may matter later for interface-mediated verification behavior, but using it as allocation evidence would broaden the claim's construct without need.

### CLM-0003 — Information availability is not reliable use

Relevant DR-0002 material:

- `EVD-0053`-`0055`: MemIR/SodaMem representation rules;
- `EVD-0094`-`0095`: provenance and temporal fields in SodaMem/Graphiti implementations.

**Disposition: no claim edge.**

These records mostly describe proposed or implemented state representations. They do not directly show the availability/retrieval-versus-use failure modes that support CLM-0003. They are candidate remedies or design vocabularies, not additional demonstrations that those remedies work.

### CLM-0004 — Verifier type is not verifier validity

Relevant DR-0002 material:

- `EVD-0048`: FEVER baseline performance differs when correct evidence is required;
- `EVD-0050`: ARES uses calibrated/human-annotated aggregate correction;
- `EVD-0052`: RAGChecker collapses Neutral/Contradiction in the described metrics;
- `EVD-0058`: VeriGraph separates structural reachability from semantic support;
- `EVD-0081`-`0082`: in-toto Test Result binds result and test configuration;
- `EVD-0089`: ECP limits its executable checks to curated deterministic predicates.

**Disposition: no canonical edge for now; materially consistent adjacent evidence.**

This group strongly agrees with the project's property-specific verification principle, but most records are framework/specification semantics rather than matched empirical tests of verifier-category validity. `EVD-0048` is the strongest empirical candidate, yet the current CLM already has direct empirical support across deterministic and model-based verifiers. Adding more aligned evidence would increase artifact count more than it changes the claim's warranted scope. Keep these records available for chapter/examples and decision design instead of treating corroborative adjacency as mandatory support.

### CLM-0005 — AI effects are conditional

Relevant DR-0002 material:

- `EVD-0046`: FActScore domain limits;
- `EVD-0042`: bounded PaperTrail user study;
- `EVD-0057`: SodaMem comparisons are not one controlled baseline rerun.

**Disposition: no claim edge.**

These records demonstrate why evaluation claims require scope discipline, not heterogeneous deployment effects across tasks/workers/workflows. They are excellent examples of transfer limits but not direct support for CLM-0005's empirical synthesis.

## Final build-vs-borrow adjudication

`borrow` means borrow a vocabulary, relation, locator convention, or data-model idea while retaining this project's canonical implementation. It does **not** mean add a dependency now.

`adapt-later` means the external standard/library is the default candidate if a concrete trigger appears, but no implementation is justified by current needs.

| Capability | Final disposition | Reason |
| --- | --- | --- |
| Entity/activity/agent lineage vocabulary (PROV-DM/O/Constraints) | **borrow** | Mature lineage vocabulary; does not encode evidential validity. Map/export only where useful. |
| PROV JSON/JSON-LD serialization | **defer** | No current consumer requires a PROV interchange file. Do not build an exporter merely because a serialization exists. |
| Agent workflow lineage (PROV-AGENT/Flowcept/OpenLineage/OPMW) | **defer** | Useful if runtime workflow provenance becomes a real requirement; currently broader and heavier than the project needs. |
| Operational spans/correlation (AgentTrace/OpenTelemetry GenAI) | **adapt-later** | If runtime tracing expands, use OTel-compatible semantics rather than inventing another trace stack; current committed run manifests remain sufficient. |
| Atomic proposition/evidence semantics | **custom** | This is the project's differentiating epistemic layer. External systems address parts of it, but none subsumes source statement vs author interpretation vs project use, EVD/CLM review provenance, and current ledger policy. |
| Source passage locators (Web Annotation selectors) | **borrow** | Quote + surrounding context + explicit offset semantics map cleanly onto the existing fingerprinted locator model. No need to adopt JSON-LD storage. |
| Citation intent / nanopublication packaging | **borrow selectively** | Useful relation vocabulary and assertion/provenance separation; RDF packaging is not justified as canonical storage. |
| Human claim-source inspection UI (PaperTrail) | **defer** | Interesting interface prior art, but its study does not justify building a UI before the manuscript/research workflow proves a need. |
| Immutable content/software identifiers (SWHID/Trusty URI) | **borrow selectively** | Use standard identifiers when interoperating with archived software; keep SHA-256/commit fingerprints as current canonical object identity. Do not invent a new universal identifier. |
| Signed/typed artifact attestations (in-toto/SLSA) | **adapt-later** | Default to established attestation formats if signatures/policy verification become required; there is no current trust-root/signing requirement. |
| Check-invocation result semantics (in-toto Test Result) | **borrow** | Explicit test configuration + result is a useful template for verifier provenance without requiring full in-toto adoption. |
| Calibrated semantic evaluators (ARES/FActScore) | **defer** | Any adoption would require project-specific labeled data/calibration. Do not install a semantic verifier and call its score truth. |
| RAG diagnostic metrics (RAGChecker/Ragas) | **defer** | Useful concepts, but the project is not primarily a RAG evaluation system and metric semantics do not map cleanly enough to justify machinery now. |
| Typed/temporal memory (MemIR/SodaMem/Graphiti) | **borrow** | Raw evidence/inferred facts/temporal applicability distinctions are relevant; adopting a memory backend would outrun demonstrated project needs. |
| Experiment/run tracking (MLflow) | **borrow vocabulary; defer service** | Run/dataset separation is useful, but Git + manifests already cover the current scale. Service adoption adds infrastructure without a demonstrated gap. |
| Research package export (RO-Crate/ro-crate-py) | **adapt-later** | Strong default for a future public/exportable research package; not a reason to replace canonical Markdown/YAML now. |
| Workflow-run compendium (CWLProv/YesWorkflow) | **borrow selectively** | Useful distinctions between prospective structure, run provenance and package manifests; no workflow engine is warranted. |
| Authoring/review responsibility (F(AI)²R) | **borrow** | Supports explicit review-role provenance, but its human-only verification rungs need not become this project's universal authority model. |

## Specific recommendations

### Immediate / low-cost

1. **Keep the canonical Source/EVD/CLM/DEC/REV/EXP ledger.** Do not migrate to RDF, a graph database, OpenLineage, MLflow, or an agent provenance platform merely to conform to prior art.
2. **Turn prior-art checking into a standing infrastructure rule.** Before adding a new methodological mechanism, identify the capability, search for an existing standard/library proportional to the size of the mechanism, and document why borrowing is insufficient if custom machinery is chosen.
3. **Revise and accept DEC-0007's principle of orthogonal source state before the next large corpus ingestion.** The final migration design should explicitly separate at least review state, exact version/artifact state, publication/maturity state, and rights/redistribution state. Historical-DR correspondence may need its own provenance field rather than another global status.
4. **Document an optional Web Annotation mapping for locators.** Existing `anchor_quote`, normalization, artifact fingerprint and offsets can map to TextQuoteSelector/TextPositionSelector semantics without changing canonical storage.
5. **Keep semantic support edges separate from provenance/derivation edges.** A future external graph/export may contain both, but `wasDerivedFrom`, reachability, citation, or hash identity must never silently become `supports`.

### Triggered, not immediate

6. **If API/tool runtime tracing becomes substantially more complex, prefer OpenTelemetry-compatible trace/span correlation.** Preserve explicit provider-attempt identity because the GenAI convention may group retries into one logical span.
7. **If machine-verifier records expand, borrow in-toto Test Result's separation of test configuration from result.** Do not equate a passing result with adequate coverage.
8. **When public/package export becomes a real requirement, spike RO-Crate/ro-crate-py against an explicit acceptance test.** Keep Git/Markdown canonical unless the spike demonstrates a concrete interoperability win.
9. **If signed attestations or supply-chain policy become necessary, use in-toto/SLSA rather than inventing a signature/attestation protocol.** Define the trust root first.
10. **If automated semantic scoring becomes a production component, require a project-specific labeled/calibration set and record evaluator configuration.** FActScore/ARES/RAGChecker/Ragas are evaluation candidates, not oracle certificates.
11. **If long-term state becomes operational rather than merely researched, borrow typed/temporal memory distinctions before selecting a memory backend.** Measure stale-use/conflict-resolution failures on project tasks before adopting one.

## Things this project should explicitly not rebuild now

- a universal provenance ontology;
- a graph database solely because the record set is graph-shaped;
- a custom distributed tracing framework;
- a new content-addressed identifier scheme;
- a custom signing/attestation standard;
- a bespoke research-package container format;
- a generic RAG evaluation framework;
- a production memory graph/backend without a demonstrated project-specific retrieval/state failure that current records cannot manage;
- a universal semantic verifier that claims structural provenance and truth are the same property.

## Why the custom core survives the wheel audit

The custom part of this repository is justified **only where the project has semantics the neighboring standards do not provide**.

The strongest example is the Source -> EVD -> CLM chain. PROV can describe that an extraction activity produced an EVD artifact from a source artifact. Web Annotation can describe where a source span lives. A hash can bind exact bytes. An in-toto statement can attest that a check ran. An evaluator can estimate whether one proposition is supported.

None of those facts, alone or in combination, means the project's interpretation is warranted.

The canonical ledger therefore still needs a place for:

- source-bounded statement;
- what was measured/examined;
- author interpretation;
- project use;
- caveats and non-implications;
- review provenance;
- claim-level synthesis and counterevidence;
- explicit decision provenance.

That is the actual answer to Issue #17's success condition: **the custom layer is custom because it carries epistemic semantics and project decisions; the surrounding commodity functions should not be custom unless a concrete gap survives the wheel audit.**

## Residual uncertainty

- The corpus is broad but not exhaustive prior-art research for every future capability.
- Several standards/docs are version-sensitive or immature; `borrow` does not mean their current reviewed version is forever preferred.
- Migration cost estimates in the intake matrix are qualitative, not measured person-hours.
- No interoperability spike or round-trip export test was performed.
- No external human reviewer has challenged this adjudication.
- The current reviewer has full project context; this is an informed architecture judgment, not an independent blind audit.

## Next gate

Create proposed `DEC-0011` for the high-level standards/custom-core policy, then subject that candidate to a bounded blind review before accepting it or making schema/architecture changes.

Do **not** use the blind review to reopen the already-frozen REV-0010 source-to-EVD adjudication unless it identifies a concrete dependency between the architecture decision and a misrepresented EVD.
