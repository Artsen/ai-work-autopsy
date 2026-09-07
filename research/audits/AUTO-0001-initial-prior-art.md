# AUTO-0001 — initial autonomous research-engine prior-art audit

Status: **initial reconnaissance / not an architecture decision**  
Tracks: Issue #61  
Date: 2026-09-07

## Why this exists

`ai-work-autopsy` has now demonstrated a mostly autonomous research loop in practice, but the orchestration is still split between repository machinery, ChatGPT reasoning, a small API harness, occasional user-executed commands, and human approval at important boundaries.

Before turning that accidental workflow into a product architecture, inspect existing research systems and steal the good ideas **at the level of patterns**. If implementation code is later copied or adapted, record the exact upstream path/version and comply with its license.

The current project has one unusual requirement that should remain central during prior-art review: **the final report is not the system of record**. Sources, evidence, claims, reviews, experiments, failures, and decisions remain inspectable objects below the report. Many research agents optimize for a good final answer; AUTO-0001 should test which ideas survive when provenance and revision are first-class.

## Initial comparison

| Project | Core architecture | State / evidence behavior | Useful ideas to borrow | Things not to copy blindly | License / reuse note |
| --- | --- | --- | --- | --- | --- |
| `Future-House/paper-qa` (PaperQA2) | Agentic scientific RAG: search papers -> gather/rank evidence -> generate answer; tools can be called iteratively | Builds reusable indexes and manifest-backed document state; metadata-aware retrieval; chunk summaries are scored/re-ranked; source metadata gathered redundantly from scholarly services | Scientific-paper ingestion as a subsystem; metadata normalization; redundant metadata providers; retraction/quality checks; persistent indexes; explicit evidence-gathering phase before answer generation; configurable source limits; central cost/rate handling | Do not collapse atomic evidence into transient RAG context; citation quality is not the same as claim-level adjudication; a strong answer pipeline is not automatically a revision/provenance model | Apache-2.0 per repository README/license |
| `assafelovic/gpt-researcher` | Planner generates research questions, execution agents gather information, publisher aggregates; optional recursive/deep tree; parallel work | Maintains research context/memory, source tracking, web/local-document retrieval, MCP sources, tracing/observability | Planner/executor/publisher separation; parallel branches for distinct questions; recursive breadth/depth knobs; hybrid web + MCP retrieval; end-to-end trace events; configurable retriever/model backends; report generation as a separate stage | Avoid treating planner questions as sufficient coverage proof; parallel workers can duplicate evidence or create correlated confidence; final publisher should not be allowed to silently promote summaries into claims | Apache-2.0 |
| `stanford-oval/storm` / Co-STORM | Pre-writing research -> outline -> article; perspective-guided question asking; simulated expert conversations; Co-STORM adds moderator/human discourse | Curates external sources before drafting; maintains a dynamic conceptual mind map in Co-STORM | Perspective discovery **before** outline lock-in; follow-up questions grounded in newly found information; explicit pre-writing curation stage; dynamic topic map as a navigation aid; modular retriever interface | A hierarchical outline/mind-map is editorial organization, not evidence ontology; simulated experts are not independent evidence; article-generation success should not become research-validity success | MIT |
| `langchain-ai/open_deep_research` | Configurable research agent with separate summarization, research, compression, and final-report models; search APIs / MCP; current version evolved from plan-and-execute and supervisor/researcher variants | Research is compressed before final writing; configuration is explicit; benchmark/evaluation harness records cost/tokens/model configurations | Separate model roles by task; provider-agnostic configuration; explicit compression stage; MCP/search abstraction; benchmark the system under frozen configurations; preserve legacy architectures as comparative graveyard | Archived repository; Deep Research Bench evaluates final reports and uses LLM judging, so it cannot be our only quality target; compression can erase provenance unless every synthesized fact keeps source links | MIT |
| `langchain-ai/deep_research_from_scratch` | Explicit scoping graph -> research brief -> supervisor/researchers -> final report | Typed graph state contains `research_brief`, supervisor messages, raw notes, processed notes, final report; structured outputs decide clarification/routing | **Typed workflow state instead of chat history as authority**; separate raw notes from processed notes; deterministic structured routing; clarification/scoping as a first-class phase; supervisor subgraph; explicit state schemas | Their state remains report-oriented and note-oriented; our evidence/claim/review states need stronger semantics than `raw_notes`/`notes`; model-produced structured output is still fallible input, not a deterministic fact | MIT repository license |
| `mshumer/OpenDeepResearcher` | Small iterative loop: generate queries -> parallel search/fetch -> relevance filter/extract -> ask whether more research is needed -> repeat -> final report | Deduplicates links each round and tracks accumulated context until an LLM says stop or iteration cap is reached | Very small reference architecture; async search/fetch; deduplication; explicit continuation/termination decision after each round; hard maximum iteration cap | `model says enough research` is too weak as our stop rule; accumulated context is not an evidence ledger; no claim/evidence boundary; simple link dedupe does not handle source-family/revision identity | MIT |

