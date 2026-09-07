# AUTO-0001 — implementation patterns worth stealing, and traps worth refusing

Status: **implementation reconnaissance / no substrate selected**  
Tracks: Issue #61  
Companion: `AUTO-0001-initial-prior-art.md`  
Date: 2026-09-07

## Why this second note exists

The initial prior-art pass compared products at a fairly high level. This pass looks at actual implementation patterns because the architecture question is now concrete enough to ask:

> If `ai-work-autopsy` became an autonomous research engine, which parts of existing research agents should we reuse conceptually, which should we reject, and which pieces of our own accidental process are the real differentiator?

No upstream implementation code is copied here. Paths are recorded so later reuse can be deliberate and license-aware.

---

## Pattern 1 — typed state beats chat history

### Strong examples

`langchain-ai/open_deep_research/src/open_deep_research/state.py` separates:

- a `research_brief`;
- supervisor state;
- researcher state;
- raw notes;
- compressed notes;
- final report;
- iteration counters.

`langchain-ai/deep_research_from_scratch` makes the same architectural move in an even smaller teaching implementation.

This is better than treating the model conversation as the durable project object. It enables checkpointing, routing, inspection, and resume semantics around explicit fields.

### What we need beyond it

`raw_notes` and `notes` are still too coarse for this project.

Our typed state should preserve distinct durable objects:

```text
ResearchRun
ResearchBrief
ResearchBranch
SearchReceipt
SourceCandidate
SourceObject
SourceRepresentation
EvidenceCandidate
EvidenceRecord
EvidenceReview
ClaimCandidate
ClaimRecord
CounterevidenceLink
ReviewRun
Decision
CostEvent
PublicationArtifact
UnresolvedItem
```

The important architectural boundary is:

> **model context is a view over research state; it is not the research state.**

A model may receive a compressed projection of the ledger. The ledger must retain the underlying objects and dependencies that compression came from.

---

## Pattern 2 — preserve raw state when you compress

### Useful upstream behavior

Open Deep Research returns both `compressed_research` and `raw_notes` from each researcher. That is much better than throwing away tool output after synthesis.

PaperQA similarly keeps document/chunk identity separate from question-specific `Context` summaries. Its `Text` objects point back to `Doc` / `DocDetails`, and document records can carry content hashes.

### Our stronger requirement

Compression needs explicit dependencies.

Instead of:

```text
raw notes -> summary string
```

use:

```text
source representation
  -> atomic evidence records
  -> synthesis view
```

A synthesis view can be regenerated. It should not become the only copy of what the source supposedly established.

If a compressed research note says three things sourced from five records, it should carry those five record IDs. If the underlying records are superseded or rejected, the view becomes stale mechanically.

---

## Pattern 3 — never turn resource exhaustion into fake completion

This is the clearest anti-pattern repeated across otherwise good research agents.

### A-RAG

`Ayanami0730/arag/src/arag/agent/base.py` tracks loops, token budget, trajectory, retrieval tokens, and cost. Good.

But when the token budget or maximum loop count is reached, `_force_final_answer()` tells the model it **MUST** provide a final answer from whatever it has gathered.

### PaperQA

PaperQA has explicit agent statuses including failure, success, truncation, and uncertainty. That is useful state modeling. But its answering path can still produce a fallback answer after timeout/truncation.

### Open Deep Research

In `open_deep_research/deep_researcher.py`, supervisor termination can occur because:

- research was explicitly declared complete;
- the iteration limit was exceeded;
- the model simply emitted no tool calls.

All three can flow to the same end state. One exception path also terminates the research phase on effectively any researcher execution error. Compression/final writing then continues from whatever notes survived.

### dzhng/deep-research

Individual recursive search failures return empty learnings/URLs and the outer run continues. The final report cannot distinguish `this branch found nothing` from `this branch failed to execute`.

### Required rule

Our terminal states must be semantically distinct.

```text
complete
held_for_adjudication
budget_exhausted
iteration_exhausted
search_saturated
primary_source_unavailable
validity_failure
execution_error
cancelled
superseded
```

