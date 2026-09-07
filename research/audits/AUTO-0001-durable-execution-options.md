# AUTO-0001 — durable execution options

Status: **prior-art / substrate decision still open**  
Tracks: Issue #61  
Date: 2026-09-07

## Why this note exists

The autonomous research engine needs durable pause/resume, explicit attempts, typed failure/terminal states, long-running external actions, and human holds.

Those are mostly **workflow-engine problems**, not the project's research contribution.

The semantic ledger therefore should not be designed around whichever runtime happens to execute the workflow.

The question is:

> Which execution substrate gives the prototype the required durability with the least bespoke machinery while keeping semantic research state project-owned?

This note expands the initial LangGraph/Temporal comparison with Pydantic AI's current durable-execution abstraction and its supported engines.

No dependency is selected here.

---

# 1. New prior art: Pydantic AI treats durability as a pluggable backend

Reviewed repository/version:

```text
pydantic/pydantic-ai
commit f12d9cc1899974ab8120ebbce41b787b016b4537
MIT
```

Relevant implementation/docs:

```text
docs/durable_execution/overview.md
docs/durable_execution/backends.md
docs/durable_execution/temporal.md
docs/durable_execution/dbos.md
docs/durable_execution/prefect.md
docs/durable_execution/restate.md
pydantic_ai_slim/pydantic_ai/durable_exec/...
```

The useful idea is not merely that it supports Temporal.

It exposes a **durable operation backend boundary** so model requests, tool discovery, tool validation, tool calls, event handling, message compaction, and explicit capability operations can be routed through different durability engines without rewriting the agent abstraction.

Its documented supported engines currently include:

- Temporal;
- DBOS;
- Prefect;
- Restate;
- AWS Lambda durable functions;
- plus external integrations such as Kitaru and Airflow.

That is strong prior art for separating:

```text
agent/model operation semantics
        from
workflow durability substrate
```

Our analogous separation should be stricter:

```text
research semantic ledger
        from
agent/model adapter
        from
workflow durability substrate
```

## Principle to borrow

Persisted operation identity is compatibility data.

Pydantic AI explicitly warns that durable operation names must remain stable across refactors because in-flight executions depend on them. It also separates typed operation IDs from Python class names and documents replay/idempotency requirements.

For this project, the parallel rule should be:

> `ExecutionAttempt` and operation identities must be stable data, not incidental function names.

A refactor should not silently make old research runs unresumable or uninspectable.

---

# 2. Critical distinction: workflow retries are not research retries

Durable runtimes legitimately retry network/model/tool operations after transient failure.

Research semantics cannot blindly inherit that behavior.

A model/tool operation may run again because:

```text
A. operational retry
   same intended attempt; prior execution failed before a valid result was committed

B. deliberate epistemic repeat
   a new trial/sample/reviewer is intentionally requested as additional observation
```

Those are not the same event.

The ledger should therefore retain something like:

```text
ExecutionAttempt
  logical_operation_id
  attempt_number
  retry_reason
  retry_class: operational | epistemic
  request/config receipt
  result/error receipt
  committed_effects
```

A workflow engine may own retry scheduling. It may not decide that repeated model calls are independent evidence.

---

# 3. Temporal

## Mechanism

Temporal separates deterministic workflow control from external/non-deterministic Activities and persists workflow history for replay/resume.

## Fit

Strong when:

- research jobs run for hours/days;
- workers/processes can disappear routinely;
- human adjudication waits can be long;
- retry/timeout/cancellation behavior must be production-grade;
- many concurrent runs/workers are expected.

## Advantages for this project

- mature long-running workflow durability;
- explicit activity boundaries fit model/search/fetch/tool calls;
- strong replay/resume semantics;
- signals/updates/timers support long human holds;
- likely prevents us from rebuilding a workflow engine.

## Risks

- operational footprint may be too heavy for local/single-user V0;
- workflow history is execution provenance, not the semantic research ledger;
- default retry mechanisms must be wrapped so operational retries do not erase attempt receipts;
- deterministic workflow constraints add design burden.

## Current disposition

`test_if_needed_for_durability`, not selected.

---

# 4. LangGraph

## Mechanism

Typed graph execution with checkpointing, state snapshots, interrupt/resume, retry/durability policies, and agent-oriented node composition.

## Fit

Strong when:

- the control plane is naturally graph-shaped;
- model/tool orchestration dominates;
- human pause/resume is node-local;
- deployment should remain relatively lightweight.

## Advantages

- natural match to research stages and conditional branches;
- easy explicit human interrupts;
- lower conceptual/operational weight than Temporal;
- already used by adjacent research agents.

## Risks

- temptation to let graph state/message history become the research ledger;
- checkpoint blobs may be treated as semantic authority even though they encode runtime state;
- long-lived production durability may eventually push us toward stronger workflow infrastructure.

## Current disposition

`strong_v0_candidate`, not selected.

---

# 5. DBOS

Reviewed via Pydantic AI's DBOS integration at the commit above.

## Mechanism

DBOS workflows checkpoint workflow/step state into a database. Workflows are deterministic; steps can perform I/O. The documented Pydantic AI integration can run fully in-process and use SQLite for examples or Postgres for production.

## Why it is newly interesting

This occupies a useful middle ground:

```text
small Python application
+ database-backed durable execution
+ ordinary functions/workflows
```

