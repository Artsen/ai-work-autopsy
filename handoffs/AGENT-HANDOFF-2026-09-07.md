# AI Work Autopsy — Agent Handoff

Date: **2026-09-07**  
Repository: `Artsen/ai-work-autopsy`  
Current active engineering branch: `feat/auto-0002-semantic-spine-baseline`  
Current branch head at handoff: `5032acbb8a030bdb8515fe3c971c4654f70737e8`  
Current `main` head at handoff: `041c2bc61afd6fbdb00cd292aaf0b76583c0cfb8`

This document is meant to let a fresh agent take over without having access to the long ChatGPT conversation that produced the project. Read this before changing anything substantial.

---

# 1. What this project is

`ai-work-autopsy` began as a research project about how to work well with increasingly capable AI systems when the work becomes too large, fast, persistent, or consequential for one human to casually hold, inspect, and remember.

The research gradually became two things at once:

1. a manuscript/report about what breaks in AI-assisted work beyond the prompt; and
2. an unusually detailed research-process artifact with source provenance, evidence records, claim records, decisions, experiments, reviews, failure history, and reproducible receipts.

That second part has now suggested a possible product direction: turn the mostly autonomous process used to produce the report into an **autonomous, provenance-preserving research engine**.

The product thesis that emerged from AUTO-0001 is:

```text
Typed ledger = semantic authority
Filesystem workspace = human-readable projection / working surface
Model context = temporary view over ledger + workspace
Report = downstream publication artifact
```

The interesting product is **not merely another deep-research agent that searches and writes a report**. The interesting thing is durable research state beneath the report so that the system can inspect, challenge, resume, update, and selectively invalidate work without starting over.

A desired dependency spine is roughly:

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

and in the maintenance direction:

```text
changed source representation
  -> stale evidence
  -> affected claims
  -> affected publication spans
```

That reverse traversal is one of the strongest candidate differentiators from report-first research agents.

---

# 2. How to work with John / division of labor

The user is John Crafts / GitHub `Artsen`.

He wants the agent to take the wheel on reasoning, sequencing, repo inspection, safe GitHub edits, issue/PR management, manuscript work, experimental design, and adversarial adjudication.

Do **not** make John answer repo-state questions that GitHub can answer.

Use GitHub directly for repo state and safe mutations.

John should mostly be the bridge for genuinely local-only operations.

## Astra cost rule

Astra costs John money. Use Astra **only when genuinely necessary**.

Astra is the expensive local hands, not a second brain.

Appropriate Astra use:

- private/local corpus bytes unavailable through GitHub;
- local-only filesystem state;
- hashes against local files when the repo cannot supply them;
- local commands that genuinely need the user's local environment;
- large mechanical local transformations that are impractical through GitHub.

Do **not** use Astra for:

- interpreting reviewer output;
- deciding policy;
- GitHub inspection;
- reviewing diffs;
- adjudication;
- sequencing;
- safe repo edits that GitHub can perform.

When only the user's local `OPENAI_API_KEY` is needed, prefer giving John one exact PowerShell block instead of invoking Astra.

## Paid model-call rule

Do not launch API research/reviewer calls casually. We have deliberately used paid calls only when they answer a real uncertainty at a synthesis or manuscript boundary.

Same-model fresh calls are provenance-distinct but **not independent evidence by default**.

Do not rerun a review because the verdict is inconvenient.

---

# 3. Project epistemic rules — do not accidentally undo these

These are not generic style preferences. They are hard-won project constraints.

## Artifact count is not evidence independence

Do not conflate:

- artifact count;
- reviewer count;
- model count;
- session count;
- procedural separation;
- epistemic/statistical independence;
- marginal utility.

A second AI call can be useful without becoming an independent line of evidence.

## Availability is not use

A source or fact being in the corpus/context/ledger does not mean it actually controlled the model's work.

Future context assembly should preserve receipts showing what objects were selected, excluded, compressed, or truncated.

## Retrieval is not resolution

Finding a source is not the same as resolving work identity/version/correction/representation.

## Verifier type is not verifier validity

`human`, `AI reviewer`, `different provider`, `deterministic test`, etc. describe verifier type, not what that verifier can validly establish.

Verification should begin with the property/failure we need to observe.

## Verification is routing, not a staircase

This is project engineering policy, not a literature-proven universal framework.

## Preserve the graveyard

