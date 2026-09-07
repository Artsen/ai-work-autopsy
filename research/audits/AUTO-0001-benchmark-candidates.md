# AUTO-0001 — migration benchmark candidates

Status: **benchmark selected and frozen / no product code yet**  
Tracks: Issue #61  
Date: 2026-09-07

## Why freeze a historical loop first

The autonomous engine should not be judged only by whether it can produce plausible prose from a prompt.

Before selecting an orchestration substrate or writing product code, freeze a completed `ai-work-autopsy` lineage and ask a prototype to reproduce the important **state transitions and durable objects**.

This turns architecture claims into acceptance tests.

The ideal historical loop would contain all of:

```text
neutral research question
 -> discovery
 -> primary/source identity resolution
 -> atomic evidence extraction
 -> source-bounded evidence review
 -> candidate synthesis
 -> adversarial challenge
 -> adjudication / decision
 -> reader-facing publication artifact
```

No single existing run perfectly covers every layer. The closest candidate is DR-0002 -> REV-0010 -> REV-0011 -> REV-0012 -> DEC-0011.

---

# Candidate A — DR-0002 / DEC-0011 lineage

## Starting question

Issue #17 provides a bounded wheel-audit question:

> Which existing standards, papers, open-source systems, schemas, libraries, and research-compendium practices already solve parts of AI Work Autopsy's infrastructure problem well enough that we should adopt or adapt them rather than rebuild them ourselves?

This is a strong benchmark prompt because the desired outcome is not known from the question alone. The run can legitimately conclude `adopt`, `adapt`, `borrow`, `custom`, or `defer` for different capabilities.

## Historical lineage available

```text
Issue #17 / DR-0002 question
 -> 47 conceptual source families / intake packets
 -> 65 candidate EVDs
 -> REV-0010 source-bounded adjudication
 -> 66 reviewed EVDs after one split
 -> REV-0011 build-vs-borrow / claim-pressure synthesis
 -> proposed DEC-0011
 -> REV-0012 controlled blind + informed challenge
 -> adjudication-v1
 -> accepted DEC-0011
```

The source/evidence review explicitly kept architecture disposition separate from claim-support promotion. REV-0011 also recorded that no current canonical claim should gain a support/counterevidence edge merely from adjacency to the prior-art corpus.

## What this benchmark exercises well

- broad external discovery;
- source-family identity and crosswalks;
- rights/version/correspondence ambiguity;
- atomic evidence extraction;
- source-bounded review;
- synthesis without automatically turning every reviewed artifact into a claim edge;
- build-vs-borrow decisions;
- controlled adversarial challenge;
- adjudication that materially narrows the proposed decision;
- preserved raw review outputs;
- final accepted reader-readable decision with operating rules and reconsideration criteria.

## Why this should be the V0 base benchmark

It is the closest thing in the repository to the autonomous tool we are proposing: a neutral-ish infrastructure question becomes a source corpus, reviewed atomic records, synthesis, challenge, revision, and a durable output.

It also has enough failure pressure to expose weak architecture. A prototype that merely searches and writes a report will miss the important distinctions between:

- source candidate and reviewed evidence;
- evidence adjacency and canonical claim support;
- provenance capability and evidence validity;
- review output and accepted adjudication;
- proposed decision and accepted decision.

## Limitation

DEC-0011 is a **decision artifact**, not a general narrative research report. Therefore Candidate A is excellent for the semantic/provenance spine but does not by itself prove the publication layer can produce a conventional long-form report without widening claims.

Use a small publication fixture for that layer rather than corrupting the benchmark by pretending DEC-0011 is a normal report.

---

# Candidate B — EXP-0007 framework autopsy

## Historical lineage

The repository preserves:

```text
producer framework baseline
 -> blind stimulus
 -> blind framework result
 -> blind-vs-producer adjudication
 -> framework-autopsy final
 -> DEC-0009 retirement decision
```

## What it exercises well

- a meaningful adversarial/blind gate;
- producer-vs-challenger separation;
- willingness to kill a favored synthesis;
- retained failed/rejected framework history;
- decision propagation after criticism.

## Why it is not the base benchmark

It begins after the underlying source/evidence corpus already exists. It does not test source discovery, source resolution, or atomic evidence extraction.

Use it as a **challenge/adjudication fixture** for a later test suite, not the first end-to-end migration benchmark.

---

# Candidate C — EXP-0009 framework-blind evidence-selection stress test

## Historical lineage

EXP-0009 preserves:

- a sanitized blind corpus derived from reviewed EVDs;
- a blind inductive clustering condition;
- a separate external web-discovery condition;
- exact prompt/config/corpus hashes;
- web-search receipts;
- unblinding analysis;
- comparison against canonical claim/problem structure;
- selection-bias / ontology pressure.

## What it exercises well

- framework-blind organization;
- provenance-safe stimulus projection;
- context leakage controls;
- external discovery receipts;
- configuration/prompt reproducibility;
- comparison without pretending same-model calls are independent evidence.

## Why it is not the base benchmark

Its purpose is stress-testing selection/organization, not producing a complete evidence -> claim -> publication lineage.

Use it later as an **anti-contamination / discovery-bias fixture**.

---

# Candidate D — DR-0001 core evidence-gap mapping

