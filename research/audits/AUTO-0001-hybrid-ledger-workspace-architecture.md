# AUTO-0001 — hybrid ledger + workspace architecture

Status: **architecture hypothesis / no substrate selected**  
Tracks: Issue #61  
Date: 2026-09-07

## Thesis

The most promising product direction is not to choose between:

- the clear, file-oriented research workspaces used by productized research agents; and
- the stronger provenance/evidence/claim ledger that emerged in `ai-work-autopsy`.

Use both, with a hard authority boundary:

```text
ledger = semantic authority
workspace = human-readable projection and agent working surface
model context = temporary view
publication = downstream artifact
```

This gives the system a clear product output without sacrificing maintainability.

A user should be able to open one run folder and understand what happened. The engine should simultaneously be able to answer machine questions such as:

- which source representation supported this sentence?
- what claims depend on evidence that was superseded?
- what did the critic actually see?
- did a search branch find no evidence, or fail to execute?
- which report sections are stale after a claim revision?
- what changed between two runs?

---

# 1. Product-facing run bundle

A completed or partial run should have an obvious artifact bundle.

Illustrative projection:

```text
runs/<run-id>/
├── README.md                       human landing page / run status
├── brief.md                        frozen research question + scope
├── status.json                     typed terminal state + unresolved items
├── timeline.jsonl                  state-transition / execution event stream
│
├── discovery/
│   ├── plan.md                     information-objective branches
│   └── receipts/                   search receipts / query results
│
├── sources/
│   └── <source-id>/
│       ├── metadata.json           resolved identity + provider assertions
│       ├── representations.json    representation/version inventory
│       └── archive/                controlled source bytes/text when allowed
│
├── evidence/
│   └── <evidence-id>.md            human-readable atomic evidence view
│
├── claims/
│   └── <claim-id>.md               wording, support, counterevidence, status
│
├── reviews/
│   └── <review-id>/                prompts/receipts/result/adjudication
│
├── experiments/
│   └── <experiment-id>/            tree / runs / failures / measurements
│
├── unresolved.md                   compact human adjudication queue
│
└── publication/
    ├── report.md                   default reader-facing output
    ├── source-map.md               sources used and why
    └── claim-audit.md              optional claim/evidence navigation view
```

This structure is intentionally legible like FS-Researcher, but unlike a loose Markdown workspace, every important file is a projection of typed records.

The exact directory names are not frozen. The authority model is the important part.

---

# 2. Semantic ledger

The engine needs typed objects below the filesystem projection.

A plausible V0 object set:

```text
ResearchRun
ResearchBrief
ResearchBranch
SearchAttempt
SearchReceipt
SourceCandidate
SourceObject
SourceIdentifier
SourceAssertion
SourceRepresentation
ReadReceipt
EvidenceCandidate
EvidenceRecord
EvidenceReview
SynthesisView
ClaimCandidate
ClaimRecord
EvidenceClaimEdge
CounterevidenceEdge
ReviewRun
Adjudication
Experiment
ExperimentNode
Decision
CostEvent
PublicationArtifact
PublicationSpan
UnresolvedItem
ExecutionAttempt
StateTransition
```

This is not an ontology of research truth. It is an execution/data model for preserving the objects the engine needs to operate and revise a run.

---

# 3. The provenance spine

The core navigation path should be explicit and machine-checkable:

```text
SearchAttempt
  -> SearchReceipt
  -> SourceCandidate
  -> SourceObject
  -> SourceRepresentation
  -> ReadReceipt / locator
  -> EvidenceRecord
  -> EvidenceReview
  -> EvidenceClaimEdge
  -> ClaimRecord
  -> PublicationSpan
```

Side edges capture:

```text
SourceAssertion       provider-specific identity/metadata facts
CounterevidenceEdge   evidence that pressures/narrows/rejects a claim
ReviewRun             challenge applied to evidence/claim/synthesis
Decision              human/project adjudication
ExperimentNode        empirical branch that generated measurements
ExecutionAttempt      actual model/tool/API invocation
CostEvent             measured cost/time/token burden
```

The system should be able to traverse this spine in both directions.

Reader direction:

```text
report sentence -> claim -> evidence -> source locator
```

Maintenance direction:

```text
changed source representation
  -> affected evidence
  -> affected claims
  -> affected publication spans
```

That second direction is where ordinary deep-research reports are especially weak.

---

# 4. Workspace files are views with dependency receipts

A generated or model-maintained Markdown file should not become authoritative merely because it is convenient.

Each derived artifact should carry or have adjacent machine metadata like:

```yaml
artifact_id: ART-...
artifact_type: synthesis_view
derived_from:
  - EVD-...
  - EVD-...
generated_by: EXEC-...
generated_at: ...
status: current
stale_if:
  - dependency_rejected
  - dependency_superseded
  - dependency_materially_revised
```

The Markdown can remain pleasant to read while the engine retains enough information to regenerate it.

This directly improves on filesystem-first systems where prose files often become the only record of an intermediate conclusion.