Failed attempts, killed frameworks, invalid reviews, operational failures, and superseded states are part of the research record.

Do not clean history into a fake smooth success story.

## Running out of runway is not completion

`budget_exhausted`, `iteration_exhausted`, `execution_error`, `validity_failure`, etc. must never silently become `complete` just because the product wants a report.

A partial report can be generated from an incomplete run, but the run's state must remain explicit.

## Raw review is not adjudication

Preserve reviewer output separately from the decision about what to accept, narrow, defer, or reject.

## Model context is a view over state, not the state

This is likely one of the core product invariants.

## Source object is not source representation

One work may have publisher HTML, publisher PDF, preprint, accepted manuscript, local copy, etc. They should not collapse when differences matter.

## Claims are durable; prose is downstream

The publisher should render accepted claim state rather than silently resynthesize canonical conclusions from raw notes.

---

# 4. The original framework is dead

The early project framework was:

```text
Choose -> Ground -> Collaborate -> Verify -> Compound
```

It was killed under prewritten criteria (DEC-0009 / EXP-0007 lineage).

Do not resurrect it.

Important historical lesson:

- `COLLABORATE` collapsed into allocation;
- `GROUND` / `COMPOUND` leaked into state/feedback;
- `VERIFY` refused to remain a neat late stage;
- the arrow sequence became fiction.

The project later ran bottom-up blind clustering / framework-stress work (EXP-0009). That did **not** revive a replacement framework. It returned an ambiguous compact-ontology result.

Current manuscript Section 7 contains a **provisional, non-exhaustive checklist**, not a new canonical five-part ontology. Roughly:

- What arrangement are we testing?
- What information/state is controlling the work?
- What does each check actually establish?
- What outcome are we calling success?
- What would make us change the local result?

The important boundary is not whether the word `framework` is forbidden. The boundary is that these questions are not exhaustive, mandatory, ordered, or sufficient.

---

# 5. Canonical claims currently in the project

There are seven canonical claims. After DEC-0013, there is **no scalar confidence score**.

`status: supported` means:

> supported at its current wording and scope by the currently reviewed corpus

It does **not** mean proven, universal, or high-confidence truth.

Current claims:

- **CLM-0001** — A second AI review is not automatically independent scrutiny.
- **CLM-0002** — Direct AI assistance is not uniformly the best allocation/configuration.
- **CLM-0003** — Information availability does not guarantee reliable use.
- **CLM-0004** — Verifier type does not determine verifier validity.
- **CLM-0005** — AI effects are conditional on configuration/task/context/etc.
- **CLM-0006** — Better assisted performance does not by itself establish better later unaided human performance.
- **CLM-0007** — Individual/local gains do not by themselves establish collective/organizational improvement.

Do not casually widen these while editing prose or building the autonomous system.

---

# 6. Major research/methodology milestones already completed

This is the compressed history a new agent needs.

## DR-0002 prior-art/source intake

Formal Deep Research count remained surprisingly low: only two major DR sweeps were needed because targeted primary-source intake and experiments filled specific gaps.

DR-0002 produced:

- **47 conceptual source families**;
- original **65 candidate EVDs**;
- source-bounded review in REV-0010;
- one candidate split, producing **66 reviewed EVDs**;
- EVD range `EVD-0034..EVD-0099`;
- **0 rejected / 0 deferred** after that review;
- **0 automatic canonical claim-support edges** merely because the new prior-art evidence existed.

Important historical source identity / rights / representation distinctions live in:

- `research/DR-0002-source-crosswalk.json`
- `research/DR-0002-source-crosswalk.md`
- `research/DR-0002-ingestion-QA.md`
- `research/DR-0002-ingestion-summary.md`

The SodaMem split is an especially useful example of why atomic evidence matters: one original proposition was split so best-of-N accuracy reporting and same-model self-grading were not collapsed into one EVD.

## Research integrity work

Important decisions include:

- DEC-0007 source-state work: simplistic source-status models failed; review/mutability/supersession/rights/representation/custody observations do not all live at one scope.
- DEC-0012 Research Integrity V1.2.
- DEC-0013 killed scalar claim confidence.
- EXP-0001 added cost instrumentation.

## EXP-0009

Framework-blind corpus / clustering stress test:

- 98 reviewed records;
- 73 opaque source families;
- 15 blind clusters;
- 0 orphans;
- 10 cross-cutting relations;
- 6 forced-fit warnings;
- compact-ontology verdict: `ambiguous`.

