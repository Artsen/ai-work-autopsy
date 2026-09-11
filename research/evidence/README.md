# Evidence Ledger

Atomic evidence records extracted from sources. Review state is recorded per source and EVD; the DR-0002 evidence below is reviewed under REV-0010; source intake states remain separate.

These are intentionally smaller than source records and narrower than manuscript claims. The chain should remain inspectable:

`source -> EVD record -> claim -> manuscript`

## Current batch

| ID | Topic | Source | Primary use |
|---|---|---|---|
| EVD-0001 | Inside-frontier productivity/quality gains | Jagged Technological Frontier | CHOOSE / task fit |
| EVD-0002 | Outside-frontier accuracy loss | Jagged Technological Frontier | CHOOSE / overreliance |
| EVD-0003 | Perceived speedup vs measured slowdown | METR developer RCT | VERIFY / measurement |
| EVD-0004 | Productivity gains vary by worker experience | Generative AI at Work | CHOOSE / heterogeneity |
| EVD-0005 | Evidence consistent with worker learning | Generative AI at Work | COMPOUND / cognition |
| EVD-0006 | AI confidence associated with less reported critical thinking | Critical Thinking survey | VERIFY / metacognition |
| EVD-0007 | Critical thinking shifts toward verification/integration/stewardship | Critical Thinking survey | VERIFY |
| EVD-0008 | Four automation-related productivity-loss mechanisms | Ironies of Generative AI | VERIFY / workflow design |
| EVD-0009 | Metacognitive demands of GenAI work | Metacognitive Demands | CHOOSE / VERIFY |
| EVD-0010 | Long context can be used unevenly | Lost in the Middle | GROUND / context curation |
| EVD-0011 | AI reproduced some benefits of a human teammate | Cybernetic Teammate | COLLABORATE |
| EVD-0012 | Four task-dependent AI interaction modes | 2026 Work Trend Index | CHOOSE / taxonomy |
| EVD-0013 | Successful-deployment sample is explicitly selection-biased | Enterprise AI Playbook | evidence quality |
| EVD-0014 | Escalation oversight correlates with higher gains, but task selection confounds it | Enterprise AI Playbook | VERIFY / risk tiering |
| EVD-0015 | Antagonistic/provocative AI is an active research direction | Tools for Thought | VERIFY / research gap |
| EVD-0016 | Context + iteration + review are already mainstream prompting advice | Gemini Prompting Guide | differentiation |
| EVD-0017 | Mainstream vendor guidance already says to establish measurable outcomes | AI Skills Playbook | measurement baseline |
| EVD-0018 | Delegation, description, discernment, and diligence already exist as an AI-fluency framework | AI Fluency summary | differentiation |
| EVD-0019 | Deterministic tests can certify bad patches when the oracle is incomplete | UTBoost | VERIFY / oracle validity |
| EVD-0020 | Selective automation nearly captured the best collaboration policy | Designing Human-AI Collaboration | CHOOSE / allocation |
| EVD-0021 | AI predictions did not improve average radiologist performance | Radiology experiment | CHOOSE / COLLABORATE |
| EVD-0022 | Multi-agent debate often fails to beat strong simple baselines | Stop Overvaluing MAD | VERIFY / agents |
| EVD-0023 | Long delegated editing can silently corrupt the working artifact | DELEGATE-52 | CHOOSE / VERIFY / COMPOUND |
| EVD-0024 | Plausible distractors can sharply degrade modern reasoning models | NoisyBench | GROUND |
| EVD-0025 | Agentic workflows can amplify noisy-context errors | NoisyBench | GROUND / VERIFY / agents |
| EVD-0026 | Updated evidence can be retrieved while stale state still controls behavior | STALE | COMPOUND / memory |
| EVD-0027 | Self-refinement can amplify a model's bias toward its own output | Pride and Prejudice | VERIFY / self-review |
| EVD-0028 | Generation skill does not fully predict critique/correction skill | CriticBench | VERIFY / reviewer selection |
| EVD-0029 | Debate can improve weak oversight under controlled information asymmetry | Khan et al. debate | VERIFY / adversarial review |
| EVD-0030 | Calibrated abstention can route uncertain evaluations | Trust or Escalate | VERIFY / escalation |
| EVD-0031 | Useful cross-model auditors are failure-specific | Chain-of-Models | VERIFY / reviewer diversity |
| EVD-0032 | LLM code review is useful but not a standalone approval gate | Cihan et al. code review | VERIFY / software |
| EVD-0033 | A single LLM-judge call can be a noisy measurement | Coin Flip Judge | VERIFY / judge reliability |

