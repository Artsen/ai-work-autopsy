# AUTO-0001 — prior-art adaptation register

Status: **design provenance / no implementation dependency selected**  
Tracks: Issue #61  
Date: 2026-09-07

## Purpose

This register makes the borrowing rule explicit:

> Inspect how strong systems are actually implemented, identify the underlying principle, then write a project-specific implementation that preserves the useful principle while fitting `ai-work-autopsy`'s stronger provenance and revision requirements.

This is **not** a code-copy ledger. No upstream implementation code is reproduced here. If future implementation work copies, translates, or substantially adapts upstream code rather than merely borrowing an idea, create a separate reuse record containing the exact repository, commit, path, license, copied/adapted scope, notices required, and local files affected.

The useful unit here is:

```text
upstream mechanism
  -> underlying principle
  -> project-specific adaptation
  -> intentional divergence
  -> provenance / reliability gain
```

---

## 1. FS-Researcher — filesystem as durable external research memory

Repository: `Ignoramus0817/FS-Researcher`  
Inspected paths:

- `skill/stage1_kb_build.md`
- `skill/stage2_report_writing.md`
- `main.py`
- `agent.py`

License status observed during this pass: **no root `LICENSE` file was present in the inspected repository tree**. Treat as pattern-only unless licensing is clarified.

### What the implementation actually does

FS-Researcher is not merely a two-prompt report generator. Its strongest design move is that the deliverable of Stage 1 is a **filesystem knowledge base**, not an answer.

The Stage 1 convention requires:

- a persistent `index.md` containing deconstruction, target hierarchy, and TODO state;
- a `kb_log.md` with per-round execution/self-check history;
- raw archived webpages under `knowledge_base/sources/`;
- evidence notes under a problem-driven hierarchy;
- explicit supersession rather than silently deleting a wrong note;
- repeated search/read rounds until a completion checklist passes.

Stage 2 then treats that filesystem as the input to a report-writing phase. It creates a report outline, writes one top-level section per round, and requires report citations to thread back to archived source files rather than citing intermediate evidence notes.

The minimal Python implementation mirrors this separation with two agents and a shared workspace. `ToolExecutor._execute_read_webpage()` archives full page content to `knowledge_base/sources/`; later agents read/write the workspace with filesystem tools.

### Important code/spec tension

The design documents say not to force completion merely because a round budget is exhausted. The minimal runner's final Stage 1 round, however, appends an instruction equivalent to “this is the final round; do not add new todos; finish all existing ones.” That can pressure the model toward budget-shaped completeness even when material gaps remain.

There is also a provenance difference between the documented source-file schema and the minimal archive code: the Stage 1 spec describes `fetched_at` metadata, while the minimal `agent.py` archive front matter records URL and title but not an observed fetch timestamp. The code also derives a filename primarily from page title and avoids rewriting an existing archive path, which is readable but weaker than content-addressed/version-aware representation identity.

These are useful examples of why the project should preserve the **principle** while writing a stricter implementation.

### Principle to adopt

**Research should externalize intermediate state into durable, human-inspectable artifacts so long runs do not depend on one model context window.**

### Project-specific adaptation

Use a filesystem workspace as a **projection over typed research state**, not as the only source of truth.

The engine should still produce an inspectable run directory, but source/evidence/claim identity should be owned by typed records with stable IDs and provenance edges. Human-readable Markdown files become durable views that can be regenerated and checked for staleness.

A source archive should carry, where available:

```text
source_object_id
representation_id
canonical_url
provider_url
fetched_at
content_type
content_hash
retrieval_receipt_id
version / publication date
license / access facts
```

An evidence note should point to exact representation + locator objects rather than merely a filename.

### Intentional divergence

Do **not** adopt:

- arbitrary source-count floors as proof of adequate research;
- generic `High / Medium / Low` source reliability as an epistemic truth scalar;
- “final round” instructions that pressure unresolved gaps into completion;
- Markdown notes as authoritative semantic state;
- title-derived archive filenames as sufficient source/version identity.