Do **not** infer `15 clusters = 15 real categories`.

It was one clustering call + one discovery call from the same model family; provenance-distinct, not independent evidence.

## DEC-0011 / REV-0012 lineage

This became the best historical benchmark for the autonomous product because it contains an ugly middle rather than only polished output.

Lineage:

```text
DR-0002
 -> REV-0010 source-bounded evidence adjudication
 -> REV-0011 build-vs-borrow / claim-pressure synthesis
 -> REV-0012 controlled blind + informed challenge
 -> separate adjudication
 -> DEC-0011 final narrowed decision
```

Both REV-0012 conditions returned REVISE. Their agreement was explicitly **not** counted as independent evidence.

---

# 7. Manuscript state

The report/manuscript has been substantially written.

## V0 manuscript

Sections **0 through 10** exist continuously in `manuscript/drafts/`.

The rough chapter sequence is:

- 0 — We used AI to write a report about using AI
- 1 — The prompt is too small a unit for persistent work
- 2 — The framework we wanted to be true
- 3 — Configuration is a hypothesis, not a default
- 4 — Having the information is not the same as using it
- 5 — Verification is not a magic second opinion
- 6 — Success can answer the wrong question
- 7 — What survived the autopsy
- 8 — Autopsying the autopsy
- 9 — What we still do not know
- 10 — Inspect the body

The ending centers the idea:

> Question yourself as hard as you question the AI.

## Reader reviews already run

Important reader-review lineage:

### REV-0016

Zero-context reader on Section 6.

Verdict: revise.

It successfully recovered the intended thesis but caught ambiguous quantitative precision, over-defensive wording, inaccessible ledger references, and other reader issues.

### REV-0017

Zero-context reader on Sections 2/3/5/6.

Verdict: `revise_before_more_drafting`.

The substantive argument survived. The reader mainly disliked visible manuscript machinery:

- repeated `not X but Y` structures;
- caveat fatigue;
- one-line mic-drop rhythm;
- repeated rhetorical architecture;
- some hidden-framework smell;
- overlap between configuration and outcome chapters.

This led to a Humanizer-style edit across the bundle.

### Humanizer influence

We reviewed `blader/humanizer` and adopted it as a **style-linter / rewrite lens**, not a magic undetectable-AI button.

The useful checks were structural:

- repetitive negation/correction forms;
- predictable punchline paragraphs;
- unnecessary dramatic closers;
- staged rhetorical runups;
- model-default regularity.

Critical rule: prose can change, but factual meaning, scope, certainty, causality, quantification, attribution, and meaningful caveats may not drift.

`VOICE.md` was updated so future prose avoids repetitive AI-ish structure while preserving John's actual quirks.

### REV-0018

Zero-context reader on first half Sections 0-7.

Verdict: `revise_before_second_half`.

It thought there was a real coherent book and recovered the intended thesis. Main criticisms:

- origin story repetition;
- caveat / rhetorical armor;
- `I` vs `we` ambiguity;
- `epistemic environment` starting to sound grander/canonical;
- Section 7 doing too much semantic gymnastics to deny being checklist-shaped.

We revised accordingly.

### REV-0019

Zero-context reader on the full Sections 0-10 manuscript.

The reader's substantive reaction was essentially:

> real/useful book; now edit it aggressively

It thought the manuscript was materially longer than its argument needed to be and suggested roughly a quarter could be cut. It again warned that `epistemic environment` risked becoming Framework 2.0.

This drove V1.

## V1 manuscript — IMPORTANT CURRENT STATE

Open draft PR:

- **PR #60** — `EDIT-0003: full manuscript V1 after REV-0019`
- branch: `feat/edit-0003-full-manuscript-v1`
- current head at handoff: `ff65eb919b61558c040f6875d5070ef1365bbb77`
- PR remains **draft intentionally**.

Measured compression:

- V0: **13,125 words / 1,206 lines / 87,592 bytes**
- V1: **8,513 words / 815 lines / 57,226 bytes**
- word reduction: **35.14%**
- 114 tests passed on that V1 exact-head CI
- Research Integrity: 0 errors; seven-claim index synchronized

Current working title in V1 is approximately:

> **AI Work Autopsy**  
> *What Breaks When AI-Assisted Work Outgrows the Prompt*

This is provisional.

### User's current manuscript feedback

John has read V1 and said it seems decent, but:

> we lean a little too heavily into making claims defensible that it makes our point not as strong

We already started a `strength without scope inflation` pass:

- say the supported point directly;
- put the fence where it belongs;
- do not rebuild the fence after every sentence;
- do not make the prose apologize for having a result.

Examples of stronger framing introduced include ideas like:

- `Configuration is part of the treatment.`
- `A success metric is not a success definition.`
- `The original framework died. The practical questions did not.`

However, John explicitly said **harder manuscript feedback is still coming**.

Therefore:

- **DO NOT merge PR #60 yet.**
- **DO NOT run another paid zero-context manuscript reader yet.**
- Keep doing only light/safe manuscript cleanup unless John supplies the harder feedback.

Also note PR #60 was branched before AUTO-0001 merged to main. Before eventual merge, bring it up to current main carefully.

---

# 8. Autonomous research-engine idea — why we started it

John realized the research process itself had turned out surprisingly well and was mostly autonomous.

The idea is to make it **actually autonomous**, using implementation ideas from existing research tools without copying code blindly.

John's explicit reuse philosophy:

> review exactly how the code and stuff is set up, understand the underlying principles, then write better project-specific code adapted for us. Do not steal code.

The formal adaptation rule established in AUTO-0001 is:

```text
upstream mechanism
    ↓
underlying principle
    ↓
project-specific implementation
    ↓
intentional divergence
    ↓
provenance / reliability gain
```

If code is ever actually copied, translated, or substantially adapted, create a separate reuse record with:

- upstream repo;
- exact commit/version;
- path;
- license;
- local target;
- reuse type;
- required notices;
- project modifications;
- validation.

Ideas/architecture patterns can be borrowed freely. Code reuse must obey license.

Custom-licensed implementations such as AI Scientist v2 are currently **pattern-only prior art** unless a later explicit reuse decision is made.

---

# 9. AUTO-0001 — completed prior-art reconnaissance

AUTO-0001 is finished and merged.

- Issue #61 — closed
- PR #62 — merged
- merge commit: `041c2bc61afd6fbdb00cd292aaf0b76583c0cfb8`
- this is current `main` at handoff.

Important files added under `research/audits/` include:

- `AUTO-0001-initial-prior-art.md`
- `AUTO-0001-implementation-patterns.md`
- `AUTO-0001-adaptation-register.md`
- `AUTO-0001-hybrid-ledger-workspace-architecture.md`
- `AUTO-0001-prior-art-matrix.md`
- `AUTO-0001-benchmark-candidates.md`
- `AUTO-0001-human-escalation-hypothesis.md`
- `AUTO-0001-durable-execution-options.md`

Benchmark fixtures:

- `research/benchmarks/AUTO-0001-dr0002-semantic-v0.json`
- `research/benchmarks/AUTO-0001-publication-clm0004-v0.json`
- `research/benchmarks/README.md`

## Prior-art systems inspected at implementation level

Research / scholarly / report systems:

- Future-House / PaperQA2
- GPT Researcher
- STORM / Co-STORM
- Open Deep Research
- Deep Research From Scratch
- OpenDeepResearcher
- A-RAG
- dzhng/deep-research
- FS-Researcher
- OpenScholar
- ScholarQABench
- DeepResearch Bench / DeepResearch Bench II
- Agent Laboratory
- AI Scientist v2

Orchestration / durability:

- LangGraph
- Temporal
- Pydantic AI durable execution abstraction
- DBOS
- Restate
- Prefect

## Useful upstream principles identified

### PaperQA2

Strong scientific source identity / metadata / DOI handling / content hashes / document-to-chunk structure / retraction handling.

### STORM

Perspective discovery before structure lock-in. Good principle: generate different information objectives before search rather than spawning generic duplicate researchers.

### A-RAG

Adaptive retrieval tools rather than one giant context dump. Explicit retrieval trajectory/token accounting is useful.

### FS-Researcher

Very useful product shape:

- filesystem knowledge base;
- explicit KB-building stage;
- evidence notes;
- source archive;
- TODO state;
- execution logs;
- report generated downstream from the KB.

But avoid its budget-shaped completion pressure.

### DeepResearch Bench II / ScholarQABench

Useful decomposed evaluation. Atomic/content-bearing rubrics are more meaningful than one vibe score for the final report.

### AI Scientist v2