## DR-0002 reviewed evidence

The original 65-candidate Astra intake was adjudicated by [REV-0010](../../reviews/REV-0010-dr-0002-evidence-adjudication.md): 64 accepted and EVD-0056 split into EVD-0056 plus EVD-0099, producing 66 reviewed EVDs. All use `status: reviewed`, `intake_status: accepted` and `adjudication_status: reviewed`. No canonical claim-support or decision changes. See the [crosswalk](../DR-0002-source-crosswalk.md), [QA](../DR-0002-ingestion-QA.md), and [summary](../DR-0002-ingestion-summary.md).

| ID | Topic | Source | State |
| --- | --- | --- | --- |
| EVD-0034 | Survey distinguishes full execution provenance from its evidence-support projection | dr-0002-trace-survey | Reviewed / REV-0010 |
| EVD-0035 | Survey organizes tracing systems along six dimensions | dr-0002-trace-survey | Reviewed / REV-0010 |
| EVD-0036 | AgentTrace uses three telemetry surfaces | dr-0002-agenttrace | Reviewed / REV-0010 |
| EVD-0037 | AgentTrace operational and cognitive records use JSONL with OTel export | dr-0002-agenttrace | Reviewed / REV-0010 |
| EVD-0038 | PROV-AGENT extends W3C PROV for agentic workflow interactions | dr-0002-prov-agent | Reviewed / REV-0010 |
| EVD-0039 | Agent-Sentry combines provenance classification, argument allowlists and residual judging | dr-0002-agent-sentry | Reviewed / REV-0010 |
| EVD-0040 | Agent-Sentry reports inconsistent benign-acceptance percentages in its opening summary | dr-0002-agent-sentry | Reviewed / REV-0010 |
| EVD-0041 | PaperTrail represents claims and evidence in both answers and source documents | dr-0002-papertrail | Reviewed / REV-0010 |
| EVD-0042 | PaperTrail's reported trust reduction did not translate into changed reliance | dr-0002-papertrail | Reviewed / REV-0010 |
| EVD-0043 | F(AI)2R separates authoring and machine-readable audit passes | dr-0002-fai2r | Reviewed / REV-0010 |
| EVD-0044 | F(AI)2R reserves verification rungs for humans | dr-0002-fai2r | Reviewed / REV-0010 |
| EVD-0045 | FActScore measures supported atomic-fact precision | dr-0002-factscore-paper | Reviewed / REV-0010 |
| EVD-0046 | FActScore states its main evaluation domain is biographies and Wikipedia | dr-0002-factscore-paper | Reviewed / REV-0010 |
| EVD-0047 | FEVER separates supported, refuted and insufficient-information labels | dr-0002-fever | Reviewed / REV-0010 |
| EVD-0048 | FEVER's baseline accuracy differs when correct evidence is required | dr-0002-fever | Reviewed / REV-0010 |
| EVD-0049 | ARES evaluates three distinct RAG components with adapted judges | dr-0002-ares-paper | Reviewed / REV-0010 |
| EVD-0050 | ARES uses human annotations to correct model-based estimates | dr-0002-ares-paper | Reviewed / REV-0010 |
| EVD-0051 | RAGChecker diagnoses retrieval and generation separately | dr-0002-ragchecker-paper | Reviewed / REV-0010 |
| EVD-0052 | RAGChecker does not distinguish neutral from contradiction checking results | dr-0002-ragchecker-paper | Reviewed / REV-0010 |
| EVD-0053 | MemIR types raw evidence, retrieval cues and truth-bearing claims separately | dr-0002-memir | Reviewed / REV-0010 |
| EVD-0054 | MemIR leaves cross-claim reasoning dependent on the downstream model | dr-0002-memir | Reviewed / REV-0010 |
| EVD-0055 | SodaMem preserves source spans and multiple temporal axes | dr-0002-sodamem-paper | Reviewed / REV-0010 |
| EVD-0056 | SodaMem's reported 92.8% LongMemEval-S accuracy is the best of three runs | dr-0002-sodamem-paper | Reviewed / REV-0010 |
| EVD-0057 | SodaMem cost comparison is not a unified baseline rerun | dr-0002-sodamem-paper | Reviewed / REV-0010 |
| EVD-0058 | VeriGraph distinguishes structural reachability from semantic support | dr-0002-verigraph | Reviewed / REV-0010 |
| EVD-0059 | VeriGraph uses three evidence-expansion primitives | dr-0002-verigraph | Reviewed / REV-0010 |
| EVD-0060 | YesWorkflow extracts workflow structure from script annotations without an engine | dr-0002-yesworkflow | Reviewed / REV-0010 |
| EVD-0061 | PROV-DM defines an entity as a physical, digital, conceptual or other thing with fixed aspects | dr-0002-prov-dm | Reviewed / REV-0010 |
| EVD-0062 | PROV-O provides qualified relations for describing additional aspects of provenance relationships | dr-0002-prov-o | Reviewed / REV-0010 |
| EVD-0063 | PROV-CONSTRAINTS defines validation intended to ensure that a PROV instance represents a consistent history | dr-0002-prov-constraints | Reviewed / REV-0010 |
| EVD-0064 | PROV-JSON describes a compact JSON representation of PROV designed for efficient access to provenance information | dr-0002-prov-json | Reviewed / REV-0010 |
| EVD-0065 | PROV-JSONLD specifies a JSON-LD serialization of PROV with a mapping to Linked Data | dr-0002-prov-jsonld | Reviewed / REV-0010 |
| EVD-0066 | Web Annotation TextQuoteSelector identifies selected text using a required normalized exact quote and optional surrounding context | dr-0002-web-annotation | Reviewed / REV-0010 |
| EVD-0067 | Web Annotation TextPositionSelector represents text selections with an inclusive start and exclusive end position | dr-0002-web-annotation | Reviewed / REV-0010 |
| EVD-0068 | CiTO defines a citation relation for a citing entity disagreeing with statements, ideas or conclusions in a cited entity | dr-0002-cito | Reviewed / REV-0010 |
| EVD-0069 | Nanopublication guidelines separate assertion content, assertion provenance and publication information into named RDF graphs | dr-0002-nanopub | Reviewed / REV-0010 |
| EVD-0070 | The Trusty URI overview describes URIs containing a hash value for verifying the referenced resource | dr-0002-trustyuri | Reviewed / REV-0010 |
| EVD-0071 | The OpenTelemetry overview describes correlating traces, metrics and logs through shared context | dr-0002-opentelemetry | Reviewed / REV-0010 |
| EVD-0072 | OpenLineage distinguishes runtime RunEvents from design-time JobEvents and DatasetEvents that are not associated with a Run | dr-0002-openlineage | Reviewed / REV-0010 |
| EVD-0073 | RO-Crate describes research objects through a JSON-LD metadata document connecting data entities and contextual entities | dr-0002-ro-crate | Reviewed / REV-0010 |
| EVD-0074 | OPMW represents both workflow templates and workflow execution traces | dr-0002-opmw | Reviewed / REV-0010 |
| EVD-0075 | SWHID core identifiers bind software objects to cryptographic hashes with object-type-specific construction rules | dr-0002-swhid | Reviewed / REV-0010 |
| EVD-0076 | SWHID line qualifiers use one-based line numbers and inclusive line ranges within a content object | dr-0002-swhid | Reviewed / REV-0010 |
| EVD-0077 | MLflow Tracking organizes execution metadata and output artifacts around runs | dr-0002-mlflow-tracking | Reviewed / REV-0010 |
| EVD-0078 | MLflow dataset documentation distinguishes dataset name, digest, source, schema and profile metadata | dr-0002-mlflow-dataset | Reviewed / REV-0010 |
| EVD-0079 | in-toto Statement v1 binds attestations to subject artifacts matched by digest and identifies the predicate type | dr-0002-in-toto-statement | Reviewed / REV-0010 |
| EVD-0080 | in-toto Link v0.3 models one supply-chain step with product subjects and input materials | dr-0002-in-toto-link | Reviewed / REV-0010 |
| EVD-0081 | in-toto Test Result v0.1 models one test-suite invocation and can include results for multiple individual tests | dr-0002-in-toto-test | Reviewed / REV-0010 |
| EVD-0082 | in-toto Test Result requires both the run result and the configuration used for the test invocation | dr-0002-in-toto-test | Reviewed / REV-0010 |
| EVD-0083 | SLSA provenance separates buildDefinition inputs from runDetails for the particular build execution | dr-0002-slsa | Reviewed / REV-0010 |
| EVD-0084 | The Python PROV library documents import/export support for PROV-O, PROV-XML, PROV-JSON and PROV-JSONLD | dr-0002-python-prov | Reviewed / REV-0010 |
| EVD-0085 | The acquired GenAI span convention recommends covering a logical operation including all automatic retries within one span | dr-0002-otel-genai | Reviewed / REV-0010 |
| EVD-0086 | The acquired GenAI inference-span convention marks input-message content as an opt-in attribute | dr-0002-otel-genai | Reviewed / REV-0010 |
| EVD-0087 | Flowcept documents mapping PROV-AGENT provenance into Workflow, Task and Blob/Object record types | dr-0002-flowcept | Reviewed / REV-0010 |
| EVD-0088 | ECP represents report claims with typed fields including claim type, subject, relation, object and required evidence | dr-0002-ecp | Reviewed / REV-0010 |
| EVD-0089 | ECP explicitly limits its evidence to small deterministic curated ontology-driven pilots rather than arbitrary natural-language truth validation | dr-0002-ecp | Reviewed / REV-0010 |
| EVD-0090 | FActScore implementation applies a gamma-dependent fact-count penalty to supported-fact precision when gamma is enabled | dr-0002-factscore-repo | Reviewed / REV-0010 |
| EVD-0091 | Ragas SingleTurnSample represents retrieved contexts separately from reference contexts and generated response separately from reference answer | dr-0002-ragas | Reviewed / REV-0010 |
| EVD-0092 | The ARES scoring setup documents a human-annotated validation set of at least 50 examples, with several hundred preferred | dr-0002-ares-repo | Reviewed / REV-0010 |
| EVD-0093 | RAGChecker exposes separate claim-extractor and checker configuration and selects an NLI, AlignScore or LLM checker in its constructor | dr-0002-ragchecker-repo | Reviewed / REV-0010 |
| EVD-0094 | SodaMem source-span storage includes turn identity, character offsets, text hash and alignment-method/confidence fields | dr-0002-sodamem-repo | Reviewed / REV-0010 |
| EVD-0095 | Graphiti EntityEdge stores source episode references alongside validity and invalidation timestamps | dr-0002-graphiti | Reviewed / REV-0010 |
| EVD-0096 | The acquired ro-crate-py implementation defaults metadata to RO-Crate 1.2 and enumerates supported 1.0, 1.1 and 1.2 variants | dr-0002-ro-crate-py | Reviewed / REV-0010 |
| EVD-0097 | CWLProv separates execution-resource packaging, Research Object relationships and W3C PROV execution provenance into three profile parts | dr-0002-cwlprov | Reviewed / REV-0010 |
| EVD-0098 | The CWLProv BagIt profile requires payload checksums in every manifest and does not permit consumers to assume content-derived filenames | dr-0002-cwlprov | Reviewed / REV-0010 |
| EVD-0099 | SodaMem evaluates its store-of-record answers with the same Flash model used as reader | dr-0002-sodamem-paper | Reviewed / REV-0010 |

