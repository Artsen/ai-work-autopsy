# EXP-0001 V2 — Prospective methodology-cost protocol

## Purpose

EXP-0001 asks an economic question, not a ritual-compliance question:

> **Does the extra research/autopsy machinery prevent enough important error or rework to justify its burden for this class of work?**

V1 recorded useful catches and some observable burden, but often knew little more about cost than model-call count and human copy/paste steps. V2 exists to make the missing cost visible **prospectively** without inventing precision after the fact.

A valid result is that the methodology is too expensive, that a component adds no marginal value, or that measured cost remains too incomplete to support an ROI claim.

## Core rule: unknown is data

Do not reconstruct focused labor from conversation timestamps, Git commit timestamps, wall-clock elapsed time, or memory after the run.

For every cost field, distinguish:

- `measured` — prospectively captured with a stated method;
- `known_zero` — the activity genuinely did not occur;
- `unknown` — it may have occurred but was not measured;
- `not_applicable` — outside the run boundary.

Never silently convert `unknown` to zero.

## Unit of observation

A V2 run is attached to one bounded piece of work: for example one claim synthesis, one evidence-selection experiment, one decision audit, or one substantial research batch.

Before substantive work begins, freeze:

1. the **target**;
2. the **run boundary** — what work is counted and what prior sunk work is excluded;
3. the **cheaper comparison workflow** relevant to the target;
4. the **method components** whose marginal burden/value may be evaluated.

Do not choose the cheaper comparison workflow after seeing which components found useful problems.

## Recommended cheaper-workflow baseline

There is no universal baseline. A run must name its own. For ordinary claim work, a reasonable default candidate is:

> one synthesis pass using the already-reviewed evidence packet + deterministic ledger/integrity checks + one final human acceptance pass, with no extra blind/informed model reviewer.

For framework-blind discovery or other research-selection tasks, this default may be nonsensical. Define a task-appropriate cheaper workflow before execution instead.

The baseline is a comparison target, not a claim that its counterfactual outcome is directly observable.

## Cost capture

### 1. Focused human time

Record active human sessions only. A session must have:

- `phase`;
- `started_at` and `ended_at` or a directly measured duration;
- `minutes`;
- `capture_method`;
- optional note on interruption/exclusion.

Allowed phase labels for V2:

- `synthesis` — human reasoning/writing that materially shapes the target;
- `review_adjudication` — reading objections/evidence and deciding what survives;
- `maintenance_sync` — bookkeeping, repo synchronization, fixing methodology-induced state drift;
- `execution_bridge` — copy/paste, terminal commands, moving artifacts between otherwise disconnected tools;
- `support_lookup` — later retrieval of support/provenance needed to answer a concrete question;
- `other` — allowed only with an explanation.

If the AI performed the substantive synthesis while the human only executed commands, do not relabel command time as human synthesis.

### 2. Model/tool execution cost

For every externally metered call or paid operator action, preserve where available:

- provider/tool;
- model/configuration;
- call count;
- input/output/total tokens or equivalent usage unit;
- direct billed/estimated marginal cost if actually available;
- receipt/run ID;
- whether cost is measured, externally estimated, fixed-subscription/unallocated, or unknown.

Do not fabricate per-call dollar cost for ChatGPT UI activity when the product does not expose one. Fixed subscription cost may be noted separately but should not be arbitrarily allocated across calls unless a prospective allocation rule was frozen.

Paid local operators such as Astra should be recorded as their own cost event when used. `Astra was avoided because the task was executable through GitHub` is a legitimate design note, not a zero-dollar Astra event.

### 3. Mechanical burden

Record counts where they are genuinely observable and relevant:

- manual copy/paste transfers;
- user-run command blocks;
- external model calls;
- retries/replacement calls, distinguished from valid planned trials;
- commits/PR synchronization events caused by the methodology;
- deterministic checks executed.

Counts are burden indicators, not substitutes for time or money.

## Value and failure capture

### 1. Error/catch events

Every material catch should be recorded separately with:

- short description;
- materiality: `material | minor`;
- target artifact/state;
- first detector/component;
- evidence that the detector was first;
- resulting change, if any;
- whether the catch was novel relative to earlier components.

Do not count repeated restatements of the same underlying problem as multiple catches.

### 2. False-positive review burden

Record objections or alerts that required adjudication but produced no change because they were unsupported, immaterial, duplicates, or already handled.

For each, record the source component and disposition. If adjudication time was prospectively measured, attach it; otherwise time remains unknown.

A reviewer that finds one useful issue and ten expensive false positives is not summarized as simply `found one error`.

### 3. Rework

Separate:

- `observed_rework_caused` — actual additional work triggered by the methodology;
- `observed_rework_from_detected_failure` — actual rewriting/fixing after a valid catch;
- `avoided_rework_inference` — a counterfactual claim that catching something early likely prevented later work.

Only the first two are directly observed. `avoided_rework_inference` must include a basis and may remain `unknown`.

### 4. Stale-state incidents

Record stale/inconsistent state events that were:

- detected;
- prevented by a deterministic gate;
- escaped and discovered later.

Bind the event to concrete artifacts/checks when possible. Do not turn every CI failure into a methodology success; distinguish a genuine stale-state catch from a bug introduced by the methodology itself.

### 5. Later retrieval/support value

When a later task reuses the ledger, append an event prospectively:

- what support/provenance was needed;
- focused lookup minutes;
- whether the ledger resolved it;
- whether additional source reopening/research was required.

Do not estimate hypothetical lookup savings without a comparison observation.

## Marginal-value attribution

The preferred unit is the **underlying criticism or failure**, not reviewer count.

For each catch, identify the first component that surfaced it. Later reviewers that repeat the same problem may add confidence or wording detail, but they do not create a second novel catch by default.

When judging whether the cheaper workflow plausibly would have caught an issue, use:

- `yes` — it was already surfaced by a component included in the frozen cheaper baseline;
- `no` — it was first surfaced by an excluded component and there is concrete run evidence the baseline completed without it;
- `unknown` — the counterfactual cannot be established.

Do not use model intuition alone to upgrade `unknown` to `no`.

## End-of-run reporting

Do **not** force all costs and benefits into a single ROI number unless the inputs are genuinely commensurable.

A V2 conclusion should report at least:

- measured human minutes by phase;
- human-time fields that remain unknown;
- metered model/tool usage and known direct cost;
- mechanical burden counts;
- material/minor novel catches by component;
- false-positive adjudications;
- observed rework caused and resulting from valid catches;
- stale-state catches/escapes;
- any later support-lookup observations available at that time;
- counterfactuals that remain unknown;
- whether each extra method component appears to have earned, failed to earn, or has insufficient evidence to judge its marginal burden.

The summary language should be `earned its measured burden`, `did not earn its measured burden`, or `insufficient cost/value measurement`, not an invented universal ROI claim.

## No retrospective repair of V1

The four existing CLM-0002 through CLM-0005 V1 cost logs remain historical. Missing focused time/token cost in those records is a limitation, not a data-cleaning task.

V2 begins with the next major prospectively instrumented research batch.

## First intended V2 application

Issue #12's framework-blind evidence-selection stress test is the intended first major V2 application unless project sequencing changes before that experiment is frozen.
