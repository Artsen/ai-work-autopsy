# EXP-0008 — Validate an API harness for controlled reviewer experiments

```yaml
id: EXP-0008
status: completed
title: "Validate an API harness for controlled reviewer experiments"

question: >
  Does a stateless OpenAI Responses API harness provide materially better control and instrumentation for blind/informed
  reviewer experiments without silently being treated as equivalent to the prior ChatGPT UI reviewer configuration?

related_decisions:
  - DEC-0010
related_claims:
  - CLM-0001

conditions:
  historical_ui_blind: >
    Use archived blind outputs from a completed prior reviewer-context experiment as a reference configuration. Do not rerun
    them merely to manufacture another comparison unless needed.
  historical_ui_informed: >
    Use the matching archived informed outputs from the same completed experiment as a reference configuration.
  api_blind: >
    Fresh stateless Responses API calls receive only the invariant reviewer developer message and frozen blind stimulus.
    No Conversation object, no previous_response_id, no tools, and store=false.
  api_informed: >
    Same API configuration and invariant developer message as api_blind, but the controlled project/producer context appendix
    is added to user content. Do not change instruction authority merely because the run is informed.

controls:
  - "Use one committed frozen stimulus from a completed experiment, preferably one that already has matched blind/informed UI runs."
  - "Do not use a new unresolved claim for harness validation; avoid changing project conclusions while validating instrumentation."
  - "Use the same requested API model and reasoning configuration across API conditions."
  - "Start with gpt-5.6-sol at reasoning effort high if available to the user's account; record any fallback rather than silently substituting."
  - "Do not use ChatGPT memory, project context, Conversations API state, previous_response_id, web search, file search, or other tools."
  - "Use store=false for fresh experimental calls."
  - "Run repeated trials per API condition so stochastic reviewer variation is visible rather than hidden by one sample."
  - "Do not require exact output reproduction; compare substantive objections and material changes."
  - "Treat UI and API as different reviewer configurations unless evidence supports stronger comparability."

initial_trial_count:
  api_blind: 5
  api_informed: 5

metrics:
  - substantive_objection_overlap
  - material_objection_overlap
  - novel_material_objections
  - verdict_distribution
  - run_to_run_variation
  - blind_informed_difference_within_api
  - ui_api_difference
  - input_tokens
  - output_tokens
  - known_api_cost
  - wall_clock_latency
  - human_setup_time
  - human_adjudication_time
  - manual_copy_paste_steps_eliminated

analysis_plan: >
  First ask whether repeated API trials are internally stable enough to characterize one reviewer configuration. Then compare
  blind versus informed API conditions using underlying objection propositions rather than verdict labels. Finally compare the
  API configuration against archived UI results. A difference is not automatically an API failure: it may show that ChatGPT UI
  and API reviewer configurations are meaningfully different and should not be pooled. The decision question is whether the API
  gives enough context control, provenance, repeatability of setup, and lower human burden to become the default for future
  controlled experiments.

success_conditions:
  - "Exact application-provided context is reconstructible from committed inputs and logged run metadata."
  - "Blind/informed conditions differ only by the intended experimental context intervention."
  - "Repeated trials expose stochastic variation instead of pretending one response represents the configuration."
  - "The harness captures token/cost/latency metadata prospectively."
  - "API/UI differences, if present, are explicitly modeled rather than erased."
  - "No secret appears in source, logs, artifacts, or Git history."

kill_or_redesign_conditions:
  - "The harness cannot guarantee fresh application-level state between trials."
  - "The selected API model/configuration is unavailable or changes in a way the experiment cannot characterize."
  - "API outputs differ so materially from the intended reviewer behavior that they cannot serve the same experimental purpose; in that case keep the API as a separate configuration or retain UI for product-realism studies."
  - "Instrumentation overhead exceeds the manual workflow without producing useful control/cost data."
```

## Why this experiment exists

Manual copy/paste did something important for the first reviewer pilots: it created a simple, understandable isolation protocol.

But as soon as the project begins asking causal-ish questions about **reviewer context exposure**, the experimental environment itself becomes part of the problem.

A fresh ChatGPT window gives us a practical approximation of isolation. It does not give us an application request object we can inspect later and say:

> These were the exact higher-priority instructions, these were the exact user-visible inputs, this trial had no prior application conversation lineage, this was the requested reasoning configuration, and this is what it cost.

The API can improve that part of the experiment.

The danger is immediately overclaiming what that buys us.

The API does not turn a model into a deterministic instrument. It does not prove functional independence. It does not guarantee exact equivalence to a ChatGPT product mode. It gives us **better control of the context we supply and better provenance about the call we made**.