## EXP-0009 follow-up reviewed evidence

Issue #24 processes the highest-value omitted or unprogressed studies found by EXP-0009. These EVDs are reviewed as source-bounded evidence but have **not** been promoted into claim-support edges merely by being ingested.

| ID | Topic | Source | State |
| --- | --- | --- | --- |
| EVD-0100 | No statistically distinguishable average revenue/profit gain | Otis entrepreneurial field experiment | Reviewed / Issue #24 |
| EVD-0101 | Entrepreneur effects differ sharply by baseline business performance | Otis entrepreneurial field experiment | Reviewed / Issue #24 |
| EVD-0102 | Advice selection and implementation help explain heterogeneous outcomes | Otis entrepreneurial field experiment | Reviewed / Issue #24 |
| EVD-0103 | Copilot users spent about two fewer hours per week on email | Dillon multi-firm field experiment | Reviewed / Issue #24 |
| EVD-0104 | Local time savings did not produce a detected broad task reorganization | Dillon multi-firm field experiment | Reviewed / Issue #24 |
| EVD-0105 | Pooled developer trials report higher completed-task output | Cui three-company field experiments | Reviewed / Issue #24 |
| EVD-0106 | Adoption and measured gains were larger for less-experienced developers | Cui three-company field experiments | Reviewed / Issue #24 |
| EVD-0107 | AI highlighting reduced legal-task completion time without detected quality loss | Nielsen legal-work experiment | Reviewed / Issue #24 |
| EVD-0108 | AI summaries alone produced no reported performance change | Nielsen legal-work experiment | Reviewed / Issue #24 |
| EVD-0109 | Summary plus highlighting was less efficient than highlighting alone | Nielsen legal-work experiment | Reviewed / Issue #24 |
| EVD-0110 | GPT Base and GPT Tutor substantially improved assisted math practice | Bastani mathematics field experiment | Reviewed / Issue #24 |
| EVD-0111 | Unrestricted GPT Base reduced later unassisted exam performance | Bastani mathematics field experiment | Reviewed / Issue #24 |
| EVD-0112 | Teacher-designed tutor guardrails largely removed the later exam penalty | Bastani mathematics field experiment | Reviewed / Issue #24 |
| EVD-0113 | GPT-4 story ideas improved evaluated individual creative output | Doshi & Hauser creativity experiment | Reviewed / Issue #24 |
| EVD-0114 | AI-assisted stories became more similar to one another | Doshi & Hauser creativity experiment | Reviewed / Issue #24 |
| EVD-0115 | Just-in-time AI feedback increased conversational empathy | Sharma et al. HAILEY trial | Reviewed / Issue #24 |
| EVD-0116 | Empathy gain was larger for supporters reporting difficulty | Sharma et al. HAILEY trial | Reviewed / Issue #24 |
| EVD-0117 | Human-AI augmentation did not imply human-AI synergy | Vaccaro et al. meta-analysis | Reviewed / Issue #24 |
| EVD-0118 | Human-AI synergy varied materially by task type | Vaccaro et al. meta-analysis | Reviewed / Issue #24 |
| EVD-0119 | Relative standalone capability strongly moderated synergy | Vaccaro et al. meta-analysis | Reviewed / Issue #24 |
| EVD-0120 | ChatGPT cut professional-writing time while raising rated quality | Noy & Zhang writing experiment | Reviewed / Issue #24 |
| EVD-0121 | Lower initial performers received larger writing-quality gains | Noy & Zhang writing experiment | Reviewed / Issue #24 |
| EVD-0122 | Copilot-exposed OSS projects showed higher development activity and more PR rework | Xu et al. Microsoft OSS quasi-experiment | Reviewed / REV-0021 |
| EVD-0123 | Copilot exposure coincided with different development/review shifts across contributor strata | Xu et al. Microsoft OSS quasi-experiment | Reviewed / REV-0021 |
| EVD-0124 | One human-in-the-loop label contained three different collaboration modes | Randazzo et al. BCG field study | Reviewed / REV-0025 |