### Provenance gain

FS-Researcher gives us the clearest product-facing workspace pattern so far. `ai-work-autopsy` can strengthen it by making every visible artifact navigable through:

```text
report passage
  -> accepted claim
  -> evidence edge
  -> reviewed evidence record
  -> source representation + locator
  -> source object
  -> retrieval / identity receipts
```

That produces the clarity of a research workspace without sacrificing revision provenance.

---

## 2. Temporal Python SDK — durable orchestration should separate deterministic control from external effects

Repository: `temporalio/sdk-python`  
Inspected paths:

- `temporalio/contrib/openai_agents/README.md`
- workflow/activity implementation references surfaced under `temporalio/contrib/*`

License: MIT.

### What the implementation actually does

Temporal's agent integration draws a hard line between:

- **workflow code** — deterministic orchestration that can be replayed from persisted history;
- **activities** — non-deterministic operations such as model calls, APIs, network/database/filesystem I/O.

Model invocations are routed through activities while the coordinating logic remains in a durable workflow. Temporal persists execution progress and can resume long-running or human-in-the-loop work after process failure.

This is a much stronger substrate-level model than storing one serialized conversation blob and hoping a worker restarts cleanly.

### Principle to adopt

**Research control flow and external research actions are different classes of execution and should have different durability/retry semantics.**

### Project-specific adaptation

Whether the eventual substrate is Temporal, LangGraph, or a small project-owned controller, model the same conceptual split:

```text
replayable control decisions
  scope routing
  state transitions
  gate evaluation
  dependency / staleness propagation
  terminal-state selection

external effects
  web / scholarly search
  source fetch
  DOI / metadata resolution
  model invocation
  file conversion
  code / experiment execution
```

Each external attempt should produce an execution receipt. Retrying an activity is an operational action, not evidence duplication.

### Intentional divergence

Do **not** inherit generic “retry until success” semantics blindly.

Some research actions are not safely equivalent across retries:

- a web search at a later time can return different evidence;
- a model call can produce a materially different candidate claim;
- a mutable URL can return different bytes;
- an experiment retry may be scientifically meaningful rather than merely operational.

Therefore retry policy must be typed by operation. A retry can create a new attempt receipt while remaining under the same logical operation, and the engine must be able to distinguish operational retry from a deliberately repeated epistemic trial.

### Provenance gain

Durable history lets the project preserve **which state transition caused which effect**, not merely that an artifact eventually existed.

---

## 3. PaperQA2 — source identity and metadata are a subsystem, not citation decoration

Repository: `Future-House/paper-qa`  
Inspected paths include:

- `src/paperqa/types.py`
- `src/paperqa/clients/crossref.py`

License: Apache-2.0 per repository.

### What the implementation actually does

PaperQA's document model separates a document from question-specific context chunks and supports content hashes. Its Crossref client:

- prefers DOI lookup when DOI and title are both available;
- supports title/author lookup with a title-similarity threshold;
- maps provider metadata into a richer `DocDetails` object;
- records provider-origin data such as `client_source` in auxiliary metadata;
- has explicit DOI-not-found/error behavior;
- includes code for acquiring Crossref/Retraction Watch retraction data.

This is useful because “a URL I found while searching” and “the scholarly work this representation belongs to” are not the same object.

### Principle to adopt

**Resolve source identity before treating retrieved text as stable evidence. Preserve provider assertions and representation identity separately.**

### Project-specific adaptation

Create a source-resolution layer where providers contribute assertions rather than silently mutating one magical metadata row.

Example conceptual model:

```text
SourceObject
  canonical work identity

SourceIdentifier
  DOI | arXiv | PMID | OpenAlex | S2 | repository id

SourceAssertion
  provider
  field
  asserted_value
  observed_at
  confidence / match evidence if needed

SourceRepresentation
  URL / file / bytes
  content_hash
  fetched_at
  relation to SourceObject
```

