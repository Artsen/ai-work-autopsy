# AUTO-0002 — semantic-spine baseline result

Date: 2026-09-07

Issue: #63  
PR: #64  
Exact evaluated head before this result record: `d9d11e45dfce3aa774633bfe0bfad3d9253af1cd`

## Decision

**The boring SQLite baseline is sufficient for the frozen semantic-spine benchmark. The stop condition for custom orchestration has not been triggered.**

This is not a decision that SQLite should be the production database, and it is not a decision to build a custom workflow engine.

The spike answers a narrower question: the hard parts exposed by the DR-0002 / CLM-0004 benchmark are mostly **research-state semantics**, and those semantics can be represented below an orchestration runtime without depending on LangGraph, DBOS, Temporal, or another framework.

The next unresolved problems are genuinely more operational: durable scheduling, provider execution, process crash recovery, leases/concurrency, timers, and worker coordination. Those should be tested through a controller/runtime adapter without redesigning the ledger around whichever framework is tried next.

## What exists

The baseline remains Python stdlib + SQLite.

SQLite schema: **4 tables**

1. `records`
2. `dependency_edges`
3. `execution_attempts`
4. `state_transitions`

Project-owned semantic code is concentrated in:

- `awa_engine/ledger.py` — status/freshness, dependencies, attempts, transactions, human holds, traversal;
- `awa_engine/fixtures.py` — historical reference import without rerunning/fabricating missing history;
- `awa_engine/benchmark.py` — the small executable adapter for frozen challenge, evidence-review, and publication-regeneration semantics.

There are **no** project-owned queues, workers, leases, timers, durable schedulers, distributed-recovery loops, workflow replay mechanisms, model-provider clients, search-provider clients, or vector stores in this baseline.

No new runtime dependency was added for AUTO-0002.

## Fresh-agent defects found and fixed

The takeover audit found two defects that green CI did not originally cover.

### 1. Exhaustion could be laundered into completion

Original behavior:

```text
running -> budget_exhausted -> complete
```

was possible if the second transition omitted `terminal_cause`; the prior terminal cause was simply replaced with `None`.

The ledger now requires an explicit nonterminal resume before `budget_exhausted`, `iteration_exhausted`, `validity_failure`, or `execution_error` can eventually reach completion. The prior transition remains in history.

This is now regression-tested both for refusal and for the legitimate path:

```text
running -> iteration_exhausted -> running (authorized resume) -> complete
```

### 2. The transaction context was not actually atomic

Mutators committed internally, so a caller could enter `ledger.transaction()` and still persist partial work. Compound operations such as:

```text
supersede record -> record replacement -> stale dependents
```

or:

```text
write human adjudication -> resolve held status
```

could be left half-complete after an injected failure.

Mutators now defer commits inside the outer transaction. `supersede()` and `resolve_hold()` are explicit compound transactions. Injected-failure tests prove the prior state is restored rather than half-persisted.

This is single-connection transactionality, not distributed durability.

## Frozen benchmark result

The frozen AUTO-0001 DR-0002 benchmark contains sixteen semantic acceptance tests.

| # | Acceptance pressure | Result | Boundary / evidence |
|---|---|---|---|
| 1 | Frozen ResearchBrief before discovery | **PASS** | `BRIEF-DR0002` is distinct/frozen and upstream of the research branch/search receipt. |
| 2 | Search attempts/failures separate from search results | **PASS WITH HISTORICAL GAP** | `execution_attempts` is separate from `SearchReceipt`; DR-0002 imports only the aggregate receipt because fine-grained historical search interactions were not preserved. The gap is recorded rather than fabricated. Failure-attempt persistence is separately executable/tested. |
| 3 | Multiple representations of one work without default double-counting | **PASS** | `SourceObject` and `SourceRepresentation` are different records; one source may own multiple representations while remaining one source identity. Regression-tested. |
| 4 | Atomic EvidenceRecord with representation + locator dependency | **PASS** | Evidence records carry locator state and explicit `SourceRepresentation -> EvidenceRecord` edges. |
| 5 | Accept/revise/reject/split evidence review while preserving prior state | **PASS** | Historical EVD-0056 split remains preserved; generic benchmark adjudication now exercises all four dispositions transactionally while retaining the candidate and transition history. |
| 6 | Reviewed evidence must not automatically become unrelated claim support | **PASS** | DR-0002 imports 66 reviewed EVDs and zero canonical `ClaimRecord` support edges. |
| 7 | Preserve counterpressure/limitations through synthesis | **PASS** | `SYN-REV-0011` now preserves the historical residual uncertainties from REV-0011 rather than only its positive architecture result. |
| 8 | Freeze challenge packet before review execution | **PASS AS HISTORICAL RECEIPT** | The benchmark adapter preserves exact config/prompt/stimulus artifact paths + blob hashes as a frozen packet upstream of the raw condition outputs. The migration does not pretend to replay the 2026-09-06 execution chronology. |
| 9 | Raw ReviewRun outputs separate from adjudication/decision | **PASS** | Blind/informed raw outputs are separate `ReviewRun` records pointing to exact historical raw-result blobs; adjudication and accepted decision remain distinct downstream records. Raw content is not reconstructed. |
| 10 | Operational retry distinct from deliberate epistemic repeat | **PASS** | Attempt type is explicit; tests distinguish `operational_retry` from `epistemic_repeat`. |
| 11 | Resume after injected failure without erasing failed ExecutionAttempt | **PASS AT LEDGER LEVEL** | Failed attempt remains append-preserved and successful retry is a new attempt. This does not yet prove OS-process/workflow-engine crash recovery. |
| 12 | Exhaustion cannot satisfy completion | **PASS** | Direct exhaustion/failure -> completion laundering is now explicitly rejected; authorized resume is explicit and durable. |
| 13 | Staleness only through explicit dependency edges | **PASS** | Supersession traverses only `propagates_staleness` edges; unrelated state stays current. |
| 14 | Reuse unaffected upstream work | **PASS AT SEMANTIC-STATE LEVEL** | Selective invalidation leaves unaffected records current and publication regeneration touches only dependent state. No autonomous rerun controller is claimed yet. |
| 15 | Accepted decision/publication derives from accepted semantic state, not raw notes | **PASS FOR THE PERSISTENCE BOUNDARY** | Deterministic CLM-0004 regeneration requires a current supported claim, snapshots its accepted wording/preservation rules/prohibited widenings, preserves stale prior publication state, and creates only the affected replacement span/artifact. It deliberately does not generate prose. |
| 16 | Navigate material output back to evidence + inspected representation | **PASS** | Forward shortest-path explanation and recursive reverse `ancestors()` traversal are both executable/tested through publication -> claim -> EVD -> source representation. |

