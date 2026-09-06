# REV-0010 — DR-0002 candidate evidence adjudication

```yaml
id: REV-0010
date: 2026-09-06
status: completed
review_type: source-bounded-evidence-adjudication
target: PR-18 / EVD-0034 through EVD-0098
reviewer:
  actor: model
  model: GPT-5.6 Sol
  configuration: informed project-context review
inputs:
  - PR #18 candidate EVD records and intake summaries
  - user-supplied concatenated DR-0002 extracted primary-source corpus covering all 47 conceptual sources
external_web_used: false
raw_artifact_visual_review: false
```

## Purpose

Independently adjudicate the 65 DR-0002 candidate evidence records against the extracted primary-source text supplied for all 47 conceptual sources.

This review checks whether each candidate EVD is a defensible atomic representation of what the reviewed source actually says. It is not a second literature search and does not treat a locator match as proof that the underlying research result is true.

## Review boundary

For each EVD, this review checked:

- whether the source text contains the stated proposition;
- whether the proposition is atomic enough to be independently used;
- whether wording stays within the source's scope;
- whether an empirical result is distinguished from a framework/specification description;
- whether an operator-observed discrepancy is distinguished from an author-stated limitation;
- whether `source_statement` remains separate from `our_use`;
- whether source-family dependence or version/maturity limits require a caveat.

This review did **not**:

- reproduce any empirical experiment;
- independently re-hash the original 415 acquired artifacts;
- resolve the 17 remaining unclear redistribution/license scopes;
- establish that related paper/repository artifacts are independent evidence;
- visually inspect every diagram/table/formula omitted from text extraction;
- resolve exact historical correspondence between Deep Research's originally reviewed bytes and the pinned acquisition artifacts;
- accept any build-vs-borrow disposition or architecture decision;
- create canonical claim-support edges.

The full-text corpus supplied for adjudication contained 47 source sections and retained PDF page or document-section boundaries. Mechanical locator verification had already been performed separately in PR #18; this review focused on semantic fidelity, scope, and atomicity.

## Verdict summary

| Verdict | Count |
| --- | ---: |
| Accept | 64 |
| Split | 1 |
| Revise | 0 |
| Reject | 0 |
| Defer | 0 |
| **Total** | **65** |

The only substantive intake repair is **EVD-0056**, which currently combines two distinct methodological caveats from the SodaMem evaluation: best-of-three result selection and same-model self-grading. Both are source-supported, but they should be represented as separate evidence units.

If that split is applied using the next available ID, DR-0002 will contain 66 reviewed evidence records, EVD-0034 through EVD-0099.

## Row-level adjudication

