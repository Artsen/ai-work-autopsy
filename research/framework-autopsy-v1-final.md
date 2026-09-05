# Framework Autopsy V1 — Final disposition

Date: 2026-09-05

Status: **completed**

This document is the post-blind-review synthesis. The pre-review producer baseline remains frozen in `research/framework-autopsy-v1.md`.

## Decision

> **Retire `CHOOSE -> GROUND -> COLLABORATE -> VERIFY -> COMPOUND` as the project's organizing model.**

The five verbs remain part of project history. They generated useful questions and helped organize the first research batch. They no longer deserve to be presented as five peer top-level constructs or as a sequence.

This is an ontology decision, not a declaration that the underlying concerns are false or useless.

## Why the original model is being retired

The producer autopsy and one blind GPT-5.6 High critic independently converged on the same structural problems.

### 1. The arrow-chain is misleading

The evidence and project decisions now imply feedback rather than stage progression:

- allocation is revisable rather than a one-time first step;
- collaboration is one allocation mode, not the next stage;
- information/state matters before, during, and after model execution;
- evaluation can trigger escalation, reallocation, or changes in information state;
- deployment outcomes should feed future policy rather than terminate in a final `COMPOUND` stage.

### 2. COLLABORATE no longer earns peer status

`CLM-0002` and `DEC-0004` leave collaboration as an important possible mode, but not a distinct top-level control surface. The practical decision is already owned by allocation: human-only, AI-only, direct assistance, sustained collaboration, delegation, routing, escalation, or another arrangement.

### 3. COMPOUND no longer earns peer status

The useful content inside COMPOUND split apart:

- durable context/state, provenance, freshness, supersession, and stale-memory handling belong to information/state management;
- measuring outcomes and revising policies belongs to feedback/adaptation.

The current evidence gives stronger support to the **risks of unmanaged retained state** than to a universal positive principle that preserving more structured state produces enough net benefit to deserve its own top-level competency.

### 4. The evidence clusters differently

Across the first five supported claims, the most stable control problems are closer to:

- **allocation/configuration** — who/what does the work and under what arrangement;
- **information/state conditioning** — what relevant/current information and state the work receives and how conflicts/staleness are resolved;
- **artifact assurance/evaluation** — what property matters and what observation/check can validly establish it;
- **deployment measurement/revision** — whether the chosen workflow actually improves the desired local outcome and what should change next.

Whether the last two deserve one parent or two remains unresolved.

## Kill-criteria result

The original model satisfies enough of its own whole-framework kill criteria to retire it:

- **simpler model:** triggered;
- **evidence clusters differently:** triggered;
- **non-operationality at the five-box level:** substantially triggered because COLLABORATE duplicates allocation and COMPOUND crosses information-state and adaptation boundaries;
- **tautology:** still a material risk, though not the primary reason;
- **no outcome value:** not yet established either way;
- **own experiments:** structural revisions repeatedly undermined the chain interpretation, though EXP-0007's bounded critic was not given enough field detail to adjudicate this criterion directly.

The rules said one sufficient kill criterion was enough. We have more than one.

## What survives

### Allocation survives

The surviving rule is not `choose correctly at the start`.

It is closer to:

> **Make the human/AI allocation explicit enough that it can be wrong, measured, and changed.**

`ALLOCATE` is a better candidate label than `CHOOSE`, but the replacement ontology remains provisional.

### Information/context/state control survives

`CLM-0003` supports the distinction between information being available and information being reliably used. Prompt context, retrieved evidence, intermediate state, and persistent memory should not be treated as the same experimental object, but they do share a parent control problem around what state conditions the work.

The producer called this candidate `STATE`; the blind critic proposed `CONDITION`.

No name is accepted yet.

### Artifact verification/evaluation survives

`CLM-0001` and `CLM-0004` support a distinct question:

> **What are we trying to establish, and what does this check actually observe or prove?**

This concern remains separate from allocation and information conditioning.

### Deployment measurement/revision emerges

`CLM-0005` implies a feedback function that the original framework handled badly: actual deployment outcomes should be measured, and the allocation/workflow should be revised when evidence contradicts the hypothesis.

The producer proposed a separate `ADAPT` concern. The blind critic instead placed deployment measurement/revision inside `EVALUATE` and fed the result back into allocation/conditioning.

That disagreement remains intentionally unresolved.

## Replacement candidates

### Producer candidate

- `ALLOCATE`
- `STATE`
- `EVALUATE`
- `ADAPT`

### Blind critic candidate

- `ALLOCATE`
- `CONDITION`
- `EVALUATE`

with `EVALUATE` containing both artifact assurance and deployment-level measurement/revision, and feedback changing allocation/conditioning.

## Why we are not choosing between 3 and 4 yet

The original framework is dead enough. The replacement is not alive enough.

A second critic over the same five-claim packet would mostly amount to framework design by majority vote. The stronger next test is upstream and framework-blind:

- cluster a representative evidence corpus without exposing the old or proposed ontology;
- run literature discovery from the core project question without framework-derived search terms;
- compare the resulting control problems against both replacement candidates.

That work is tracked in Issue #12.

## Historical status of the five verbs

The original shorthand should now be presented as:

> **the project's first research scaffold**

not:

> **the project's current framework**.

That distinction matters. The scaffold was useful precisely because it generated hypotheses that later became capable of killing the scaffold.

## Best current description

The project does not currently have a settled three-, four-, or five-stage AI-work framework.

It has a growing set of evidence-backed **control problems** around allocation, information/state, evaluation, and feedback, plus an inspectable method for changing those categories when the evidence stops fitting them.

That is currently a stronger contribution than preserving a tidy diagram.

## Provenance

- Producer baseline: `research/framework-autopsy-v1.md`
- Blind stimulus: `experiments/EXP-0007/stimuli/blind-v1.md`
- Blind raw result: `experiments/EXP-0007/results/blind-01-gpt-5.6-high.md`
- Adjudication: `experiments/EXP-0007/adjudication/blind-vs-producer.md`
- Experiment record: `experiments/EXP-0007-framework-autopsy.md`
- Final decision: `decisions/DEC-0009-retire-five-verb-framework.md`