## Early architectural conclusions

### 1. The product should have a typed research state machine, not a giant autonomous chat

The strongest reusable pattern is visible most clearly in LangChain's from-scratch implementation: scoping, research brief, supervisor state, raw notes, processed notes, and final output are explicit fields rather than implicit conversational memory.

For this project, the state needs to go further. A candidate minimum model is:

```text
ResearchRun
  question / scope / constraints
  research_plan
  discovery_branches[]
  source_candidates[]
  source_objects[]
  evidence_candidates[]
  reviewed_evidence[]
  synthesis_candidates[]
  claims[]
  counterevidence[]
  reviews[]
  experiments[]
  decisions[]
  cost_events[]
  publication_artifacts[]
  unresolved_items[]
```

Every transition should be an event with provenance. Conversation may help operate the system, but conversation should not *be* the state database.

### 2. Search, evidence, claims, and writing need hard boundaries

PaperQA2 and STORM both reinforce the value of a pre-writing curation phase. GPT Researcher likewise separates planning/execution from publication.

AUTO-0001 should preserve a stricter version:

```text
scope
  -> discover
  -> acquire / verify source identity
  -> extract atomic evidence
  -> review evidence
  -> synthesize claim pressure
  -> adjudicate claims
  -> challenge at a proportional gate
  -> write / publish
```

This is an execution pipeline, **not** a new theory of AI work. It describes what the research engine does.

A publisher should never receive only flattened summaries if the system expects later claim auditing. It should receive stable references to reviewed evidence plus an explicitly labeled interpretation layer.

### 3. Parallelism should branch by information goal, not by reviewer count

GPT Researcher, STORM, and supervisor/researcher architectures all exploit parallel work. The useful unit for us is not `spawn N researchers`.

A branch should have a distinct information objective such as:

- direct positive evidence;
- null/negative evidence;
- heterogeneous populations;
- later unaided outcomes;
- organization-level outcomes;
- primary-source verification of candidate studies;
- prior-art search for an architectural mechanism.

Branches can merge mechanically at the candidate-source layer. They should not vote on truth.

### 4. Termination needs multiple stop reasons

The simple OpenDeepResearcher loop asks the model whether more searching is required. We need a typed decision instead.

Candidate stop reasons:

```text
sufficient_for_current_scope
scope_requires_human_choice
material_counterevidence_unresolved
primary_source_unavailable
budget_exhausted
search_saturation
validity_failure
execution_error
research_gap_recorded
superseded_by_new_question
```

`budget_exhausted` or `validity_failure` must not be serialized as `research complete`.

### 5. The system should distinguish cheap continuous controls from expensive synthesis gates

The current repo already learned this experimentally.

Cheap defaults:

- schema validation;
- IDs and referential integrity;
- source dedupe / source-family resolution;
- canonical URL/DOI normalization;
- checksum/version receipts where possible;
- duplicate evidence detection;
- claim-support link checks;
- run/config/model/tool receipts;
- token/cost/time capture;
- deterministic assembly of publication artifacts.

Expensive gates:

- framework-blind or ontology-blind reclustering;
- neutral external rediscovery;
- adversarial claim-boundary review;
- zero-context reader review;
- manual primary-source adjudication when automatic extraction is ambiguous.

The engine should trigger expensive gates because a synthesis boundary is reached or a risk condition fires, not because the pipeline has `review_step_7` hardcoded.

### 6. Model and tool configuration must be routable

Open Deep Research and PaperQA2 both treat models/retrievers as configuration. GPT Researcher adds MCP and broad retriever support.

Our model registry should describe capabilities/constraints rather than hardwire names into workflow logic:

```text
role: discovery | extraction | critic | synthesis | reader | formatter
requires_tools: true/false
requires_structured_output: true/false
reasoning_profile
context_requirement
cost_policy
independence_class
allowed_source_access
store_policy
retry_policy
```

A different model call is a different execution configuration, not automatically a different epistemic source.

### 7. Evaluation must target the ledger, not only the report

Open Deep Research has a useful frozen evaluation setup with model/config/cost receipts, but final-report leaderboard metrics are insufficient for this project.

Prototype evaluation should include at least:

- source recall against a frozen target set;
- primary-source precision;
- duplicate/source-family resolution quality;
- atomic evidence extraction accuracy;
- evidence-to-claim support classification;
- counterevidence retention;
- unsupported claim creation rate;
- scope/causality inflation rate;
- citation/source identity correctness;
- failed-run preservation;
- reproducibility of deterministic artifacts;
- marginal catch / false-positive / adjudication burden at review gates;
- final reader usefulness only **after** the above.

## What our system already has that many research agents do not

Do not throw these away just because another repo has a prettier graph:

- atomic EVD records separate from sources;
- claim records with explicit caveats and `does_not_show` boundaries;
- retained decisions and dead frameworks;
- invalid/failed review runs preserved rather than overwritten;
- blind/informed provenance distinctions without pretending they imply independence;
- exact run/config/prompt hashes for controlled model calls;
- claim-index and ledger integrity checks;
- framework-blind selection stress testing;
- method-cost accounting that can classify self-induced methodology defects;
- a manuscript layer downstream of claims rather than the only durable output.

That is likely the product's differentiator if it becomes a tool: **research as an inspectable, revisable state machine rather than a one-shot report generator.**

## Smallest autonomous prototype worth building

Do not start with the entire book pipeline.

### Input

One neutral research question plus optional scope constraints.

### Autonomous loop

1. **Scope**
   - normalize the question;
   - ask for human clarification only if a structured ambiguity rule fires;
   - freeze a research brief.
2. **Discover**
   - generate complementary search branches;
   - run web/scholarly search concurrently;
   - dedupe by DOI/URL/title/source family;
   - preserve every candidate and search receipt.
3. **Verify sources**
   - prefer primary sources;
   - resolve metadata from multiple providers when available;
   - classify candidate / verified / inaccessible / duplicate / superseded.
4. **Extract evidence**
   - create atomic candidate EVDs from verified sources;
   - attach exact locators where obtainable;
   - record what the evidence directly establishes and what it does not establish.
5. **Review**
   - deterministic structural checks continuously;
   - one configured critic checks atomicity, scope, causal language, missing caveats, and source mismatch;
   - disputed EVDs become `needs_adjudication`, not silently repaired.
6. **Synthesize**
   - cluster evidence bottom-up;
   - produce candidate claims with positive support and retained counterevidence;
   - claims remain candidate until the support gate passes.
7. **Challenge**
   - trigger one expensive neutral/blind gate only if the run proposes a material synthesis rather than a simple answer;
   - preserve invalid/failed attempts.
8. **Publish**
   - generate a short reader-facing synthesis from accepted claims;
   - include ordinary citations plus stable links into the underlying run ledger.
9. **Stop**
   - emit an explicit completion/hold reason and unresolved-items list.

### Human gate

For the first prototype, keep exactly one mandatory human gate: **claim adjudication when a material criticism remains unresolved after primary-source review**.

Everything else should attempt autonomous execution first and escalate only on a typed condition.

## What to investigate next

This note is intentionally incomplete. Next prior-art passes should inspect:

- actual PaperQA2 agent/search/index classes, especially manifest/version behavior and metadata clients;
- GPT Researcher's agent state, deep-research recursive controller, source tracking, and trace/cost instrumentation;
- STORM perspective discovery and knowledge curation implementation, not only article generation;
- Open Deep Research supervisor/researcher graph and compression semantics;
- durable execution/checkpointing patterns from LangGraph or another orchestrator;
- scholarly identity infrastructure: OpenAlex, Crossref, Semantic Scholar, Unpaywall, ORCID, Retraction Watch/Crossref retraction metadata where available;
- existing research-agent benchmarks and citation/claim-evaluation suites;
- license compatibility before any implementation-level reuse.

Do not select a framework or implementation substrate until this comparison is broader and we can name the unmet requirement each dependency solves.
