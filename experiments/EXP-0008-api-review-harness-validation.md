# EXP-0008 — Validate an API harness for controlled reviewer experiments

```yaml
id: EXP-0008
status: proposed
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
  - "Run repeated independent trials per API condition so stochastic reviewer variation is visible rather than hidden by one sample."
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

That is the thing EXP-0008 should test.

## Recommended calibration corpus

Prefer a completed experiment with both blind and informed historical UI conditions. `EXP-0002` is a strong candidate because it was explicitly about reviewer-context contamination and already preserved matched blind/informed outputs.

Do not use Issue #12's framework-blind evidence-clustering experiment as the first API run. Validate the harness on old material first so debugging the harness cannot contaminate a new ontology test.

## Minimum harness behavior

Conceptually, every trial should be equivalent to:

```text
new process invocation / fresh request
  developer = invariant reviewer protocol
  user      = frozen stimulus [+ informed appendix only in informed condition]
  model     = explicit API model ID
  reasoning = explicit effort
  tools     = none
  conversation = none
  previous_response_id = none
  store = false
```

The runner should write an append-only result artifact containing configuration, hashes, usage, timing, and raw output.

The secret itself must never be serialized.

## Local validation and compatibility preflight

The [run log](EXP-0008/run-log.md) records the successful Windows dry run, initial
CI result, and correction of a Windows test path-comparison defect. These offline
checks do not establish live model/API compatibility or experiment success.

A separate [one-call preflight](EXP-0008/preflight/README.md) is implemented using a
trivial committed stimulus and never counts as an EXP-0008 trial. Four failed
preflights and a subsequent passing preflight are preserved. Canonical live run
`20260906T015421Z-6e37faa7` completed ten attempted/valid reviewer trials using
recorded harness commit `da50faff23a9b116a1caafb992db1ac69380ca84`.
The [post-run analysis area](EXP-0008/analysis/README.md) preserves mechanical
usage/timing summaries and prepares a metadata-blinded coding packet. No semantic
adjudication or calibration-success conclusion has been made. DEC-0010 and this
experiment remain proposed; PR #16 remains draft.

The [prospective trial-validity protocol](EXP-0008/trial-validity.md) defines shared
client settings, explicit zero retries, response validity, credential-safe records,
and stopping on the first failed observation without automatic replacement.
