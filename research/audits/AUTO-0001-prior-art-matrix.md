# AUTO-0001 — autonomous research-engine prior-art matrix

Status: **working comparison / no dependency selected**  
Tracks: Issue #61  
Date: 2026-09-07

This matrix is intentionally implementation-oriented. It asks what each system actually preserves, how it terminates, and which parts are useful for an autonomous **provenance-preserving** research engine.

The comparison is not a leaderboard. Different systems optimize for different outputs.

| System | Pipeline / architecture | Durable state | Search / retrieval | Evidence / citation model | Concurrency | Human gate | Failure / retry semantics | Observability / cost | Evaluation | Borrow | Reject / adapt | License / reuse note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **PaperQA2** (`Future-House/paper-qa`) | Scientific search/RAG with document ingestion, evidence gathering/ranking, answer generation | Persistent document/index objects; document/chunk separation; content hashes/manifests | Scientific metadata/search providers, document ingestion, chunk retrieval/ranking | `Doc` / `DocDetails` -> `Text` -> question-specific context; DOI/metadata handling; retraction support | Async/provider-level concurrency | Not central to core answer loop | Explicit provider errors/retries; fallback paths; answering can continue under truncation/time constraints | LLM/result accounting and reusable indexes | Scientific QA/evidence-oriented testing | Source resolver; provider assertions; content hashes; retraction checks; doc/representation distinction | Do not equate citation metadata with evidence validity; do not flatten provider disagreement | Apache-2.0 |
| **GPT Researcher** (`assafelovic/gpt-researcher`) | Planner -> query generation -> search/retrieval -> recursive/deep research -> publisher | Research context, sources, learnings, visited URLs; report-oriented memory | Multiple retrievers; web/local/MCP; recursive breadth/depth | Learnings/sources linked to URLs; strong report citation focus | Parallel queries and recursive branches | Optional user interaction depending mode | Search/provider exceptions often tolerated; context trimmed; recursion/limits bound work | Progress callbacks, tracing, cost/model config | Report quality / research workflow tests | Planner/executor/publisher split; modular retrievers; deepening from prior findings; progress events | Do not let flattened learnings become canonical evidence; branch count != independence | Apache-2.0 |
| **STORM / Co-STORM** (`stanford-oval/storm`) | Perspective discovery -> conversational question asking -> knowledge curation -> outline -> article | Dialogue histories, information table, conceptual structure / mind map | Retriever interface; query generation per question/perspective | Search results and snippets feed grounded answers; final citations support article | Parallel persona conversations | Co-STORM supports human participation; STORM mostly autonomous | Empty/no-result paths handled; conversation has max turns | Logging/callbacks | Article/research quality in STORM papers | Perspective discovery before structure lock-in; follow-up questions grounded in new information | Simulated personas are not independent experts; outline is not evidence ontology | MIT |
| **Open Deep Research** (`langchain-ai/open_deep_research`) | Clarify -> research brief -> supervisor -> parallel researchers -> compression -> report | Typed LangGraph state: brief, supervisor/researcher messages, raw notes, compressed notes, report, iteration counters | Search tools, native web search, MCP | Research results compressed into notes before final report | Supervisor can launch concurrent research units | Clarification optional; no mandatory adjudication gate | Iteration exhaustion/no-tool-call/explicit completion can converge; error paths may end research; compression/report retries on token limits | Configurable model roles; raw notes retained; token-limit handling | Deep-research benchmark integration | Typed graph state; role-specific models; supervisor/researcher subgraphs; raw+compressed separation | Do not collapse different stop reasons into one “done”; preserve dependency links through compression | MIT |
| **Deep Research From Scratch** (`langchain-ai/deep_research_from_scratch`) | Small pedagogical scope -> brief -> supervisor/researchers -> report graph | Explicit typed state rather than one chat history | Tool-driven web research | Raw/processed notes | Parallel sub-research | Clarification / routing examples | Bounded loops/retries | Graph visibility/configuration | Teaching/reference implementation | Minimal typed-state reference; useful baseline against bespoke machinery | State remains too note/report-oriented for evidence/claim provenance | Verify exact repo license before code reuse; pattern is simple enough to reimplement |
| **OpenDeepResearcher** (`mshumer/OpenDeepResearcher`) | Generate queries -> parallel search/fetch -> extract learnings -> ask if more research needed -> repeat -> report | Accumulated context / visited results | Web search/fetch | Extracted learnings + URLs | Parallel fetch/search | Model decides whether enough research has been done | Hard iteration cap; simple continue/stop loop | Lightweight | Minimal reference | Tiny understandable recursive baseline; URL dedupe | “model says enough” is not sufficient completion semantics; URLs are not source identities | MIT observed in earlier pass |
| **A-RAG** (`Ayanami0730/arag`) | ReAct agent over hierarchical retrieval tools | Agent context tracks read chunk IDs, search history, retrieval logs, tokens; trajectory preserved in result | Keyword search, semantic search, exact chunk read | Retrieved chunks/tools; answer downstream | Tool calls can iterate; batch runner supports worker concurrency | None central | Max loops/token budget force final answer; tool errors recorded | Explicit retrieval tokens, total cost, trajectory, loops | RAG benchmarks | Hierarchical retrieval; prevent redundant reads; exact tool trajectory/cost | Never force epistemic completion from resource exhaustion | MIT |
| **FS-Researcher** (`Ignoramus0817/FS-Researcher`) | Stage 1 filesystem knowledge-base build -> Stage 2 section-by-section report | Filesystem workspace: index, TODOs, logs, raw source archive, evidence notes, outline, report | Parallel search/read rounds; source archiving | Evidence notes cite archived source files; report rethreads citations to raw source archives | Explicit fan-out guidance; minimal Python tool loop | Self-check gates; otherwise autonomous | Spec says do not force completion on budget; minimal runner's final-round instruction pressures completion; tool errors returned to model | Round logs and filesystem state | Checklist-driven self-evaluation | **Filesystem as durable external memory; KB as deliverable; report as separate downstream stage; supersession markers** | Do not use source-count floors as adequacy proof; loose reliability scalar; Markdown as semantic authority; title-slug identity; final-round pressure | No root `LICENSE` observed in inspected tree; pattern-only until clarified |
| **OpenScholar** (`AkariAsai/OpenScholar`) | Scientific retrieval -> reranking -> optional self-feedback / additional retrieval -> grounded generation | Retrieval contexts/results and model outputs; literature-oriented pipeline | Large scholarly retriever; reranker; Semantic Scholar; optional web; abstracts | Passage/paper grounded citations; post-hoc attribution options | Retrieval pipeline / batch execution | None central | Normal inference failure handling; configurable feedback loop | Configurable top_n/models | ScholarQABench + expert eval | Scholarly retrieval/reranking; `max_per_paper` source-diversity cap; feedback retrieval | Diversity cap is context allocation, not truth weighting; citation count is not quality truth | Apache-2.0 |
| **ScholarQABench** (`AkariAsai/ScholarQABench`) | Evaluation suite, not research engine | Frozen tasks/rubrics/system outputs | N/A | Citation correctness + rubrics + answer correctness | Batch evaluation | Human/expert-created reference material | Evaluator-specific | Separate scripts/configs | Correctness, citations, coverage, relevance, organization | Separate evaluation dimensions; reference configs | Do not optimize whole engine to one judge/benchmark | Data has separate licensing terms; inspect constituent licenses before reuse |
| **DeepResearch Bench** (`Ayanami0730/deep_research_bench`) | Report benchmark / evaluator | Raw reports + evaluation outputs | N/A | FACT extracts statement-URL pairs and verifies support | Batch | Expert task creation / human-annotated subsets | Evaluation failures distinct from generation | Model/evaluator version + result files | RACE + FACT | Statement-source support checking; evaluator migration receipts | Final-report quality is downstream; LLM judge isn't research provenance | Inspect repository license before implementation reuse |
| **DeepResearch Bench II** (`imlrz/DeepResearch-Bench-II`) | Fine-grained report evaluation against expert-derived rubrics | Tasks/rubrics, reports, per-rubric scores/evidence, usage | N/A | Atomic/content-bearing rubrics; evidence sentences from report | Batch chunks/workers | Expert reports + manual/expert rubric refinement | Batch evaluation / retries configurable | Per-batch/file/model token usage; evaluator version migration preserved | Information recall, analysis, presentation | Atomic evaluation criteria; evaluator/version receipts; report dimensions separated | Rubric satisfaction cannot substitute for source/evidence/claim correctness | Dataset/task licenses are per-source; inspect code/data licenses separately |
| **Agent Laboratory** (`SamuelSchmidgall/AgentLaboratory`) | Literature review -> experimentation -> report writing using specialized agents | Checkpoint saves (`state_saves`); phase-oriented progress | arXiv/Hugging Face/tools | Literature summaries / experiment/report artifacts | Multiple agents / phase collaboration | Co-pilot mode; user notes/resource constraints | Resume from checkpoints after failures | Configurable models/resources | Research workflow experiments | Phase boundaries; resumability; user-provided constraints; end-to-end research shape | Opaque checkpoint blobs are weaker than per-object ledger state; many agents != independent evidence | MIT |
| **AI Scientist v2** (`SakanaAI/AI-Scientist-v2`) | Ideation -> agentic tree search experiments -> plots/writeup/citations -> review | Durable experiment tree/journal nodes with parents/children, code, results, failures, metrics, pruning/debug history | Semantic Scholar used for literature/novelty/citations | Experiment outputs feed paper/citation stages | Parallel tree exploration/workers | Mostly autonomous; user config/idea seed | Failed/debug branches retained; search tree prunes/selects | Token tracker, logs, tree visualization | Experiment metrics + generated-paper review | Experiment-tree provenance; preserve failed/pruned branches; explicit selection reasons | Generated-code autonomy needs sandboxing; custom-license code should not be imported casually | Custom Responsible-AI-derived source license; pattern-only unless reuse separately reviewed |
| **LangGraph** (`langchain-ai/langgraph`) | General state-graph orchestration substrate | Checkpoints/state snapshots; typed state; interrupt/resume; durability/retry policies | Tool-agnostic | Tool/model state only; research semantics are application-owned | Graph/task concurrency | Interrupts can support human gates | Runtime retry/durability/checkpoint semantics | Runtime/graph observability integrations | Framework tests/conformance | Lightweight typed graph; pause/resume; checkpointing | Do not let framework state become the research ontology/ledger | MIT |
| **Temporal Python SDK** (`temporalio/sdk-python`) | Durable workflow engine; deterministic workflows coordinate non-deterministic activities | Persisted event history / replay; long-lived workflows; resumable HITL | Tool-agnostic; I/O runs as activities | Application-owned | Worker/task concurrency | Long-lived human waits/signals possible | Strong retries/timeouts/idempotency primitives; workflow vs activity semantics | Production execution history/tracing | Workflow/runtime testing | Deterministic control vs external effects; crash recovery; durable activity receipts | Generic retry-until-success can be wrong for epistemically meaningful repeat attempts; operationally heavier | MIT |