| EVD | Verdict | Adjudication |
| --- | --- | --- |
| EVD-0034 | accept | The survey explicitly defines execution provenance as the complete typed representation of an agent run and evidence tracing as its evidence-support/influence projection. Keep as an organizing definition, not an empirical equivalence result. |
| EVD-0035 | accept | The survey explicitly proposes six comparison dimensions: trace sources; evidence/execution units; provenance relations; tracing granularity/timing; representation forms; trust functions. |
| EVD-0036 | accept | AgentTrace explicitly defines operational, cognitive, and contextual telemetry surfaces. The candidate correctly treats this as a system/schema description, not a security guarantee. |
| EVD-0037 | accept | AgentTrace describes operational and cognitive persistence to JSONL and contextual events primarily through OpenTelemetry, with optional local mirroring. The privacy/redaction caveat remains important. |
| EVD-0038 | accept | PROV-AGENT explicitly extends W3C PROV with agentic-workflow concepts and connects model invocations, prompts, responses, agent tools, workflow tasks, and data. |
| EVD-0039 | accept | Agent-Sentry explicitly uses a three-layer pipeline: provenance/structural classification, provenance-aware sensitive-argument allowlisting, then an LLM judge for residual ambiguous actions. |
| EVD-0040 | accept | The acquired Agent-Sentry artifact says 95.1% benign executions allowed in the abstract and 95.4% in the introduction while both report 94.3% attack blocking. This is an operator-observed textual inconsistency, not an author-stated limitation. |
| EVD-0041 | accept | PaperTrail explicitly decomposes both LLM answers and source documents into claims/evidence and surfaces support, unsupported statements, and omissions. |
| EVD-0042 | accept | PaperTrail reports lower trust/caution under its interface without a corresponding aggregate behavioral change in reliance on generated edits. Keep bounded to its 26-participant, two-task within-subjects study. |
| EVD-0043 | accept | F(AI)²R explicitly separates AI-assisted authoring from a later machine-readable audit/provenance pass. Treat as method/design prior art rather than proof of superior research quality. |
| EVD-0044 | accept | F(AI)²R explicitly reserves verification rungs for human grant. This is evidence about the proposed governance model, not a universal requirement. |
| EVD-0045 | accept | FActScore decomposes generated text into atomic facts and computes the proportion supported by the designated knowledge source. |
| EVD-0046 | accept | FActScore's limitations explicitly say its main experiments focus on people biographies and Wikipedia. The candidate correctly treats this as a scope limit rather than evidence the method cannot transfer. |
| EVD-0047 | accept | FEVER explicitly distinguishes Supported, Refuted, and NotEnoughInfo and couples Supported/Refuted judgments to evidential sentences. |
| EVD-0048 | accept | FEVER reports 31.87% best baseline performance when correct evidence is required versus 50.91% when evidence is ignored. Keep specific to the 2018 baseline/task. |
| EVD-0049 | accept | ARES explicitly evaluates context relevance, answer faithfulness, and answer relevance using separate adapted judges. |
| EVD-0050 | accept | ARES explicitly uses a human-annotated validation sample with prediction-powered inference to mitigate aggregate judge prediction error and produce uncertainty estimates. Do not interpret as human-free or per-item correctness. |
| EVD-0051 | accept | RAGChecker explicitly separates retrieval and generation error diagnosis rather than reducing system quality to one whole-response metric. |
| EVD-0052 | accept | RAGChecker's limitations explicitly state that its metrics do not distinguish RefChecker Neutral from Contradiction outcomes. |
| EVD-0053 | accept | MemIR explicitly distinguishes raw evidence, retrieval cues, and truth-bearing claims, with factual authorization routed through supported claim atoms. |
| EVD-0054 | accept | MemIR explicitly states that complex cross-claim reasoning remains heavily dependent on the downstream generation model. |
| EVD-0055 | accept | SodaMem explicitly stores provenance spans and multiple temporal dimensions, including recorded/mentioned or occurrence/validity-oriented state information and update relations. |
| **EVD-0056** | **split** | The candidate contains two independently meaningful methodological facts: (1) the reported 92.8% LongMemEval-S result is the **best of N=3** runs, with a lower reported median; and (2) the store-of-record setup uses the same Flash model as reader and judge and explicitly describes this as **self-grading**. Both are direct, but they should not share one atomic EVD. |
| EVD-0057 | accept | SodaMem explicitly disclaims a unified rerun of all baselines and describes many comparison-cost figures as reconstructed/order-of-magnitude estimates. |
| EVD-0058 | accept | VeriGraph explicitly separates structural traceability by graph reachability from semantic support assessed through claim-level evidence evaluation. |
| EVD-0059 | accept | VeriGraph explicitly introduces computational, grounding, and derivational expansion primitives. |
| EVD-0060 | accept | YesWorkflow explicitly recovers workflow/dataflow structure from annotations in ordinary scripts without requiring execution inside a workflow engine. |
| EVD-0061 | accept | PROV-DM directly defines Entity as a physical, digital, conceptual, or other kind of thing with fixed aspects. |
| EVD-0062 | accept | PROV-O explicitly provides qualification patterns to add further aspects/attributes to provenance relationships. This does not confer epistemic validity. |
| EVD-0063 | accept | PROV-CONSTRAINTS explicitly defines validation intended to ensure that a PROV instance represents a consistent history. This is structural/history consistency, not truth checking. |
| EVD-0064 | accept | PROV-JSON describes a compact JSON representation intended to preserve PROV information and support efficient access. Preserve its Member Submission rather than Recommendation status. |
| EVD-0065 | accept | PROV-JSONLD explicitly specifies a JSON-LD serialization/mapping of PROV to Linked Data. Preserve its specification maturity/status. |
| EVD-0066 | accept | Web Annotation TextQuoteSelector requires an `exact` quote in normalized form and permits/recommends surrounding context through prefix/suffix. |
| EVD-0067 | accept | Web Annotation TextPositionSelector defines an inclusive start and exclusive end position. |
| EVD-0068 | accept | CiTO explicitly defines a citation relation for a citing entity disagreeing with statements, ideas, or conclusions in a cited entity. Keep citation intent distinct from independently assessed logical contradiction. |
| EVD-0069 | accept | Nanopublication guidance explicitly separates assertion, assertion provenance, and publication information into named graph components. |
| EVD-0070 | accept | Trusty URI documentation explicitly describes identifiers containing hash material that can be used to verify the referenced resource. This is integrity/identity, not truth. |
| EVD-0071 | accept | OpenTelemetry documentation explicitly describes correlating traces, metrics, and logs through shared context. Treat as observability design, not claim provenance. |
| EVD-0072 | accept | OpenLineage distinguishes runtime `RunEvent` observations from design-time `JobEvent`/`DatasetEvent` material not tied to a particular run. |
| EVD-0073 | accept | RO-Crate explicitly represents a research object using a JSON-LD metadata document connecting data entities and contextual entities. |
| EVD-0074 | accept | OPMW explicitly models both workflow templates and workflow execution traces/accounts. |
| EVD-0075 | accept | SWHID core identifiers are type-specific intrinsic software identifiers constructed from cryptographic content/Merkle-style hashes. Keep version-specific algorithm details scoped to the reviewed specification. |
| EVD-0076 | accept | SWHID line qualifiers explicitly use one-based inclusive line-number ranges. |
| EVD-0077 | accept | MLflow Tracking explicitly organizes parameters, metrics, metadata, and output artifacts around runs/executions. |
| EVD-0078 | accept | MLflow Dataset documentation explicitly distinguishes dataset name, digest, source, and optional schema/profile metadata. |
| EVD-0079 | accept | in-toto Statement v1 binds typed predicates to subject artifacts identified by digest and requires a predicate type. |
| EVD-0080 | accept | in-toto Link v0.3 models one supply-chain step with output/product subjects and input materials. |
| EVD-0081 | accept | in-toto Test Result explicitly defines one test-suite invocation that may carry results for multiple individual tests. |
| EVD-0082 | accept | in-toto Test Result explicitly includes both invocation result and the test configuration used, enabling policy checks over both. |
| EVD-0083 | accept | The reviewed SLSA provenance schema explicitly separates `buildDefinition` inputs/configuration from `runDetails` for the particular build execution. Preserve that the reviewed v1.1 page is retired. |
| EVD-0084 | accept | The pinned Python `prov` README explicitly advertises import/export support for PROV-O/RDF, PROV-XML, PROV-JSON, and PROV-JSONLD. |
| EVD-0085 | accept | The reviewed OpenTelemetry GenAI convention says one logical-operation span should encompass automatic retries. Therefore one span must not be assumed to equal one provider attempt. Preserve Development status. |
| EVD-0086 | accept | The reviewed OpenTelemetry GenAI convention treats input-message content as opt-in/sensitive rather than default telemetry. Preserve Development status. |
| EVD-0087 | accept | The pinned Flowcept material explicitly maps PROV-AGENT provenance into Workflow, Task, and Blob/Object-oriented records. Treat as implementation mapping, not evidence semantics. |
| EVD-0088 | accept | The pinned Executable Claim Provenance implementation explicitly represents report claims with typed fields including claim type, subject, relation, object, and required evidence. |
| EVD-0089 | accept | Executable Claim Provenance explicitly limits its current scope to small deterministic curated ontology-driven pilots rather than arbitrary natural-language truth validation. |
| EVD-0090 | accept | The pinned FActScore implementation applies a gamma-dependent fact-count penalty to supported-fact precision when gamma is enabled; gamma therefore belongs in evaluator provenance. |
| EVD-0091 | accept | Ragas `SingleTurnSample` explicitly separates retrieved contexts from reference contexts and generated response from reference answer. |
| EVD-0092 | accept | The pinned ARES repository documentation requires at least 50 human-labeled validation examples and recommends several hundred. Keep distinct from the paper's specific ~150+ experimental setup. |
| EVD-0093 | accept | The pinned RAGChecker implementation has distinct claim-extraction/checking configuration and supports NLI, AlignScore, or LLM checker paths. |
| EVD-0094 | accept | The pinned SodaMem implementation stores source-span provenance including turn identity, character offsets, text hash, and alignment method/confidence. |
| EVD-0095 | accept | The pinned Graphiti `EntityEdge` structure stores source episode references together with validity/invalidation-oriented timestamps. |
| EVD-0096 | accept | The pinned ro-crate-py implementation defaults new crates to RO-Crate 1.2 and enumerates support for 1.0, 1.1, and 1.2 variants. |
| EVD-0097 | accept | CWLProv explicitly separates execution-resource packaging, Research Object relationships, and W3C PROV execution provenance into three profile parts. |
| EVD-0098 | accept | CWLProv's BagIt profile explicitly requires payload checksums in manifests and warns consumers not to assume payload filenames are content-derived. |