A publisher may be allowed to produce a **partial report**, but only if that state is explicit in the artifact metadata and reader-facing disclosure.

> **The engine must never promote “we ran out of runway” into “research complete.”**

This should be a hard invariant and a benchmark target.

---

## Pattern 4 — branch by information objective, not by fake expert headcount

### STORM

STORM generates several research personas, then runs their question-asking conversations concurrently. Its implementation uses related-topic structures to generate distinct perspectives, and each perspective asks follow-up questions from the information already collected.

The useful idea is diversity of **information goals**.

The dangerous interpretation would be `three personas = three independent experts`.

### GPT Researcher / Open Deep Research

Both can delegate parallel research units. This is useful for throughput, but generic delegation can produce redundant searches and correlated summaries.

### Proposed branch contract

Every branch should declare a machine-readable objective before search begins:

```yaml
branch_id: RB-004
objective_type: counterevidence
question: "Find primary empirical evidence where ..."
expected_contribution: "material negative/null/heterogeneous evidence"
exclusions:
  - already represented source families
stop_condition:
  - saturation_after_n_novel_primary_sources
```

Candidate objective types might include:

- direct positive evidence;
- direct negative/null evidence;
- heterogeneous populations;
- later unaided outcomes;
- organization-level outcomes;
- replication/follow-up;
- source-version verification;
- prior art for one proposed mechanism;
- counterexample search;
- definitional/measurement clarification.

The branches merge at the **candidate object layer**. They do not vote on the conclusion.

---

## Pattern 5 — adaptive retrieval should expose multiple granularities

### A-RAG

A-RAG exposes separate retrieval tools for:

- keyword search;
- semantic search;
- chunk read.

Its `AgentContext` records read chunk IDs, search history, retrieval logs, and total retrieved tokens, preventing redundant chunk reads.

### OpenScholar

OpenScholar combines retrieval, reranking, Semantic Scholar lookup, optional web search, and a `max_per_paper` control to prevent one paper from dominating the context.

### PaperQA

PaperQA adds scientific-document metadata, document manifests, chunk/document linkage, evidence ranking, and redundant scholarly metadata providers.

### Proposed retrieval layers

For scientific/literature research:

```text
1. discovery search
   web / Crossref / OpenAlex / Semantic Scholar / local corpus

2. source identity resolution
   DOI / arXiv / title-authors-year / source family / version

3. coarse source ranking
   abstract / metadata / citation graph / query relevance

4. representation acquisition
   HTML / PDF / XML / repository manuscript / local upload

5. within-source search
   lexical / semantic / section-aware

6. exact read
   page / section / paragraph / table / figure locator
```

The agent can choose among these, but the ledger records exactly which layer produced each candidate.

A `visited URL` is not enough. The useful identity is source family + representation + version + locator.

---

## Pattern 6 — source identity deserves its own subsystem

PaperQA is especially useful here.

Its document models include stable document fields and `content_hash`; manifests allow later index reuse; metadata providers can upgrade source details; the code has explicit handling for DOI fields and retracted articles.

OpenScholar uses a scientific-paper retrieval stack rather than treating arbitrary web pages as equivalent evidence.

### Prototype requirement

Before evidence extraction, candidate sources should pass through a source resolver that tries to establish:

```text
canonical work identity
publication kind
authors
publication/revision date
DOI / arXiv / repository IDs
version / manifestation
primary vs secondary status
retraction/correction status when available
license / access metadata
byte/content fingerprint when controlled bytes exist
```

Likely provider layer to investigate next:

- Crossref;
- OpenAlex;
- Semantic Scholar;
- Unpaywall;
- PubMed / Europe PMC where relevant;
- arXiv;
- publisher metadata;
- Retraction Watch / Crossref retraction relationships where available.

Provider disagreement should be retained, not silently flattened into one magical metadata object.

---

## Pattern 7 — atomic rubrics are useful for evaluation, but final-report benchmarks are downstream

### DeepResearch Bench

The original benchmark evaluates report comprehensiveness, analysis, readability/instruction following, and statement-URL citation support.