That is the thing EXP-0008 tested.

## Calibration corpus

EXP-0002 was used because it was already completed, explicitly concerned reviewer-context contamination, and preserved matched blind/informed ChatGPT UI outputs. The calibration therefore did not use a new unresolved claim.

## Minimum harness behavior

Every live API trial used the controlled shape:

```text
new process invocation / fresh request
  developer = invariant reviewer protocol
  user      = frozen stimulus [+ informed appendix only in informed condition]
  model     = gpt-5.6-sol
  reasoning = high
  service_tier = default
  tools     = none
  conversation = none
  previous_response_id = none
  store = false
  max_retries = 0
```

The runner writes append-only result artifacts containing configuration, hashes, usage, timing, and raw output. The secret itself is not serialized.

## Live validation and preserved execution

The [run log](EXP-0008/run-log.md) preserves the offline validation, failed preflights, diagnostic history, operator-attributed credential-entry postmortem, and passing live preflight.

Canonical passing preflight:

`experiments/EXP-0008/preflight/20260906T015129Z-6276c981/preflight.json`

Canonical experiment run:

`experiments/EXP-0008/results/api/20260906T015421Z-6e37faa7`

Recorded harness commit:

`da50faff23a9b116a1caafb992db1ac69380ca84`

The run completed ten scheduled, ten attempted, and ten valid trials with no automatic retry or replacement: five blind and five informed. Raw run and preflight artifacts are preserved with byte fingerprints in the [analysis area](EXP-0008/analysis/README.md).

Trial usage totals were 18,565 input tokens (14,828 cached), 17,758 output tokens (6,111 reasoning), and 36,323 total tokens. Run duration was 386.318 seconds. Dollar cost remains pending because no adequate pinned exact-model/date pricing record exists in the repository.

## Blinded coding and adjudication

The ten API outputs and four archived EXP-0002 UI outputs were shuffled into neutral IDs A01-A14 in [`coding-packet-v1/`](EXP-0008/analysis/coding-packet-v1/). Condition/configuration provenance was withheld in [`reveal-map.json`](EXP-0008/analysis/reveal-map.json) until the underlying criticism coding was frozen.

Frozen coding:

[`experiments/EXP-0008/analysis/coding-v1.csv`](EXP-0008/analysis/coding-v1.csv)

Final revealed adjudication:

[`experiments/EXP-0008/analysis/adjudication-v1.md`](EXP-0008/analysis/adjudication-v1.md)

The coding unit was the underlying criticism rather than exact prose or verdict labels.

## Result

**EXP-0008 passes its calibration purpose.**

All five blind and all five informed API trials recommended `revise`. Blind review recovered the central criticism structure without receiving project framing. Informed context broadened project-specific critique without changing the verdict distribution.

The five blind API trials had mean pairwise proposition-set Jaccard 0.842; the five informed trials had 0.854. Repeated stateless calls therefore exposed measurable variation while mostly reproducing the same objection surface on this task. This is evidence about repeated observations of one reviewer configuration, **not** evidence that the calls are epistemically independent.

Historical UI outputs substantially overlapped the API criticism structure, including very high overlap between the informed user-reported GPT-5.6 High UI response and the informed API union. The small UI sample is configuration-heterogeneous, so this supports semantic comparability for the calibration purpose without establishing API/UI equivalence.

The clearest blind/informed difference was project-conditioned criticism: the proposition that project working principles are framing rather than empirical evidence appeared in 5/5 informed API responses and 0/5 blind API responses. Informed review is therefore treated as a different measurement configuration rather than a strictly better version of blind review.

## Measurement gaps

The experiment is complete without retroactively filling metrics that were not prospectively captured:

- dollar cost remains pending because no adequate pinned pricing record exists;
- human setup time, adjudication time, and exact copy/paste-step reduction were not prospectively measured;
- material-objection overlap was not calculated because reviewer materiality annotations were not present and were not inferred post hoc;
- the frozen codebook was produced by one adjudicator and was not independently replicated.

These gaps limit cost and annotation-reliability claims, but they do not defeat the harness-control calibration question.

## Conclusion

Use the API harness by default for future **controlled reviewer experiments** where explicit application context, state handling, repeated trials, and exact request/result provenance matter. Keep ChatGPT UI review as a distinct configuration when product realism itself is under study.

This result supports DEC-0010. It does not establish complete hidden-context control, deterministic replay, API/UI equivalence, reviewer correctness, or epistemic independence.

> **Statelessness is a controlled execution property, not an independence guarantee.**
