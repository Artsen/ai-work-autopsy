# EXP-0006 — Adjudication of CLM-0005 blind external review

```yaml
experiment: EXP-0006
claim: CLM-0005
status: complete
producer_review: REV-0007
external_review: experiments/EXP-0006/results/blind-01-gpt-5.6-high.md
external_verdict: revise
project_adjudication: revise
novel_material_objections_vs_producer: 1
novel_minor_objections_vs_producer: 0
adjudicated_at: "2026-09-05"
```

## Bottom line

The blind critic converged with the producer on the central substantive problem:

> **Observed heterogeneity does not by itself provide a reliable prospective allocation rule.**

It also found one material wording/scope defect the producer had not isolated clearly enough:

> **The frozen phrase `uniform productivity intervention` is too narrow for a claim supported materially by correctness, diagnostic-quality, and policy-performance outcomes.**

That is counted as **one novel material external catch** because fixing it changes the empirical scope of the claim, not merely its style.

No informed duplicate is warranted. The blind review resolved the ordinary claim-quality question and did not create a context-contamination ambiguity.

## Objection comparison

### 1. Prospective allocation overreach — VALID, NOT NOVEL

Blind critic:
- says `when, where, and for whom` is stronger than most of the packet;
- distinguishes experimentally validated policy comparison from post-outcome heterogeneity;
- recommends treating allocation as a test-and-measure discipline rather than implying correct ex-ante prediction.

Producer baseline already said:
- heterogeneity is not a router;
- task fit can become circular hindsight;
- allocation should remain a hypothesis to test and revise;
- the packet does not establish a generally reliable prospective allocation method.

Adjudication: **material, validated, repeated confirmation rather than a new catch.**

### 2. `Productivity` outcome-scope mismatch — VALID, NOVEL MATERIAL CATCH

Blind critic notes that the claim says `uniform productivity intervention`, while major supporting outcomes include:

- correctness in EVD-0002;
- policy/system performance in EVD-0020;
- diagnostic quality in EVD-0021.

The producer critique attacked allocation inference, task-fit circularity, worker heterogeneity, measurement, duplication, normativity, and model/time dependence, but did not clearly identify this mismatch between the noun `productivity` and the evidence actually synthesized.

Adjudication: **material and novel.** Final wording should use `effects`, `performance`, or similarly broader language.

### 3. Worker experience is not a portable moderator — VALID, NOT NOVEL

Blind critic correctly separates:
- EVD-0004, which directly reports a skill/experience gradient in customer support;
- EVD-0003, which studies experienced developers but does not compare experience levels within that study.

Producer baseline already warned against deriving a generic novice/expert rule and noted the two settings differ substantially.

Adjudication: **valid but already covered.**

## What the evidence supports

The packet supports three layers with different strength.

### Direct empirical layer

AI outcomes differed in the reviewed settings:

- neighboring task classes inside one consulting study produced opposite-direction effects;
- a large customer-support deployment showed sharply heterogeneous productivity gains by worker experience/skill;
- experienced developers in one real-task RCT were slower with AI despite expecting and perceiving speedups;
- structured fact-checking and radiology studies showed that routine direct assistance was not always superior to alternative allocations.

### Cross-study synthesis

A favorable AI result in one task, worker group, or workflow should not be assumed to generalize automatically to a neighboring one.

This is stronger than `AI sometimes works and sometimes doesn't` because the packet contains observed heterogeneity across several different allocation dimensions and includes within-study reversal plus explicit policy comparisons.

### Practitioner policy

Treat AI deployment/allocation as an **empirically testable and revisable decision**.

This is an evidence-informed operating rule, not a claim that the packet supplies a universal prospective router.

The discipline becomes operational when it requires:

1. state the candidate allocation/assistance policy;
2. compare it with relevant alternatives where feasible;
3. measure the outcome that actually matters rather than relying on perceived benefit;
4. revise the allocation when observed performance contradicts the hypothesis;
5. re-evaluate as models, tasks, and workers change.

## Relationship to CLM-0002

Do **not** merge CLM-0005 into CLM-0002.

`CLM-0002` says routine direct human-AI assistance was not uniformly superior to alternative arrangements in the reviewed experiments.

`CLM-0005` is broader and earns separate existence if narrowed correctly:

- heterogeneous effects appear across neighboring tasks, workers, and workflows;
- perceived benefit can diverge from measured benefit;
- therefore cross-setting generalization is unsafe and deployment should remain testable/revisable.

CLM-0002 is primarily about **interaction/allocation mode**. CLM-0005 is about **conditionality and empirical reassessment of AI use itself**.

## Required claim changes

1. Replace `uniform productivity intervention` with broader `uniform effect` / `uniform performance intervention` language.
2. Replace any implication that competent users can simply know `when, where, and for whom` in advance with an explicit test-and-measure allocation discipline.
3. Keep the worker-experience result scoped to its studied deployment; do not infer a universal novice/expert targeting rule.
4. Preserve the distinction between direct evidence, cross-study generalization warning, and project operating policy.
5. Keep CLM-0005 separate from CLM-0002, but state the boundary.

## Recommended final claim

> **AI should not be assumed to have uniform effects across tasks, workers, or workflows. In the reviewed evidence, outcomes differed across neighboring consulting tasks, worker experience levels in customer support, experienced software-development work, and alternative automation/assistance policies. These findings support treating AI deployment as a task-, worker-, and workflow-specific hypothesis that should be tested, measured, and revised rather than assuming benefits generalize automatically from another setting. They do not establish a universal allocation rule or show that the best allocation can always be identified in advance.**

## EXP-0006 result

This one-blind-review design worked as intended:

- the external critic reproduced the main producer concern without access to the project's preferred CHOOSE framing;
- it added one novel material scope correction;
- it did not create a reason for an informed duplicate;
- the output is useful enough to justify this external call under EXP-0001.

The strongest methodological lesson is simple:

> **A critic can add value even when it agrees with the producer, if it changes the claim boundary rather than merely adding another vote.**