## Publication companion result

AUTO-PUB-0001 did **not** justify building a generative publisher for this spike.

The baseline now proves the narrower persistence contract:

1. CLM-0004 and its accepted EVD dependencies exist as semantic state.
2. Material upstream supersession stales the claim and dependent span/artifact while leaving unrelated work current.
3. A stale claim cannot be republished until a separate adjudication returns it to current accepted state.
4. Regeneration creates a new span/artifact rather than overwriting stale history.
5. The replacement span copies the accepted claim wording, required caveats, prohibited widenings, and traceability requirements from semantic state.
6. Reverse traversal reaches the supporting EVDs and inspected source representation.

This shows where a future prose publisher must sit: **downstream of accepted state, not as a second silent synthesis engine.**

## Human-hold result

`held_for_adjudication` remains separate from operational policy denial.

The human packet requires:

- reason for interruption;
- research question/objective;
- decision target;
- strongest support;
- strongest counterevidence;
- source locators;
- residual uncertainty;
- automated prechecks already run;
- downstream impact.

The regression suite now specifically proves that downstream impact can be rendered **per choice** (`accept`, `revise`, `reject`, `defer`) rather than merely telling a human that something downstream might change.

That is still Markdown projection, not a UI decision.

## Exact-head validation

At head `d9d11e45dfce3aa774633bfe0bfad3d9253af1cd`:

- GitHub Actions `Research Integrity` run **#316** / run id `34154523593`: **success**;
- **147 unit tests passed**;
- Research Integrity V1.2: **0 errors**, 23 warnings, 155 info;
- claim index: **7 claims synchronized**.

The warnings/info are the existing corpus-level source-fingerprint/version/orphan diagnostics; AUTO-0002 introduced no integrity error.

## Semantic compromises / non-decisions

The baseline intentionally does not solve everything.

### Historical receipt loss stays loss

The original DR-0002 search did not preserve every search interaction as a first-class receipt. The migration records `aggregate_only` and `complete_with_recorded_gaps`. Reconstructing fictional query receipts would make the benchmark prettier and the provenance worse.

### SQLite transactionality is not distributed durability

The current transaction layer is one SQLite connection with nested depth tracking, not savepoint-rich multi-writer infrastructure. It is sufficient for the single-process semantic benchmark. It is not a reason to claim worker crash recovery or distributed exactly-once behavior.

### Frozen review order is historical provenance, not replay

REV-0012's packet/output ordering is represented from exact committed artifact identities in the frozen benchmark. AUTO-0002 did not rerun the model calls merely to recreate timestamps.

### Publication regeneration is semantic, not generative

The prototype can prove what a publisher may depend on and what must go stale. It does not yet prove a language model can rewrite arbitrary prose while preserving every scope boundary. That belongs at the manuscript/publisher boundary later.

### Human gates remain a hypothesis

The benchmark proves a usable adjudication packet and durable decision transition. It does not prove the optimal frequency, location, or UI for human review.

## Stop-condition result

The Issue #63 stop condition was:

> Stop the custom baseline and open a substrate-adoption spike if the benchmark begins to require project-owned durable queues, leases, timers, workflow replay, distributed worker recovery, or comparable workflow-engine machinery.

**Not triggered.**

None of those mechanisms was required to satisfy the semantic migration benchmark.

That means AUTO-0002 provides **no evidence-based reason yet** to select LangGraph, DBOS, Temporal, or another orchestration runtime.

It also provides no evidence-based reason to reject them.

## What the next spike should test

The next experiment should hold this ledger/benchmark semantics fixed and change the controller/runtime around it.

A useful next boundary test is a tiny executable workflow with a fake/deterministic provider that can be killed between steps:

```text
frozen brief
  -> operation attempt
  -> persisted semantic output
  -> injected process failure
  -> restart/resume
  -> no duplicate accepted state
  -> failed attempt still inspectable
  -> only stale/missing work re-executes
```

Then compare how much project-owned machinery is required under interchangeable controller adapters.

That is where a workflow substrate can actually earn adoption: **by removing durable-execution code we would otherwise have to own without taking over the semantic ledger.**

Do not redesign Source/EVD/Claim semantics for the controller. Do not add a vector store. Do not run paid model calls merely to test crash recovery.

## Final AUTO-0002 disposition

**Merge the semantic-spine baseline as a successful bounded spike, then close Issue #63.**

The result is not `build the whole engine ourselves`.

The result is:

> **The semantic authority layer can remain project-owned and boring. We have not yet reached the part where an orchestration framework has something valuable to replace.**