Its FACT idea is worth borrowing: extract factual statement/source pairs and check whether the cited source supports the statement.

### DeepResearch Bench II

DRB II goes further with **9,430 fine-grained binary rubrics** derived from expert reports. Its rubric requirements are notably aligned with our own evidence discipline:

- essential;
- atomic;
- content-bearing;
- numerically precise where applicable.

It also separates information recall, analysis, and presentation.

The evaluator returns per-rubric score, reason, and evidence from the report. The repo records token usage and, importantly, preserved an older evaluator branch when the official evaluator changed.

### ScholarQABench

ScholarQABench evaluates scientific literature synthesis using a mix of answer correctness, citation correctness, rubric scoring, coverage, relevance, and organization. It keeps evaluation configurations and human/expert-created rubric data separate from generation code.

### What we should borrow

Use external benchmarks for the **publication layer**, but add upstream benchmarks that report agents normally lack.

A complete evaluation stack should have four levels:

#### Retrieval

- source recall;
- primary-source precision;
- duplicate/source-family resolution;
- source diversity;
- retrieval cost.

#### Evidence

- atomicity;
- locator correctness;
- direct/inferential distinction;
- extraction fidelity;
- caveat retention;
- counterevidence retention.

#### Claim

- support-edge accuracy;
- unsupported claim creation;
- causal/scope inflation;
- population/comparator/outcome/time-horizon preservation;
- adjudication quality.

#### Publication

- factual support / citation correctness;
- coverage;
- analysis;
- readability;
- reader usefulness;
- ability to navigate from prose back to accepted evidence.

Do not optimize the whole system against one final-report judge.

Evaluator model/version/configuration is part of the benchmark receipt. DRB and DRB II both changed official evaluator models over time; old and new scores are not silently interchangeable.

---

## Pattern 8 — durable execution is probably a dependency, not a research contribution

LangGraph already exposes:

- typed state graphs;
- checkpoint savers;
- state snapshots;
- interrupt-before / interrupt-after;
- resume commands;
- durability and retry policies;
- error/interrupt channels.

That lines up closely with our need for:

- long-running autonomous research;
- pause/resume;
- one human adjudication gate;
- resumable API/tool failures;
- provenance around which state transition executed.

This does **not** mean we have selected LangGraph.

The requirement is:

> durable, inspectable state transitions with pause/resume and typed failure semantics.

Before selecting a substrate, compare LangGraph against at least one general durable-workflow engine (for example Temporal) and the cost of a small project-owned state machine.

Do not build checkpointing ourselves unless an actual unmet requirement survives that comparison.

---

## Pattern 9 — experiment branches should stay in the graveyard

AI Scientist v2 is useful here even though its license makes direct code reuse unattractive without a deliberate decision.

`SakanaAI/AI-Scientist-v2/ai_scientist/treesearch/journal.py` models experimentation as durable tree nodes. Nodes retain:

- IDs;
- parent/children;
- plans/code;
- execution output;
- exceptions;
- analysis;
- metrics;
- buggy status;
- debug depth;
- plot/evaluation metadata.

That is exactly the right instinct for autonomous empirical work: a failed branch remains a branch in the search history.

### Borrow the pattern, not the code

A future `ExperimentNode` could look like:

```text
node_id
parent_id
hypothesis_or_change
execution_spec
input_artifacts
output_artifacts
execution_receipt
status
failure_class
measurements
review
selection_reason
pruned_reason
children[]
```

Branch selection should retain why a path was pruned. A metric win should not erase a theoretically important counterexample or failed execution.

### License warning

AI Scientist v2 uses a custom Responsible-AI-derived source license with explicit downstream restrictions, including a disclosure clause for scientific manuscripts. Treat its implementation as **pattern-only prior art** unless code reuse is separately reviewed.

---

## Pattern 10 — autonomous does not mean “the model decides everything”

Several projects equate autonomy with a ReAct loop that decides when to stop.

A stronger research engine should combine:

- model judgment where the task is genuinely judgmental;
- deterministic gates where the invariant is mechanical;
- budget policies set outside the model;
- risk triggers based on state;
- human escalation only on named unresolved conditions.