---

## Cross-system synthesis

The strongest combined architecture is not “copy the best agent.” The useful mechanisms live in different systems:

```text
FS-Researcher
  -> clear durable workspace and product artifact flow

PaperQA2
  -> scholarly source identity / metadata / representation handling

STORM
  -> perspective / information-objective discovery before outline lock-in

A-RAG + OpenScholar
  -> adaptive retrieval granularity + source-diverse context allocation

Open Deep Research / LangGraph
  -> typed agent state and pause/resume graph execution

Temporal
  -> durable workflow/activity boundary and crash recovery

AI Scientist v2
  -> retained experiment branches / failures / selection history

DRB II + ScholarQABench
  -> decomposed downstream evaluation

ai-work-autopsy
  -> atomic evidence, claim/counterevidence edges, retained decisions/reviews/failures, explicit epistemic caveats
```

The proposed engine should **merge these principles into project-owned semantics**, not inherit any one repo's ontology or control loop.

---

## What appears genuinely stronger in our emerging design

Several existing systems have clearer product surfaces than `ai-work-autopsy`: one command, a workspace, a report, progress logs, often a UI.

The project currently has stronger semantics in a different layer:

- source artifact != evidence;
- evidence != claim;
- claim support != truth;
- review run != independent evidence;
- failed run != null result;
- counterevidence is retained even when synthesis proceeds;
- decisions/supersession remain part of history;
- report prose is downstream of claims rather than the research database itself.

The product opportunity is to **combine their execution clarity with our provenance discipline**.

---

## Matrix-driven prototype requirements

A V0 implementation should not be accepted merely because it can generate a good report. It must demonstrate:

1. A user can see a coherent workspace and final report without understanding the internal schema.
2. Every substantive report span can navigate backward to claim -> reviewed evidence -> source representation.
3. Search/read/model attempts have execution receipts.
4. Failed search branches remain distinguishable from successful null findings.
5. Context assembly records what evidence a model actually saw.
6. Budget/iteration exhaustion cannot become `complete`.
7. Source/provider/version conflicts remain inspectable when material.
8. One upstream evidence change can mark only the correct downstream claims/report spans stale.
9. The run can resume after an injected failure without overwriting the failed attempt.
10. A material unresolved claim can pause for a human decision and then resume.

These are the benchmarkable requirements that should drive substrate selection.