If Crossref and another provider disagree on year, title, author list, publication status, or version, preserve that disagreement and resolve it explicitly when material.

### Intentional divergence

Do not treat citation count, journal identity, provider match score, or retraction metadata as a single source-quality scalar. They are different facts used for different routing decisions.

### Provenance gain

Evidence becomes anchored to a specific representation of a resolved work. A later correction, preprint-to-version-of-record transition, or mutable webpage change can mechanically identify which evidence records may be stale.

---

## 4. OpenScholar — retrieval diversity controls belong in retrieval, not truth adjudication

Repository: `AkariAsai/OpenScholar`  
Inspected paths include:

- `src/open_scholar.py`
- `run.py`
- `README.md`

### What the implementation actually does

OpenScholar combines retrieval, reranking, Semantic Scholar lookup, optional feedback retrieval, and a `max_per_paper` control that prevents one paper from supplying unlimited top-ranked passages.

### Principle to adopt

**Context assembly should prevent one source family from monopolizing the model's visible evidence merely because it has many highly ranked chunks.**

### Project-specific adaptation

Add source-family-aware context assembly policies such as:

- maximum visible passages per source representation;
- maximum visible passages per source family before explicit override;
- preserve additional relevant passages in the ledger even when omitted from a model context;
- make context-selection receipts inspectable.

### Intentional divergence

A diversity cap is a context-allocation mechanism, not an evidence-weighting rule. One unusually strong primary source may legitimately support a conclusion; five weak independent URLs do not become stronger merely because they are diverse.

### Provenance gain

The engine can explain not only what evidence existed, but **what evidence each model call actually saw** and what was left out by context-selection policy.

---

## 5. Agent Laboratory — phase checkpoints are useful, but checkpoint blobs are not enough

Repository: `SamuelSchmidgall/AgentLaboratory`  
Inspected paths include:

- `README.md`
- repository structure around literature review, experimentation, and report-writing components

License: MIT.

### What the implementation actually does

Agent Laboratory explicitly separates literature review, experimentation, and report writing. It also preserves checkpoint state (`state_saves`) so a failed or interrupted run can resume rather than restart from zero.

### Principle to adopt

**Long research runs need phase-boundary checkpoints and resumability.**

### Project-specific adaptation

Checkpoint the run by durable object state and transition history rather than one opaque aggregate save.

A resumed run should know, for example:

```text
branch RB-07 search complete
source SRC-31 identity unresolved
representation REP-44 fetch failed on attempt 2
EVD-18 accepted
EVD-19 needs adjudication
claim candidate CC-04 stale because EVD-12 superseded
publication not yet eligible
```

### Provenance gain

Resume semantics become intelligible and selectively repeatable. The engine can re-run only the invalid/stale portion instead of replaying an entire research phase.

---

## 6. A-RAG — expose retrieval granularity to the agent, but receipt every read

Repository: `Ayanami0730/arag`  
Inspected paths include:

- `src/arag/core/context.py`
- `src/arag/agent/base.py`

License: MIT per repository.

### What the implementation actually does

A-RAG exposes separate keyword search, semantic search, and chunk-read tools. Its context object tracks search/read history and retrieved-token usage; its agent trajectory records tool names, arguments, results, and retrieval accounting.

### Principle to adopt

**Do not force every information need through one retrieval primitive. Let the research worker choose discovery, semantic narrowing, or exact read depending on the task.**

### Project-specific adaptation

Expose retrieval tools at distinct levels:

```text
discover sources
resolve scholarly identity
search within representation
read exact locator
read adjacent context
inspect table / figure / appendix
```

Every call writes a SearchReceipt or ReadReceipt linked to the state it affected.

### Intentional divergence

A-RAG forces a final answer when loop/token limits are reached. We explicitly reject that terminal behavior. `budget_exhausted` and `iteration_exhausted` remain non-complete terminal states.

---