## Previously adjudicated intake context

DR-0001 is now doing what the project wanted: changing the operating model rather than merely making the bibliography look expensive.

The first two post-DR ingestion batches now support several concrete corrections:

- **VERIFY:** objective checks are only as trustworthy as the oracle/specification they cover (`EVD-0019`); AI critics are fallible detectors with self-bias, pairing, calibration, and stochastic-reliability problems (`EVD-0027`, `EVD-0028`, `EVD-0031`, `EVD-0032`, `EVD-0033`); uncertainty can be routed rather than forced into a verdict (`EVD-0030`). `DEC-0003` is now accepted and the workflow has been rewritten around validity, complementary coverage, and escalation.
- **CHOOSE/COLLABORATE:** human+AI interaction is one allocation strategy, not an automatic optimum (`EVD-0020`, `EVD-0021`). `DEC-0004` is accepted.
- **GROUND:** modern reasoning/agent systems can be actively misled by plausible context noise (`EVD-0024`, `EVD-0025`).
- **COMPOUND:** long-running work needs artifact integrity and memory invalidation, not merely accumulated history (`EVD-0023`, `EVD-0026`).
- **ADVERSARIAL REVIEW:** debate can help when competing agents expose evidence the judge lacks (`EVD-0029`), while broader MAD evidence warns that adding agents is not intrinsically useful (`EVD-0022`). Both facts belong in the model.

The next ingestion pass should focus on productivity/allocation and cognition: *Shifting Work Patterns*, technical-debt/maintenance burden, calibration, cross-task belief spillover, cognitive forcing, and persuasion-vs-truth-tracking.

The older-source backlog still includes useful granular extraction from METR, *The Cybernetic Teammate*, Work Trend Index, Enterprise AI Playbook, and the empirical references behind *Tools for Thought*.

The full AI Fluency framework remains a source gap: the current Project Source is only a one-slide summary, so we should not pretend we have reviewed the underlying framework evidence yet.