## Required split for EVD-0056

### Revised EVD-0056

**Title:** `SodaMem's reported 92.8% LongMemEval-S accuracy is the best of three runs`

Suggested source statement:

> For the store-of-record LongMemEval-S configuration, SodaMem reports 464/500 (92.8%) as the best of N=3 runs, with a reported median accuracy of 90.6%.

Suggested use:

> Preserve run-selection provenance when comparing reported system accuracy; a best-of-N headline should not be read as a single-run or central-tendency estimate.

### New EVD-0099

**Title:** `SodaMem evaluates its store-of-record answers with the same Flash model used as reader`

Suggested source statement:

> The SodaMem store-of-record setup uses `deepseek-v4-flash` for planner, reader, and judge; the paper explicitly describes the evaluation as self-grading and notes that absolute accuracy may shift under an independent GPT-4o judge.

Suggested use:

> Preserve evaluator identity and dependence when interpreting model-graded benchmark results; same-model answer generation and judging is not an independent evaluation channel.

These two facts can interact, but neither entails the other. Keeping them separate allows future claims to cite the precise methodological limitation they actually use.

## Cross-cutting adjudication notes

### 1. Direct source description is not external validation

Many accepted EVDs describe a specification, ontology, software schema, or author's proposed architecture. `accept` means the candidate accurately records that source property. It does **not** mean the external design is good, empirically validated, interoperable in this repository, or appropriate to adopt.

