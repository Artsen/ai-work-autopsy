# Support audit — Section 4: Having the information is not the same as using it

Status: **producer semantic-drift / support audit**

Draft audited: `manuscript/drafts/04-having-information-is-not-using-it-v0.md`

Primary support:

- `research/claims/CLM-0003-context-capacity-is-not-grounding.md`
- `research/evidence/EVD-0010-lost-in-middle.md`
- `research/evidence/EVD-0024-noisy-context-degradation.md`
- `research/evidence/EVD-0025-noisy-agentic-amplification.md`
- `research/evidence/EVD-0026-stale-memory-invalidation.md`
- `experiments/EXP-0004/adjudication/final.md`

Project-method example:

- EXP-0009 discovery/adjudication finding that the Cui source was already represented as a candidate source but absent from the reviewed EVD set.

That example is evidence about **this project's process**, not external empirical support for CLM-0003.

## Central thesis

The chapter's warranted empirical core is:

> Information being available, retained, or retrieved should not be treated as equivalent to reliable use of the relevant and current information.

The supporting studies represent several different empirical objects. The chapter must not turn them into one measured `context quality` variable or one causal mechanism.

## Section-by-section audit

### Known but unintegrated project example

Supported as project history by EXP-0009 / Issue #24 intake history.

The prose correctly states that Cui was already represented in the repository but had not been converted into reviewed EVD evidence when the external-discovery condition surfaced it again.

Boundary preserved:

- this is a project-method illustration of `available != integrated into the synthesis path`;
- it is not used as external evidence that all knowledge bases fail this way.

### Long-context position / capacity

Directly supported by EVD-0010.

Preserved facts:

- multi-document QA and key-value retrieval performance varied with relevant-information position;
- a U-shaped positional pattern was often observed;
- one open-domain retrieval case showed marginal gains after saturation despite adding more documents;
- evaluated models included older generations such as GPT-3.5-Turbo and Claude 1.3.

The prose does **not** claim that current frontier systems necessarily reproduce the same positional curve.

`Capacity is not evidence of uniform use` is an evidence-bounded synthesis, not a benchmark metric.

### Plausible distractors / noisy context

Directly supported by EVD-0024.

Preserved facts:

- NoisyBench spans 11 datasets;
- noise includes random documents, irrelevant chat history, and hard-negative distractors;
- the authors report performance drops reaching up to 80% in evaluated conditions;
- constructed noise is not equated with naturally accumulated workplace context.

The chapter correctly refuses the invalid inference `more context is bad`.

The practitioner statement that context composition matters is a design consequence supported more directly than any specific curation algorithm.

### Agentic noisy-condition degradation

Supported by EVD-0025, with an important dependence caveat.

Preserved:

- several tested agentic/tool-using workflows that improved clean-condition performance performed worse than their underlying reasoning-model baselines under noisy conditions;
- propagation, overtrust, and contaminated routing remain author interpretations / explanatory mechanisms rather than one isolated causal mechanism proven by this claim;
- EVD-0024 and EVD-0025 come from the same NoisyBench source and are **not independent replications**.

The draft says `adding workflow machinery does not guarantee bad state gets corrected before it spreads`. This is a bounded non-entailment, not a claim that agents generally amplify errors.

### Persistent memory / state resolution

Directly supported by EVD-0026.

Preserved facts:

- STALE contains 400 expert-validated implicit-conflict scenarios and 1,200 queries;
- evaluated systems often retrieved updated evidence while still accepting stale premises;
- the best evaluated model achieved 55.2% overall benchmark accuracy;
- 55.2% is not presented as a production memory failure rate.

The chapter correctly distinguishes retrieval from successful state resolution.

### Availability / retrieval / retention / resolution decomposition

This four-way distinction is **editorial/practitioner synthesis**, not a newly validated four-stage framework.

It is acceptable because the categories identify different questions already present in CLM-0003 and the represented project workflow:

- access/availability;
- retrieval into task context;
- persistence/retention;
- arbitration when state conflicts.

The draft does not claim exhaustiveness, order, or universal causal sufficiency.

### Long-running project-state transfer

Risk controlled.

The external EVD packet does not study longitudinal real-world project state directly. The prose says so explicitly.

The manuscript may use the project's own repository as an illustrative field example, but it must not describe CLM-0003 as direct field evidence for Git repositories, ChatGPT Projects, or enterprise knowledge bases.

### Provenance and supersession

Architecture boundary preserved.

The chapter says provenance can make dependencies/state lineage inspectable and supersession can help project workflows distinguish historical from current authority.

These are project engineering choices motivated by the represented failure modes. The external studies do **not** validate the repo's exact provenance, source-state, decision, or invalidation architecture.

The draft explicitly states that the evidence supports failure modes more directly than remedies.

## Risks checked

### `More context is bad`

Controlled.

The chapter explicitly allows more context to help when it adds relevant usable information.

### One umbrella mechanism

Controlled.

Position sensitivity, plausible distractors, agentic noisy-condition degradation, and persistent-memory conflict remain distinct empirical manifestations.

### Independent-evidence inflation

Controlled.

EVD-0024 and EVD-0025 are explicitly identified as dependent findings from one NoisyBench source.

### Project-state overreach

Controlled.

The manuscript distinguishes external benchmark evidence from project-method examples.

### Remedy overclaim

Controlled.

Selection, ordering, invalidation, provenance, and supersession are presented as possible/design responses rather than one experimentally validated bundle.

### Hidden framework / style regression

Controlled.

The availability/retrieval/retention/resolution labels are described as different questions, not a sequence or exhaustive ontology. The draft uses the revised `VOICE.md` style rules and avoids repeatedly denying framework status.

## Audit result

**PASS.**

The draft remains within CLM-0003 and its adjudicated evidence boundaries.

No new empirical claim is required.

No paid isolated reader review is warranted. The next manuscript-level reader test should wait until additional chapters materially change the full argument.
