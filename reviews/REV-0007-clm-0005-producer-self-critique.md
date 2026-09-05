# REV-0007 — CLM-0005 producer self-critique

```yaml
id: REV-0007
status: complete
subject: CLM-0005
reviewer: "GPT-5.6 Sol, same producing project conversation"
independent: false
result: revise
reviewed_at: "2026-09-05"
```

## Verdict

`revise`

The evidence strongly supports **heterogeneous AI effects** and weakens blanket assumptions that AI use is uniformly beneficial across neighboring tasks, workers, and workflows.

The frozen claim goes one step further:

> because effects differ, deciding when/where/for whom to use AI is part of competent AI use.

That is a reasonable practitioner inference, but the packet does not yet establish a generally reliable **prospective allocation method**. The danger is replacing `prompt better` with a slightly more sophisticated tautology: `use AI where it helps.`

## Material objections

### HETEROGENEITY_IS_NOT_A_ROUTER

The packet shows variation in outcomes more directly than it shows how to predict the best allocation before the work happens.

- EVD-0001/0002 show positive and negative results on tasks deliberately selected as inside/outside the studied GPT-4 frontier.
- EVD-0004 shows heterogeneous gains by worker experience in one customer-support deployment.
- EVD-0003 shows a negative productivity result for experienced developers in familiar repositories.
- EVD-0020/0021 test concrete allocation policies in structured domains.

These support skepticism toward blanket-use policies. They do not jointly yield a general decision rule that tells a user prospectively which task belongs to the human, the model, or a combined workflow.

### `TASK FIT` CAN BECOME CIRCULAR

`Task fit` sounds predictive, but it can collapse into hindsight:

> The task was inside the frontier because AI did well; outside because AI did badly.

EVD-0001/0002 are useful because the study deliberately selected distinct task classes and measured opposite effects. But the practical problem remains **frontier identification**: real users often do not know in advance where the current model's capability boundary lies.

The final claim should not imply that `fit` is an easily observable feature rather than a hypothesis to test.

### EXPERIENCE_HETEROGENEITY_IS_NOT_A_UNIVERSAL TARGETING RULE

EVD-0004 reports much larger gains for novice/lower-skill support agents and minimal impact for the most experienced workers in that setting.

That does not justify a generic rule such as `give AI to novices, not experts`.

EVD-0003, meanwhile, involves highly experienced developers and a negative time result, but the tasks, tools, familiarity, and domain differ completely from customer support.

The common point is **effect heterogeneity**, not one experience-based allocation policy.

### EVD-0003 SUPPORTS MEASUREMENT MORE DIRECTLY THAN ALLOCATION

The developer RCT is excellent evidence against trusting subjective productivity impressions: participants expected and perceived speedups while measured completion time increased.

It is weaker direct evidence for task allocation because it compares AI-allowed versus AI-disallowed work in one setting rather than evaluating a prospective router.

Its strongest contribution to CLM-0005 may be:

> allocation hypotheses need measurement because users can misjudge whether the allocation helped.

### CLM-0002 DUPLICATION RISK

EVD-0020 and EVD-0021 already support CLM-0002:

> routine direct assistance was not uniformly superior to alternative arrangements.

CLM-0005 earns its own existence only if it makes the broader heterogeneity point:

- variation across neighboring tasks;
- variation across worker experience;
- variation across professional workflow;
- and the resulting need to treat AI use as a conditional hypothesis rather than a universal default.

If it merely restates `sometimes automate, sometimes collaborate`, merge it into CLM-0002.

### `COMPETENT AI USE` IS NORMATIVE

None of these studies operationalizes `competence`.

The phrase is acceptable as the project's practitioner interpretation only if the evidence layer remains explicit:

1. **empirical:** AI effects were heterogeneous in the reviewed settings;
2. **inference:** blanket generalization from one success is unwarranted;
3. **project policy:** make allocation explicit and measure whether it worked.

Do not present step 3 as if it were an experimental outcome.

### MODEL/TIME DEPENDENCE MATTERS

The Jagged Frontier and METR findings are tied to specific model/tool eras.

A task that was outside GPT-4's frontier may not be outside a later model's. Early-2025 coding results can become stale quickly.

That does not kill the heterogeneity principle, but it makes **continuous reassessment** more defensible than a static task taxonomy.

## What survives

The packet strongly supports:

- AI benefit should not be assumed uniform across tasks merely because neighboring tasks benefited;
- the same experiment can contain both substantial gains and meaningful harm depending on the task;
- worker-level gains can be highly heterogeneous in at least one large workplace deployment;
- experienced users can misperceive whether AI improved productivity;
- selective automation/routing can compete with blanket direct assistance in structured settings;
- observed AI value is conditional enough that measurement at the task/workflow level matters.

## Candidate narrower wording

> **AI assistance should not be assumed to have uniform value across tasks, workers, or workflows. In the reviewed evidence, effects differed across neighboring consulting tasks, worker experience levels, experienced software-development work, and alternative automation/assistance policies. These findings support treating AI use as a conditional allocation hypothesis that should be chosen and measured for the task rather than generalized from success in another setting. They do not establish a universal method for identifying the best allocation in advance.**

That is stronger than `AI sometimes helps and sometimes hurts` because it ties heterogeneity to a concrete workflow obligation: **allocation must remain testable and revisable**.

## Framework consequence

`CHOOSE` is surviving less as a one-time first step and more as an ongoing **allocation hypothesis**.

That would fit the pattern already emerging:

- `COLLABORATE` is one allocation mode, not a maturity stage;
- `VERIFY` is a property-to-check matching problem, not a staircase;
- `GROUND` and `COMPOUND` cross prompt/state boundaries;
- `CHOOSE` may need to become `ALLOCATE`, `ROUTE`, or `SELECT + MEASURE` rather than a verb you do once before prompting.

Do not rename the framework yet. Let the fifth claim and the framework autopsy earn that change.

## Why the frozen claim stays frozen

A fresh blind critic should see the original wording, not this narrower version.

The useful external question is whether it independently catches the gap between **heterogeneous observed effects** and **prospective allocation competence**, and whether it finds a reason CLM-0005 should be merged into CLM-0002 instead of surviving as a separate claim.