Persistent experiment tree with parent/child provenance, plans, execution results, exceptions, metrics, debugging/improvement history. Great principle for `preserve the graveyard`.

### LangGraph

Useful typed graph/checkpoint/interrupt/resume concepts.

### Temporal

Useful separation of deterministic workflow control from nondeterministic I/O/model/tool activities, plus durable replay/resume.

### Pydantic AI

Especially relevant: keep agent/model operations independent of durability backends. It currently exposes multiple durability systems behind a common boundary.

This supports a likely architecture:

```text
Research engine
├── semantic ledger       # project-owned
├── agent/model adapter   # replaceable
└── durability adapter    # replaceable
```

### DBOS

Potentially attractive middle ground for V0 because it can provide database-backed durable workflows/steps in normal Python with SQLite/Postgres without immediately deploying a separate Temporal service.

No substrate has been selected yet.

---

# 10. AUTO-0001 frozen benchmarks

## AUTO-BENCH-0001

File:

`research/benchmarks/AUTO-0001-dr0002-semantic-v0.json`

Purpose:

Test whether a future engine can preserve important state boundaries and dependency behavior of the completed DR-0002 -> DEC-0011 research trajectory.

Important frozen expectations include:

- 47 conceptual source families;
- 65 original candidate EVDs;
- 66 reviewed EVDs after split;
- reviewed evidence distinct from candidate evidence;
- no automatic canonical claim promotion;
- raw challenge output distinct from adjudication;
- same-model blind/informed reviews remain provenance-distinct but not independent evidence;
- failures/exhaustion remain first-class;
- staleness propagates only across explicit dependencies;
- unaffected upstream work can be reused rather than rerunning everything;
- material output can navigate back to evidence and inspected source representation.

The benchmark pins exact historical blob identities and baseline commit `eb015ed9c5d59026725e1dd4cd981cd32c1390eb`.

## AUTO-PUB-0001

File:

`research/benchmarks/AUTO-0001-publication-clm0004-v0.json`

Purpose:

Test the publication layer independently using CLM-0004 and five supporting EVDs.

The publisher may rewrite style/order/voice, but it must not silently widen the accepted claim.

It must preserve things such as:

- verifier category alone does not establish validity;
- deterministic checks can be excellent but bounded by oracle adequacy;
- reviewer usefulness can depend on failure/property;
- stability is not correctness;
- abstention/escalation evidence is domain-bounded;
- the project's broader routing architecture is policy informed by evidence, not a universally proven optimum.

---

# 11. Human gate is a hypothesis, not a law

AUTO-0001 initially proposed exactly one mandatory human gate: unresolved material claim adjudication after primary-source inspection + adversarial challenge.

That language was corrected after criticism from a separate reader/chat.

Current position:

> material unresolved claim adjudication is the **V0 default human-gate hypothesis**, not the discovered universally correct division of human and machine labor.

Additional typed conditions may escalate to a human, including:

- source identity/version conflict;
- rights ambiguity;
- conflicting measurements;
- substantial counterevidence;
- repeated validity failure;
- consequential normative/external decisions.

The benchmark is allowed to move, split, remove, or add gates.

---

# 12. New prior art: `AI Agents Push Humans Out of the Loop`

John supplied:

https://arxiv.org/pdf/2608.23642

We reviewed it before/while implementing AUTO-0002.

Current note:

`research/audits/AUTO-0002-human-oversight-prior-art.md`

Paper:

Margaret Mitchell, Avijit Ghosh, Samir Passi. **AI Agents Push Humans Out of the Loop.** arXiv:2608.23642v2, 2 Sep 2026.

Important epistemic boundary:

- this is a **position / synthesis paper**;
- use it for design prior art / hypothesis pressure;
- do **not** promote its empirical claims into canonical evidence without reviewing the primary cited studies.

## Main design correction it caused

A human checkpoint is not meaningful merely because the system paused and somebody clicked a button.

The remaining human involvement must be **cognitively usable**.

A human hold should restore situational awareness by exposing a compact decision-shaped view such as:

```text
why the human is being interrupted
current research question/objective
material claim or decision at issue
what the system already did
strongest support
strongest counterevidence
source locators needed for inspection
what is uncertain
what changed since the last accepted state
what accept/revise/reject changes downstream
```

Do not make the user reconstruct the full agent trace.

Raw trace preservation and useful human transparency are different things.

## Other implications from the paper