## 7. STORM / Co-STORM — borrow perspective discovery, not simulated epistemic independence

Repository: `stanford-oval/storm`  
Inspected paths include:

- `knowledge_storm/storm_wiki/modules/persona_generator.py`
- `knowledge_storm/storm_wiki/modules/knowledge_curation.py`
- collaborative STORM question-generation modules

License: MIT.

### What the implementation actually does

STORM examines related-topic structures to generate perspectives, then uses those perspectives to drive different question paths and follow-up retrieval before drafting.

### Principle to adopt

**Generate different information objectives before search rather than asking several generic agents to independently research the same prompt.**

### Project-specific adaptation

Research branches should have typed goals such as counterevidence, replication, temporal follow-up, organizational outcome, population heterogeneity, measurement definition, or source-version verification.

### Intentional divergence

Multiple personas, branches, model calls, or agents are not automatically independent evidence. They are execution paths with different information objectives.

---

## 8. DeepResearch Bench II / ScholarQABench — publication evaluation should be atomic and versioned

Repositories:

- `imlrz/DeepResearch-Bench-II`
- `AkariAsai/ScholarQABench`

### What the implementations actually do

DeepResearch Bench II uses fine-grained content-bearing rubrics separated into information recall, analysis, and presentation, and records evaluator configuration/usage. ScholarQABench separately evaluates answer correctness, citations, coverage, relevance, organization, and rubric satisfaction for scientific synthesis tasks.

### Principle to adopt

**Evaluate different failure classes separately and preserve evaluator/version/config receipts.**

### Project-specific adaptation

Keep final-report benchmarks downstream from ledger benchmarks. A polished report should not conceal source-identity, evidence-extraction, counterevidence, or claim-support failures.

---

## 9. AI Scientist v2 — retain failed/pruned branches as durable experiment provenance

Repository: `SakanaAI/AI-Scientist-v2`  
Inspected paths include:

- `ai_scientist/treesearch/journal.py`
- `ai_scientist/treesearch/*`
- `launch_scientist_bfts.py`

License: custom Responsible-AI-derived source license with downstream restrictions. **Pattern-only prior art unless a separate legal/reuse decision is made.**

### What the implementation actually does

Experiment nodes retain parent/children, plans, code, execution output, exceptions, analysis, metrics, buggy state, pruning/debug history, and related artifacts.

### Principle to adopt

**A failed or pruned experiment branch is still research history.**

### Project-specific adaptation

Define project-owned experiment nodes with execution receipts, inputs/outputs, measurements, failure classes, selection/pruning reasons, and dependency edges into claims/evidence.

No upstream code needs to be reused to preserve that principle.

---

## 10. Adopted design rule: workspace clarity + ledger authority

The strongest merged direction from these systems is now:

```text
Typed ledger = authority
Filesystem workspace = human-readable projection / working surface
Model context = temporary view over ledger + workspace
Report = publication artifact
```

This combines what productized research systems do well — obvious stages, inspectable files, clear final output — with what `ai-work-autopsy` has done unusually well — retained source/evidence/claim/review/decision provenance and reversible revision.

The point is not to make the internals visible because provenance is virtuous in the abstract. The point is to make the final research **maintainable**:

- a source changes -> affected evidence is marked stale;
- evidence is rejected -> dependent claims are re-evaluated;
- a claim narrows -> affected report spans are regenerated;
- a review fails -> the failed run remains visible;
- a new source arrives -> it can be incorporated without throwing away the research state and “deep researching again.”

---

## Reuse rule for future implementation

Before copying or adapting any upstream code beyond ordinary ideas/patterns, add a record containing:

```text
upstream_repo
upstream_commit
upstream_path
upstream_license
local_target_path
reuse_type: copied | translated | substantially_adapted
why_reuse_is_better_than_reimplementation
required_notices
local_changes
validation
```

If the implementation can be written cleanly from the principle alone, prefer a project-owned implementation shaped by our state model.

That is the default for AUTO-0001.