That is closer to the scale of a V0 research product than a dedicated Temporal service while still avoiding a completely bespoke retry/checkpoint system.

## Advantages

- lightweight/in-process deployment model;
- SQLite/Postgres-compatible durability;
- durable queues/rate limits/timeouts are available;
- deterministic workflow vs I/O-step separation is conceptually clean;
- could coexist naturally with a Postgres semantic ledger while keeping schemas separate.

## Risks

- workflow system database and research ledger could become accidentally conflated;
- code/version changes affect durable workflow compatibility;
- tool/model side effects still require idempotency discipline;
- production maturity/operational fit needs direct evaluation rather than inference from integration docs.

## Current disposition

`strong_v0_candidate_to_spike`, newly added.

---

# 6. Restate

Reviewed via Pydantic AI's Restate integration at the commit above.

## Mechanism

Restate places a server/runtime in front of ordinary application handlers, journals execution, persists LLM call results, wraps tool operations in durable steps, and replays/resumes from the journal after failure.

## Advantages

- agent-oriented durable execution;
- persisted LLM calls avoid repeating paid model requests on recovery;
- ordinary HTTP/service deployment model;
- explicit journaling aligns with our concern for attempt receipts.

## Risks

- adds a separate runtime/server;
- still does not supply semantic research state;
- needs direct comparison against Temporal/DBOS rather than being adopted through Pydantic AI by association.

## Current disposition

`candidate_if_service_runtime_is_desired`, not first spike.

---

# 7. Prefect / Airflow / other workflow systems

These are credible execution systems but currently lower-priority for the V0 spike.

They are strongest where research execution resembles dataflow/task orchestration. Our unusual requirements are long-lived semantic state, model/tool attempts, human adjudication, and selective invalidation rather than primarily scheduled ETL.

Do not exclude them permanently. Do not expand the comparison merely to maximize framework count.

---

# 8. Small project-owned controller

A simple implementation might use:

```text
Python controller
+ project ledger
+ SQLite/Postgres
+ explicit state machine
+ worker loop
```

## Advantages

- minimal dependency surface;
- exact semantics under project control;
- easy local-first prototype;
- no impedance mismatch while the ledger itself is still changing.

## Main danger

The moment it starts implementing:

- durable queues;
- idempotent retries;
- timers;
- worker leasing;
- long human waits;
- crash recovery;
- versioned workflow compatibility;
- distributed scheduling;
- replay;

we are recreating mature workflow infrastructure.

That is the stop condition.

## Current disposition

`baseline_for_complexity_comparison`, not automatically preferred.

---

# 9. Substrate-independent requirements from the frozen benchmark

Any candidate substrate must permit the project to implement these semantics without fighting the runtime:

| Requirement | Why it matters |
| --- | --- |
| stable logical operation identity | resume/history must survive code refactors |
| durable attempt receipts | failed calls remain inspectable |
| operational retry classification | retry != new epistemic observation |
| explicit terminal cause | budget/iteration exhaustion cannot mean complete |
| human hold/resume | unresolved material state may pause for days |
| selective restart | stale downstream work should rerun without restarting everything |
| idempotent external actions | recovery must not duplicate side effects |
| model/provider independence | runtime configuration cannot become epistemic authority |
| ledger independence | orchestration checkpoint state cannot become research truth |
| local-first viability | V0 should not require a distributed platform without demonstrated need |

---

# 10. Spike plan after benchmark freeze

Do **not** build three complete versions of the product.

Use the same tiny benchmark slice and implement only enough of each candidate to answer substrate questions.

Suggested order:

### Spike A — project-owned controller baseline

Prove how little machinery the simplest implementation actually needs.

### Spike B — DBOS or LangGraph

Pick whichever maps most directly to the baseline pain discovered in Spike A.

### Spike C — Temporal only if the benchmark exposes durability requirements the lighter candidates handle poorly

This ordering is a cost-control strategy, not a preference ranking.

## Measure

For each spike record:

```text
lines / components of project-owned orchestration code
number of semantic-ledger compromises required
failure/resume behavior
human hold/resume behavior
attempt-history fidelity
selective invalidation/re-execution behavior
operational setup burden
migration/versioning concerns
```

The winning substrate is the smallest one that meets the benchmark without forcing semantic state into runtime-specific shapes.

---

# 11. Architecture implication

Pydantic AI's durable backend boundary suggests one additional layer that may be worth copying **as a principle**:

```text
Research Engine
  ├─ Semantic ledger         project-owned
  ├─ Agent/model adapter     replaceable
  └─ Durability adapter      replaceable
```

The agent adapter should expose typed operations such as:

```text
search
fetch/read
extract evidence
review evidence
synthesize claims
challenge claim
publish
```

The durability adapter should know how to execute/recover them.

Neither layer should decide what counts as accepted evidence or supported claim.

That remains ledger/policy semantics.

---

# Current conclusion

The prior-art comparison no longer looks like only:

```text
LangGraph vs Temporal vs custom
```

A more realistic V0 decision space is:

```text
small controller + ledger
LangGraph + ledger
DBOS + ledger
Temporal + ledger
```

with Restate as a credible service-oriented alternative and Pydantic AI as useful prior art for keeping agent operations independent of the durability engine.

No selection is justified until the frozen DR-0002 benchmark is exercised.