- Prefer coherent batch review over permission confetti.
- Run cheap valid machine checks before spending human judgement.
- Preserve enough interaction telemetry to later study rubber-stamping/approval fatigue, but do not turn that into a truth score.
- Known-answer / injected-error canaries are compatible with our benchmark philosophy.
- `Human present = valid oversight` is rejected.

## Primary studies identified for possible targeted intake

Do **not** state their findings canonically until primary-source review.

Candidates:

1. Dhanorkar, Passi & Vorvoreanu (FAccT 2026), arXiv `2606.05391` — exploratory interviews with 17 experienced developers about agent oversight work.
2. Narayanan & Feigh (IJHCI 2026), mixed-methods `N=80` — AI dependency / abstraction / supervision.
3. Buçinca, Malaya & Gajos (CSCW 2021), `N=199` — cognitive forcing and overreliance.

These are potentially high-value future product-research intake sources.

---

# 13. Operational authorization is not epistemic adjudication

The new oversight paper prompted a follow-up look at Anthropic's Claude Code auto-mode engineering approach.

Current note:

`research/audits/AUTO-0002-operational-autonomy-prior-art.md`

This produced an important architecture split.

## Operational authorization

Question:

> Is this action allowed to happen?

Examples:

- shell command;
- filesystem write;
- external API/service;
- publish/send/delete;
- shared infrastructure change.

## Epistemic adjudication

Question:

> Given the evidence and uncertainty, what should the research state conclude?

Examples:

- accept/revise/reject disputed evidence;
- resolve material source identity conflict;
- adjudicate material claim under counterevidence;
- resolve publication wording that mechanical checks cannot settle.

Do not collapse both into one generic `ask human` mechanism.

Longer-term architecture:

```text
research controller
  -> operational policy adapter
       -> allow / deny / escalate
  -> tool / model / connector
  -> ExecutionAttempt receipt
  -> semantic state transition if successful
```

Operational policy is not research truth semantics.

A denied operation should remain a first-class `ExecutionAttempt`; a safe later retry must not erase the denial.

---

# 14. AUTO-0002 — CURRENT ACTIVE WORK

This is the most important section for the next agent.

Issue:

- **#63** — `AUTO-0002: semantic-spine baseline spike against frozen benchmark`

PR:

- **#64** — `AUTO-0002: semantic-spine baseline against frozen benchmark`
- state: open
- draft: yes
- mergeable: yes
- branch: `feat/auto-0002-semantic-spine-baseline`
- current head at handoff: `5032acbb8a030bdb8515fe3c971c4654f70737e8`
- base: `main` @ `041c2bc61afd6fbdb00cd292aaf0b76583c0cfb8`
- current exact-head Research Integrity workflow run: **34144134864**
- current CI conclusion: **success**

This means the previous assistant's last statement that the code had not yet been assembled/tested is now obsolete. It **has** been committed, tested, and CI is green.

## Branch delta from main

At handoff the branch is 7 commits ahead of main and adds these files:

```text
awa_engine/__init__.py
awa_engine/fixtures.py
awa_engine/ledger.py
research/audits/AUTO-0002-human-oversight-prior-art.md
research/audits/AUTO-0002-operational-autonomy-prior-art.md
tests/test_auto0002_fixture_import.py
tests/test_auto0002_semantic_ledger.py
```

Approximate additions: 2,172 lines, no deletions relative to AUTO-0001 main.

## Purpose of AUTO-0002

Do **not** build a full autonomous research product yet.

Question:

> Can a deliberately boring Python stdlib + SQLite baseline preserve the semantic distinctions we care about, and which remaining problems are genuinely orchestration/runtime problems rather than research-semantics problems?

This baseline is allowed to become ugly. If implementing the benchmark starts requiring homegrown queues, leases, timers, durable workflow replay, distributed recovery, etc., stop and treat that as evidence to adopt a real workflow substrate.

No paid model calls are needed for the current spike.

No live search provider is needed yet.

No vector store is needed yet.

No LangGraph/DBOS/Temporal/Pydantic AI dependency is selected yet.

---

# 15. AUTO-0002 implementation details

## `awa_engine/ledger.py`

Current module is a project-owned SQLite semantic-ledger baseline.

Its explicit goal is **not** to become a workflow engine.

Current schema has four main tables:

```text
records
dependency_edges
execution_attempts
state_transitions
```

It intentionally separates:

- semantic records from execution attempts;
- object status from freshness;
- dependency edges from context/prose views;
- operational retry from epistemic repeat;
- operational denial from epistemic adjudication;
- exhaustion/failure from research completion.

Important completion states:

```text
complete
complete_with_recorded_gaps
```

Important non-completion terminal/hold states include:

```text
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

Only real completion states count as complete.

Execution attempt types include:

```text
initial
operational_retry
epistemic_repeat
historical_import
```

Execution failure/denial is append-preserved rather than overwritten.

The ledger also supports explicit freshness (`current` / `stale`) distinct from record status.

PR #64 reports current behavior including:

- stable explicit IDs;
- append-preserved execution attempts;
- selective stale propagation through explicit dependency edges;
- shortest-path provenance explanation;
- `held_for_adjudication` context validation + Markdown projection;
- durable human decision transition;
- refusal to count budget/iteration exhaustion as completion.

## `awa_engine/fixtures.py`

Maps frozen historical fixtures into the prototype without rerunning models or inventing missing receipts.

### DR-0002 importer

Maps roughly:

```text
ResearchRun
 -> ResearchBrief
 -> ResearchBranch
 -> aggregate historical SearchReceipt / recorded gaps
 -> 47 SourceCandidates
 -> 47 SourceObjects
 -> inspected SourceRepresentations
 -> 65 EvidenceCandidates
 -> REV-0010
 -> 66 reviewed EvidenceRecords after split
 -> REV-0011 synthesis
 -> proposed DEC-0011
 -> REV-0012 blind/informed challenge
 -> separate adjudication
 -> accepted DEC-0011
 -> publication artifact
```

Important behavior:

The historical run did not preserve every fine-grained original query/search receipt. **Do not fabricate them.** The importer records that provenance gap and the migrated run becomes `complete_with_recorded_gaps`.

Also, no DR-0002 prior-art evidence automatically becomes a canonical ClaimRecord.

### CLM-0004 publication importer

Imports:

- CLM-0004;
- EVD-0019;
- EVD-0030;
- EVD-0031;
- EVD-0032;
- EVD-0033;
- publication span/artifact dependency chain.

This fixture is meant to test selective staleness if one supporting EVD is superseded.

---

# 16. AUTO-0002 tests currently present

`tests/test_auto0002_semantic_ledger.py`

`tests/test_auto0002_fixture_import.py`

PR #64 says they currently exercise:

- exhaustion != completion;
- failed attempt preserved across operational retry;
- failed attempts cannot carry fake successful output;
- epistemic repeat != operational retry;
- policy denial can recover via safer path without becoming human adjudication;
- selective dependency-based invalidation;
- human hold requires decision-oriented situational context;
- DR-0002 historical source/evidence counts and split semantics;
- same-model review calls remain provenance-distinct but not independent evidence;
- output -> evidence -> source-representation navigation;
- CLM-0004 selective publication invalidation.

Exact-head CI is green at the handoff SHA.

---

# 17. What the next agent should do first

Do these in order.

## Step 1 — verify current repo state, do not trust this file blindly

Fetch:

- `main` head;
- PR #64 head/state;
- Issue #63;
- exact-head CI status;
- PR #60 state.

The values above were correct at handoff but can move.

## Step 2 — review AUTO-0002 code against the frozen benchmark, not against taste

Read:

- `research/benchmarks/AUTO-0001-dr0002-semantic-v0.json`
- `research/benchmarks/AUTO-0001-publication-clm0004-v0.json`
- `awa_engine/ledger.py`
- `awa_engine/fixtures.py`
- both AUTO-0002 test files.

Make an acceptance matrix:

```text
benchmark requirement
 -> implementation location
 -> test coverage
 -> status: pass / partial / missing