---

# 5. Raw source archive vs source identity

A source archive is a representation, not the work itself.

The source subsystem should therefore distinguish:

```text
SourceObject
  "the scholarly work / report / page family"

SourceRepresentation
  "the bytes/text actually inspected at a particular time"
```

A representation receipt can include:

```text
representation_id
source_object_id
retrieval_url
canonical_url_if_known
fetched_at
content_hash
content_type
http / provider receipt
publication/version facts
access/license facts
```

For a DOI paper, the same SourceObject might have:

- publisher HTML;
- publisher PDF;
- accepted manuscript;
- preprint;
- local uploaded copy.

They must not silently collapse when differences matter.

---

# 6. Evidence is smaller than a source note

FS-Researcher evidence notes are useful human working artifacts, but V0 should preserve a stricter atomic layer below them.

An EvidenceRecord should answer at minimum:

```text
what does the source directly establish?
what was measured/examined?
what is the relevant population/comparator/outcome/time horizon?
where exactly is it located?
what does it not establish that a synthesizer may be tempted to infer?
what source representation was read?
```

A readable `evidence/<id>.md` can render these fields plus source context.

Multiple EvidenceRecords may come from one source. One readable thematic note may be a SynthesisView over several evidence records.

---

# 7. Claims are durable, report prose is not

The report generator should write from accepted ClaimRecords, not infer the canonical conclusion afresh from raw notes.

A ClaimRecord should retain:

- current wording;
- scope;
- status;
- positive evidence edges;
- counterevidence edges;
- caveats / boundaries;
- review history;
- prior wordings / supersession history where material.

A PublicationSpan links report prose back to one or more claims.

The publisher may improve style, order, transitions, explanation, and formatting. It may not silently widen the accepted claim.

A deterministic or critic gate should compare publication spans against the claims they are meant to render.

---

# 8. Clear outputs without throwing the internals at the user

The default product should not open by dumping a database schema on the user.

A successful run can expose four obvious outputs:

### 1. `report.md`

The thing the user asked for.

### 2. `README.md` / run summary

Contains:

- question;
- completion state;
- major findings;
- unresolved material issues;
- source/evidence counts only as descriptive run metadata;
- cost/time summary;
- links to deeper artifacts.

### 3. `source-map.md`

A human-readable inventory of important source families, representations, and which claims they informed.

### 4. `claim-audit.md`

For users who care about rigor: claim wording, supporting evidence, counterevidence, caveats, and review state.

The internal ledger remains available for programmatic inspection without making the ordinary reading experience miserable.

---

# 9. Autonomous execution model

A run controller could operate approximately as follows:

```text
SCOPE
  freeze research brief

DISCOVER
  create branches by information objective
  execute search concurrently

RESOLVE SOURCES
  resolve work identity / versions / primary-source status

ACQUIRE / READ
  fetch usable representations
  exact-read relevant regions

EXTRACT
  create atomic evidence candidates

EVIDENCE GATE
  structural checks
  critic review where needed

SYNTHESIZE
  bottom-up groupings / candidate claims
  retain counterevidence

CLAIM GATE
  validate support/scope/causal wording
  hold material unresolved disputes

RISK TRIGGER
  decide whether expensive blind/adversarial challenge is warranted

PUBLISH
  produce report from accepted claims

PUBLICATION GATE
  detect claim widening / citation breakage / unsupported prose

COMPLETE OR HOLD
  typed terminal state
```

The human is not a copy/paste router between stages.

---

# 10. Human gate

The current best V0 rule remains:

> Pause only when a material claim remains disputed after primary-source inspection and the configured challenge pass.

The user-facing adjudication packet should contain enough information to decide without reconstructing the run:

```text
candidate claim wording
strongest supporting evidence
strongest counterevidence
strongest criticism
exact source locators
recommended narrower wording if applicable
what downstream artifacts change under accept/revise/reject
```

The human action becomes a durable Decision linked into the claim history.

---

# 11. Terminal states

Completion is not Boolean.

Suggested states:

```text
complete
complete_with_recorded_gaps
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

Some may later collapse or split. The invariant is that operational exhaustion/failure cannot masquerade as epistemic completion.

A partial report may be produced from a non-complete run if the artifact advertises that state prominently.

---

# 12. Orchestration substrate comparison

No framework is selected yet.

## LangGraph

Strong fit when:

- graph-shaped typed agent state is central;
- node-level interrupt/resume is sufficient;
- model/tool orchestration and human checkpoints dominate;
- relatively lightweight deployment is preferred.

Known useful mechanisms already observed:

- typed state;
- checkpoint savers;
- state snapshots;
- interrupt-before / interrupt-after;
- resume commands;
- retry/durability policies.

Risk for us:

- accidentally allowing graph state/messages to become the semantic ledger;
- coupling durable research identity too tightly to one agent framework.

## Temporal

Strong fit when:

- jobs may run for hours/days;
- process crashes/network failures must be routine, not exceptional;
- deterministic orchestration vs external I/O separation is valuable;
- retries/timeouts/idempotency need production-grade semantics;
- human waits can be long-lived.

Particularly relevant principle: workflows coordinate deterministic state; model/network/filesystem operations run as activities with durable history.

Risk for us:

- operational complexity may be excessive for a V0 research tool;
- Temporal durability does not by itself provide research provenance semantics;
- careless automatic retries could blur operational retries with meaningful repeated research attempts.

## Small project-owned controller + SQLite/Postgres

Strong fit when:

- V0 is a single-user/local or small-service tool;
- state transitions are simple enough to model directly;
- we want the ledger independent of an orchestration framework;
- development speed matters more than distributed-worker durability.

Risk:

- gradually rebuilding leases, retries, checkpoints, idempotency, signals, scheduling, and crash recovery that mature workflow engines already solved.

## Current conclusion

Keep the **ledger schema independent of the orchestrator**.

Then prototype the smallest execution substrate that can satisfy:

- durable state transitions;
- resumable external actions;
- explicit attempt receipts;
- typed terminal/failure states;
- one human hold/resume gate;
- no overwrite of failed material history.

If the small controller starts recreating a workflow engine, stop and adopt one.

---

# 13. Source resolution should be provider-assertion based

PaperQA's Crossref/provider patterns suggest a useful implementation boundary.

Instead of:

```text
metadata = crossref_result || openalex_result || semantic_scholar_result
```

prefer:

```text
SourceAssertion(provider=Crossref, field=title, value=...)
SourceAssertion(provider=OpenAlex, field=title, value=...)
SourceAssertion(provider=S2, field=title, value=...)

ResolverDecision(field=title, selected_assertion=..., rule=...)
```

Most disagreements are uninteresting and can resolve mechanically. Material disagreements remain inspectable.

This is likely more provenance than a normal research product exposes, but it enables robust version/correction handling later.

---

# 14. Context assembly should have receipts

A model call should not merely record its prompt hash. It should be possible to reconstruct which ledger objects were selected into context.

A ContextAssemblyReceipt might record:

```text
role
model/config
candidate object set
selection policy
included object IDs
excluded object IDs + reason
source-family caps
truncation/compression operations
token estimate
final prompt/input hash
```

This extends the existing project lesson that **availability is not use**.

A source being in the ledger does not imply a critic, extractor, synthesizer, or publisher saw it.

---

# 15. Product advantage from provenance

The strongest potential differentiator is not “more citations.”

It is **incremental revision**.

Example:

```text
Day 1
  run completes -> report v1

Day 30
  one source is corrected

engine
  identifies changed representation
  marks 3 evidence records stale
  re-extracts those records
  finds 1 claim materially narrowed
  reruns only affected challenge gate
  regenerates 2 report sections
  preserves the old report + decision history
```

A report-first research product usually solves that by running the whole research task again.

A ledger-first product can update the research.

That is a much stronger reason to carry provenance than “because rigor is nice.”

---

# 16. First prototype boundary

Do not build every object above at once.

The first implementation should prove this minimal spine:

```text
ResearchRun
ResearchBrief
ResearchBranch
SearchReceipt
SourceObject
SourceRepresentation
EvidenceRecord
ClaimRecord
EvidenceClaimEdge
ReviewRun
Decision
PublicationArtifact
ExecutionAttempt
```

And this minimum workflow:

```text
question
 -> discovery
 -> source resolution
 -> evidence extraction
 -> claim synthesis
 -> one challenge gate
 -> report
```

The prototype is successful only if a reader can navigate from report prose to source evidence **and** the engine can invalidate/regenerate downstream artifacts after one upstream record changes.

That second test prevents us from building another attractive one-shot report generator.

---

# 17. Frozen benchmark before product code

Before choosing a substrate, select one completed `ai-work-autopsy` research loop that contains enough of the following to be representative:

- discovery;
- primary-source verification;
- atomic evidence;
- a nontrivial claim;
- counterevidence or caveat pressure;
- at least one review/challenge;
- a decision or revision;
- publication output.

Freeze its inputs and expected durable objects as an end-to-end migration benchmark.

Then ask candidate implementations to reproduce the state transitions, not merely the final prose.

Candidate evaluation questions:

```text
Can the system reproduce the accepted source/evidence/claim graph?
Does it preserve failed attempts?
Can it explain why the claim wording is scoped as it is?
Can it regenerate the report from accepted claims?
If one evidence record is rejected, does the right downstream state become stale?
Can the run resume after an injected tool failure without inventing completion?
```

This should happen before committing to a large product framework.

---

# Current conclusion

The emerging product is best described as an **autonomous, provenance-preserving research workspace** rather than only a deep-research agent.

The user gets the clear thing existing products do well: a workspace and a report.

Underneath it, the engine keeps a durable research graph rich enough to inspect, challenge, resume, and revise the work without starting over.

That merged shape appears materially stronger than either side alone.