Examples include PROV, AgentTrace, PROV-AGENT, RO-Crate, OpenLineage, in-toto, MLflow, ECP, and the various repository schemas.

### 2. Source families remain provenance-distinct but epistemically related

Paper and repository artifacts from the same project should not be counted as independent corroboration merely because they have separate source records. This applies especially to:

- survey / companion repository;
- PROV-AGENT / Flowcept;
- FActScore paper / repository;
- ARES paper / repository;
- RAGChecker paper / repository;
- SodaMem paper / repository;
- RO-Crate specification / ro-crate-py;
- OpenTelemetry overview / GenAI conventions;
- RO-Crate / CWLProv research-object lineage.

Separate artifacts are useful for versioned implementation versus paper-level claims, but artifact count is not evidence independence.

### 3. Version and maturity are part of scope

Several accepted records are only correct with their reviewed-version status attached:

- PROV-JSON and PROV-JSONLD are not the same maturity class as the core 2013 PROV Recommendations;
- the reviewed SLSA v1.1 provenance page is retired;
- the reviewed GenAI semantic conventions are marked Development;
- mutable MLflow/OpenLineage documentation should remain tied to retrieval/content fingerprints;
- repository observations apply to the pinned commits, not future releases.

### 4. Empirical findings stay bounded

Accepted empirical EVDs should retain their tested population/task/protocol rather than become generic rules. This is particularly important for:

- PaperTrail's 26-person, two-task study;
- FEVER's 2018 baseline figures;
- FActScore's biography/Wikipedia evaluation;
- ARES's domain/calibration assumptions;
- Agent-Sentry's benchmark-specific security/utility rates;
- SodaMem's benchmark/evaluator/run-selection setup.

### 5. EVD-0040 is evidence about the artifact

The 95.1%/95.4% Agent-Sentry mismatch is valid evidence that the reviewed paper contains an internally inconsistent headline number. It is not a source-stated limitation and should not be phrased as if the authors themselves flagged it.

### 6. Accepted EVDs do not automatically create support edges or architecture decisions

This adjudication advances source-to-EVD confidence only. It does not establish that any candidate:

- supports an existing CLM record;
- warrants a new project claim;
- should alter an accepted DEC record;
- should change the current research-integrity schema;
- should cause adoption of an external standard or tool.

Claim-pressure and build-vs-borrow adjudication are separate downstream tasks.

## Assessment of `our_use`

The candidate records generally keep `our_use` appropriately separate from `source_statement`.

The project-use fields are mostly phrased as comparisons, cautions, or future design questions rather than as assertions that the source already proves an AI Work Autopsy architecture. Representative examples include:

- keep operational derivation distinct from proposition support;
- distinguish execution telemetry from canonical research evidence;
- keep authorization/policy enforcement separate from provenance and evidence semantics;
- distinguish trust/provenance display from measured verification behavior;
- preserve answer correctness separately from evidential justification;
- retain contradiction versus unsupported distinctions;
- calibrate evaluator/judge configurations rather than treating a model verdict as a gold label;
- preserve provenance of run selection, grading, retries, and evaluator settings;
- use provenance/serialization/annotation standards as optional mappings or exports rather than silently replacing the canonical ledger.

No systemic case was found where `our_use` was falsely presented as a direct source finding. These fields remain synthesis and should continue to be treated that way in later claim/decision records.

## Overall adjudication

PR #18's ingestion was intentionally conservative: Astra extracted narrow, locator-checked propositions and left them unadjudicated. The high acceptance rate therefore does not imply that automated extraction is generally 98% reliable; it reflects the bounded nature of this particular intake packet and the fact that mechanically weak or duplicative propositions were filtered before this review.

The review found one atomicity issue but no unsupported candidate proposition requiring rejection.

The next mechanical step should be:

1. apply the EVD-0056 split and add EVD-0099;
2. record REV-0010 as the adjudication provenance on all accepted DR-0002 EVDs;
3. move accepted records from unadjudicated candidate state to the project's reviewed evidence state without adding claim-support edges;
4. update crosswalk/index/QA counts to 66 reviewed DR-0002 EVDs;
5. rerun the full research-integrity and test suite;
6. keep PR #18 draft until build-vs-borrow and claim-pressure effects are separately adjudicated.

> **A locator can prove that the source says something. It cannot prove that what the source says is true, independent, or applicable here.**