```

Do not add objects or mechanisms simply because the architecture note mentioned them.

## Step 3 — measure the baseline honestly

Record at least:

- tables/schema count;
- project-owned code amount;
- what failure/recovery behavior exists;
- what is only semantic simulation vs true durable process recovery;
- what the SQLite baseline does cleanly;
- what would force us into a real orchestrator;
- any semantic compromise introduced by the generic `records` table.

The whole point of AUTO-0002 is to learn whether the semantic layer can remain project-owned while orchestration is replaceable.

## Step 4 — audit human-hold projection

Because of arXiv:2608.23642, do not count `held_for_adjudication` as successful merely because the system can pause.

Check whether the current projection actually gives a human enough situational awareness without reconstructing the full trace.

At minimum it should be possible to present:

- why interrupted;
- material decision;
- strongest support;
- strongest counterpressure;
- source/evidence navigation;
- uncertainty;
- downstream impact of each choice.

No fancy UI is required. CLI/Markdown is enough for the spike.

## Step 5 — keep operational policy separate

Ensure operational denial/retry semantics remain distinct from epistemic holds.

Do not build a real permission classifier yet.

## Step 6 — decide whether PR #64 has earned merge

If benchmark coverage is coherent and no serious semantic bug is found:

- document the measured baseline result;
- update PR #64 body;
- run/fetch exact-head CI;
- mark ready;
- merge;
- close Issue #63.

If important benchmark behavior is missing, fix only that behavior before merge.

## Step 7 — only after AUTO-0002

Open the next spike for orchestration substrate comparison **only if the baseline exposed a concrete need**.

Likely candidates:

```text
small project-owned controller + ledger
LangGraph + ledger
DBOS + ledger
Temporal + ledger
```

Restate remains credible service-oriented prior art.

A good next substrate experiment should run the **same semantic benchmark** through interchangeable controller adapters rather than redesigning the ledger per framework.

---

# 18. Things not to do next

- Do not merge manuscript PR #60 before John's harder feedback.
- Do not pay for another manuscript reader yet.
- Do not start DR-0003 just because more research is possible.
- Do not promote empirical claims from the Mitchell/Ghosh/Passi position paper without primary-source review.
- Do not select LangGraph/Temporal/DBOS because the README is attractive.
- Do not let a framework's checkpoint/message state become the semantic research ledger.
- Do not build a vector store before a retrieval requirement justifies one.
- Do not make source count a research-completion criterion.
- Do not make reviewer count a confidence score.
- Do not make human presence a validity certificate.
- Do not conflate operational authorization with epistemic adjudication.
- Do not erase failed attempts after successful retries.
- Do not fabricate missing historical receipts to make the benchmark cleaner.
- Do not turn the five practical questions into Framework 2.0.
- Do not reintroduce scalar claim confidence.
- Do not use Astra unless truly needed.

---

# 19. Useful exact refs at handoff

## Main

`041c2bc61afd6fbdb00cd292aaf0b76583c0cfb8`

AUTO-0001 merge commit / current main at handoff.

## Manuscript V1

PR #60  
branch `feat/edit-0003-full-manuscript-v1`  
head `ff65eb919b61558c040f6875d5070ef1365bbb77`  
state: open draft

## AUTO-0002

Issue #63  
PR #64  
branch `feat/auto-0002-semantic-spine-baseline`  
head `5032acbb8a030bdb8515fe3c971c4654f70737e8`  
state: open draft, mergeable  
CI run `34144134864` — Research Integrity — success

## AUTO-0001 frozen benchmark baseline

Historical baseline pinned inside fixtures:

`eb015ed9c5d59026725e1dd4cd981cd32c1390eb`

---

# 20. Recommended first message from the new agent

The new agent should **not** spend its first turn paraphrasing this whole file back to John.

A better first action is:

1. inspect current GitHub state;
2. read PR #64, Issue #63, the two benchmark JSON files, and the AUTO-0002 implementation/tests;
3. tell John whether the handoff state still matches reality;
4. continue the AUTO-0002 benchmark audit.

If the repo moved, prefer the repo over this snapshot.

---

# 21. Final orientation

The project has repeatedly produced the same meta-lesson:

> Do not confuse a convenient representation of the work with the work itself.

Examples:

- a prompt is not the whole AI-assisted work system;
- a context window is not durable project state;
- a source URL is not a resolved work/version/representation;
- a reviewer label is not verifier validity;
- a second model call is not independent evidence;
- a passing test is not the full requirement;
- a report is not the research state;
- a human approval click is not meaningful oversight;
- a workflow checkpoint is not the semantic ledger.

The autonomous product idea is promising precisely because it tries to preserve those distinctions while still giving the user something simple and product-shaped at the surface.

The user should see a clear workspace and useful report.

Underneath it, the system should retain enough inspectable state to answer:

```text
Why does this claim exist?
What exact evidence supports it?
What representation was actually read?
What did the reviewer actually see?
What failed along the way?
What changed?
What becomes stale if this source changes?
What can be reused instead of rerun?
What genuinely requires a human now?
```

That is the direction to protect.