The system is autonomous when it can execute the process without somebody manually copying state between chats — not when every decision is delegated to one LLM.

---

# Draft autonomous control plane

This is an implementation hypothesis, not a product decision.

```text
Run Controller
  |
  +-- Scope Controller
  |     -> freeze ResearchBrief
  |
  +-- Discovery Planner
  |     -> create ResearchBranches by information objective
  |
  +-- Retrieval Workers
  |     -> SearchReceipts + SourceCandidates
  |
  +-- Source Resolver
  |     -> SourceObjects + representations + identity conflicts
  |
  +-- Evidence Extractor
  |     -> EvidenceCandidates with locators
  |
  +-- Evidence Gate
  |     -> accepted | revise | needs_adjudication | reject
  |
  +-- Synthesis Engine
  |     -> clusters + ClaimCandidates + counterevidence links
  |
  +-- Claim Gate
  |     -> supported_for_scope | revise | hold | reject
  |
  +-- Risk Trigger
  |     -> cheap checks continuously
  |     -> expensive blind/adversarial gate only when warranted
  |
  +-- Publisher
  |     -> reader-facing report + ordinary citations + ledger links
  |
  +-- Completion Controller
        -> typed terminal reason + unresolved items + costs
```

## First human gate

The prototype should try to run everything automatically except:

> **a material claim remains disputed after primary-source inspection and one configured adversarial pass.**

That state becomes `held_for_adjudication` and requests a human decision with a compact packet:

- candidate wording;
- positive evidence;
- counterevidence;
- strongest criticism;
- exact source locators;
- what changes depending on the decision.

The human should not need to reconstruct the whole run from logs.

---

# Prototype invariants

The first implementation should be considered wrong if any of these can happen:

1. A failed search branch is serialized as a successful null result without a failure receipt.
2. Budget exhaustion silently becomes research completion.
3. A final claim exists without at least one explicit evidence edge.
4. A model summary becomes evidence without a source representation behind it.
5. Counterevidence disappears because it lost a ranking contest.
6. A candidate source and a reviewed source are indistinguishable states.
7. A source URL changes and the system cannot say which version supported the evidence.
8. A compressed context loses the dependency links needed to reconstruct the synthesis.
9. Two model reviewers are counted as two independent evidence sources merely because they are different calls/models.
10. The publisher can widen a claim beyond the accepted claim record without detection.
11. A rerun overwrites a failed execution that matters methodologically.
12. Final-report quality is the only benchmark.

These invariants are closer to the product thesis than any particular agent framework.

---

# What is actually distinctive here

The prior-art pass is making the product boundary clearer.

Most deep-research agents optimize this shape:

```text
question -> search -> notes/learnings -> report
```

The system suggested by this project is closer to:

```text
question
  -> search receipts
  -> source identities / versions
  -> atomic evidence
  -> reviewed evidence
  -> candidate synthesis
  -> claims + counterevidence
  -> challenge / adjudication
  -> report
```

with failures, decisions, costs, and supersession living beside that chain.

That difference is not cosmetic. It changes what can be revised later.

If the final prose turns out to be wrong, a report generator can usually regenerate another report.

An inspectable research engine should be able to answer:

> **Which source/evidence/claim transition was wrong, what downstream artifacts depended on it, and what must now be reconsidered?**

That is the direction worth prototyping.

---

# Next prior-art questions

Before choosing a substrate or building the prototype:

1. Compare durable orchestration options against the exact pause/resume/state requirements.
2. Inspect scholarly metadata/source-resolution APIs and conflict behavior.
3. Inspect PaperQA's manifest/index update semantics more deeply.
4. Inspect one benchmark focused on citation/source support at statement level and one focused on evidence extraction/claim verification.
5. Define a frozen end-to-end benchmark from one completed `ai-work-autopsy` research loop.
6. Decide whether the repository remains the primary durable store for prototype V0 or whether a database becomes necessary.
7. Write the smallest executable state schema **after** those checks, not before.