## What it exercises well

DR-0001 is a strong discovery-stage artifact. It explicitly asks for primary evidence that could break or narrow the then-provisional framework, organizes six major gaps, prioritizes recent primary empirical work, and requires does/does-not-establish boundaries.

The audit log then spot-checks high-impact candidate claims against primary records and explicitly refuses to promote the Deep Research summary itself into project evidence:

```text
candidate -> primary PDF -> methods/results/locator verification -> source record -> EVD
```

## Why it is not the base benchmark

The preserved `research/deep-research/DR-0001-*` artifacts mainly represent discovery/intake and audit state. The later source/EVD/claim/manuscript lineage is distributed across the broader project rather than preserved as one clean DR-0001 run bundle.

Use DR-0001 as a **discovery-quality fixture**.

---

# Selection

## V0 base benchmark: DR-0002 -> DEC-0011

Candidate A is now frozen as the primary migration benchmark in:

```text
research/benchmarks/AUTO-0001-dr0002-semantic-v0.json
```

The separate publisher boundary is frozen in:

```text
research/benchmarks/AUTO-0001-publication-clm0004-v0.json
```

The fixtures pin the historical baseline commit plus exact Git blob identities for the material state-transition/review/publication artifacts.

Do **not** require a prototype to reproduce identical prose or identical model reasoning. Require it to reproduce the important semantic outcomes and state boundaries.

The historical benchmark is a reference trajectory, not an oracle transcript.

---

# Freeze packet for Candidate A

The frozen machine manifest references at least:

```text
Input / scope
  Issue #17 body / core question

Discovery / source intake
  DR-0002 source crosswalk
  DR-0002 build-vs-borrow intake
  source packets / exact reviewed representations where legally retainable

Evidence
  original candidate EVD set
  REV-0010 adjudication
  final 66 reviewed EVDs
  ingestion QA / summary

Synthesis
  REV-0011

Challenge
  REV-0012 config
  developer prompt
  blind stimulus
  informed appendix
  raw results
  adjudication

Decision / output
  DEC-0011
```

The manifest uses exact commit/blob identities rather than mutable path names alone.

Do not copy private or restricted source bytes into a public benchmark package when rights do not permit it; retain fingerprints/locators and use controlled local fixtures where necessary.

---

# V0 acceptance tests

A prototype passes the semantic migration benchmark only if all of the following hold.

## State construction

1. The research brief is frozen before discovery.
2. Search attempts and source candidates are preserved separately from accepted source objects.
3. Multiple representations of one source family can be resolved without counting them as independent evidence by default.
4. Evidence is extracted atomically with source representation + locator dependencies.
5. Source-bounded review can split, revise, reject, or accept an evidence candidate without rewriting history.

## Synthesis

6. Reviewed evidence does not automatically become support for an unrelated canonical claim.
7. The synthesizer can produce a build-vs-borrow decision while preserving evidence that is merely adjacent/background.
8. Counterpressure and limitations survive synthesis rather than disappearing because a recommendation was chosen.

## Challenge / adjudication

9. The candidate decision can be challenged under a frozen review packet.
10. The review result remains distinct from the adjudication.
11. Accepted objections can narrow the decision while preserving the pre-review candidate and raw review output.
12. Two same-model review conditions are represented as provenance-distinct calls, not independent evidence sources.

## Failure / durability

13. Injected search/fetch/model failure creates a failed ExecutionAttempt, not an empty successful result.
14. The run resumes from durable state without overwriting the failed attempt.
15. `budget_exhausted` / `iteration_exhausted` cannot satisfy the `complete` gate.

## Dependency / revision

16. If one reviewed EvidenceRecord is deliberately superseded in the fixture, only dependent synthesis/decision/publication objects become stale.
17. Unaffected evidence and source work are reused rather than rerun.
18. The engine can explain the stale path in both directions.

## Output

19. The final decision artifact is generated from accepted state, not directly from raw search notes.
20. A reader can navigate from a material decision statement back to the evidence/source records that informed it.

---

# Publication-layer companion fixture

Because DEC-0011 is not a normal report, the publication fixture uses accepted CLM-0004 plus its five supporting EVDs and the historical Section 5 prose/support audit.

It tests only:

```text
accepted ClaimRecord
 + supporting/counterevidence/caveats
 -> publisher
 -> prose span + citations
 -> claim-widening checker
```

The historical manuscript wording is **not** a gold prose answer. The gold-ish properties are semantic containment, traceability, and selective stale/regeneration behavior.

Do not turn this into a second full research benchmark.

---

# Human-gate boundary

The benchmark does **not** freeze the placement of human intervention as a methodological truth.

V0 starts with material unresolved claim adjudication as a default human gate because it is a useful prototype pressure point. That is explicitly a testable allocation hypothesis documented in:

```text
research/audits/AUTO-0001-human-escalation-hypothesis.md
```

The benchmark may justify moving, splitting, removing, or adding gates.

---

# Decision this note does not make

This benchmark selection does **not** select:

- LangGraph;
- Temporal;
- DBOS;
- Restate;
- SQLite/Postgres;
- a vector database;
- a scholarly metadata provider;
- a model/provider;
- a UI framework.

The benchmark exists precisely so those choices can be compared against the same required behavior.
