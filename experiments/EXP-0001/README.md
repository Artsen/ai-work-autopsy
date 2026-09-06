# EXP-0001 — Methodology cost / value

## Question

Does the project's extra epistemic machinery prevent enough important error or rework to justify its burden?

This experiment is allowed to answer **no**.

## V1 — historical claim-run observations

The existing `runs/CLM-0002-method-cost.md` through `CLM-0005-method-cost.md` are V1 observations.

They were useful for recording concrete catches, external-call count, and some manual burden, but they often lack prospectively measured focused human time, synchronization time, and metered model/token cost. Those missing values remain missing. Do not reconstruct them from chat or Git timestamps.

## V2 — prospective instrumentation

V2 is defined in [`protocol-v2.md`](protocol-v2.md).

New substantial runs should begin from [`RUN_TEMPLATE_V2.md`](RUN_TEMPLATE_V2.md) **before substantive execution**.

V2 separates:

- focused human time from wall-clock time;
- direct/model/tool cost from call counts;
- novel material catches from repeated criticism;
- false-positive adjudication burden from useful review;
- observed rework from inferred avoided rework;
- stale-state catches from methodology-induced breakage;
- measured facts from unknown counterfactuals.

The intended first major V2 application is the framework-blind evidence-selection stress test in Issue #12.

## Interpretation discipline

Do not report a single ROI number unless the cost and benefit inputs are genuinely commensurable.

Prefer component-level conclusions such as:

- `blind review earned its measured burden on this run`;
- `the second same-model review added no novel material catch at measurable extra cost`;
- `deterministic integrity checks caught stale state cheaply`;
- `human adjudication burden was not measured, so overall value remains unresolved`;
- `the full process is too expensive for routine low-risk work`.

That last result is a success condition for the experiment if the measurements support it.
