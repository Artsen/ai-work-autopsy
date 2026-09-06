# DEC-0010 — Use a controlled API harness for reviewer experiments

```yaml
id: DEC-0010
date: 2026-09-05
status: accepted
title: "Use a controlled API harness for reviewer experiments"

context: >
  The project's blind and informed reviewer experiments had been run by copy/pasting frozen stimuli into fresh
  ChatGPT sessions. This controlled the visible task packet reasonably well, but the product environment can still include
  application-level behavior the project does not specify itself, and informed runs inside ChatGPT are harder to characterize
  as exact context interventions. The OpenAI Responses API gives the project materially more control over application-provided
  messages, explicit conversation lineage, model configuration, reasoning effort, persistence behavior, retry behavior, and
  request logging.

options_considered:
  - option: "Keep using manual ChatGPT copy/paste as the default"
    advantages:
      - "Matches the ordinary product experience being discussed."
      - "Very low implementation burden."
    problems:
      - "Application context and product behavior are not fully specified by the experimental record."
      - "Manual runs are harder to repeat at scale and harder to instrument for exact usage, latency, and request metadata."
      - "Informed-context experiments cannot precisely distinguish supplied experimental context from product-level context."

  - option: "Move all reviewer experiments to the API immediately"
    advantages:
      - "Much tighter control of supplied messages, conversation lineage, reasoning settings, persistence, retries, and logging."
      - "Easy repeated trials and exact request/response archival."
      - "Lower human copy/paste burden."
    problems:
      - "An API model/configuration is not automatically identical to a ChatGPT product configuration with the same family name."
      - "The API still does not expose or eliminate every provider/model-level behavior."
      - "Switching without validation would violate the project's own rule against treating cleaner instrumentation as automatically better evidence."

  - option: "Validate a hybrid design, then use API by default for controlled experiments while retaining UI runs when product realism matters"
    advantages:
      - "Separates experimental control from ecological/product validity."
      - "Allows the project to characterize API/UI differences rather than pretending they do not exist."
      - "Supports repeatable blind/informed interventions with explicit provenance."
    problems:
      - "Requires a harness and calibration experiment before adoption."
      - "Creates another reviewer configuration that must be tracked rather than collapsed into the ChatGPT UI configuration."

decision: >
  ACCEPTED: use the controlled Responses API harness as the default execution path for reviewer experiments that require
  explicit application-level context control, state handling, repeatable trials, and exact request/result provenance.
  Use stateless API calls with explicitly supplied developer/user content for blind and informed conditions, record the exact
  request/configuration/output, and treat ChatGPT UI runs as a distinct reviewer configuration when product-level behavior or
  ecological realism is itself part of the question. Do not describe API statelessness as epistemic independence, complete
  elimination of hidden provider/model context, deterministic replay, or exact reproduction of ChatGPT High.

why:
  - "EXP-0008 completed five blind and five informed GPT-5.6 Sol/high API trials with ten valid results and no automatic retry or replacement."
  - "The harness made application-provided context, conversation lineage, model/reasoning/service-tier settings, retry policy, usage, latency, and raw output inspectable and reconstructible."
  - "Metadata-blinded coding showed high within-condition objection overlap while still exposing run-to-run variation, which is more informative than treating one UI response as the configuration."
  - "Blind API review recovered the core criticism structure without project context; informed context predictably broadened project-specific criticism, demonstrating a controllable context intervention."
  - "Historical ChatGPT UI outputs substantially overlapped the API semantic criticism structure while remaining provenance-distinct configurations."
  - "The calibration did not require pretending API and UI are equivalent, and no result required treating separate calls as independent evidence."

rejected_because:
  - "Manual UI copy/paste remains useful for product-realism studies but is no longer the default for tightly controlled reviewer experiments."
  - "API-only for every review task is rejected because some research questions concern the ChatGPT product environment itself."

supersedes: []
superseded_by: []

related_claims:
  - CLM-0001
related_sources: []
related_evidence: []
related_commits:
  - da50faff23a9b116a1caafb992db1ac69380ca84
  - b6f69aaace7e6caa9f4700eca02d1428485cab72
```

## External facts reviewed before proposing this decision

OpenAI's API documentation reviewed during harness design established that:

- the Responses API accepts application-provided `developer` and `user` messages;
- conversation state can be managed explicitly by the application rather than implicitly carrying a prior ChatGPT thread;
- Response persistence can be controlled with `store`;
- reasoning effort is configurable for supported models;
- the selected model can be named explicitly;
- API keys should be supplied through environment variables or a secrets manager rather than hard-coded.

Those facts supported **greater application-level experimental control**. They did not establish total control of provider/model-level behavior, exact equivalence to the ChatGPT product, deterministic replay, or epistemic independence.

## Validation performed before acceptance

DEC-0010 required a live calibration before acceptance. EXP-0008 satisfied that gate:

1. A Python harness reads `OPENAI_API_KEY` from the environment and does not serialize it into experiment records.
2. Fresh-condition calls use the Responses API with no tools, no Conversation object, no `previous_response_id`, and `store=false`.
3. One invariant developer message is used across blind/informed conditions; the context intervention is confined to user content.
4. The harness records requested/returned model, reasoning configuration, service tier, input hashes, response/request identifiers, timestamps, usage, raw output, harness Git SHA, trial number, and condition.
5. The harness was calibrated on the already-completed EXP-0002 claim-review corpus rather than a new unresolved claim.
6. Five blind and five informed API trials were run from recorded harness commit `da50faff23a9b116a1caafb992db1ac69380ca84`.
7. All ten trials were envelope-valid and completed with zero automatic retries/replacements.
8. A 14-response packet mixing API and archived UI outputs was metadata-blinded before proposition coding; the reveal map was withheld until coding froze.
9. Revealed analysis compared underlying criticism propositions rather than requiring identical prose or verdict labels.
10. API/UI differences were retained as configuration differences rather than erased.

The frozen adjudication is:

`experiments/EXP-0008/analysis/adjudication-v1.md`

## What the calibration showed

The API blind and informed conditions were internally stable enough to characterize the controlled reviewer configuration on this task:

- five of five blind API reviews recommended `revise`;
- five of five informed API reviews recommended `revise`;
- mean pairwise proposition-set Jaccard was 0.842 blind and 0.854 informed;
- eight core propositions appeared in all ten API reviews;
- informed context added broader project-specific criticism, especially the distinction between project working principles and empirical evidence;
- archived UI reviews substantially overlapped the same criticism structure, but the UI reference set was small and configuration-heterogeneous.

This was sufficient for the decision question because the API harness delivered the control and provenance benefits it was designed to provide without requiring an API/UI-equivalence claim.

## Important limits

Acceptance does **not** mean:

> We know the model's entire hidden context, can reproduce ChatGPT exactly, or have created an independent reviewer simply by calling the API.

It also does not mean that API review is intrinsically more accurate than UI review.

The calibration left several measurements incomplete:

- exact dollar cost remains pending because no adequate pinned exact-model/date pricing record exists in the repository;
- human setup time, adjudication time, and exact copy/paste-step reduction were not prospectively measured;
- material-objection overlap was not computed because reviewer materiality annotations were not present and were not inferred after the fact;
- coding was performed by one adjudicator and was not independently replicated.

These are limitations on cost, annotation reliability, and comparative-quality claims, not blockers for adopting the harness as the default **controlled execution mechanism**.

## Operating policy after acceptance

Use the API harness when the research question benefits from:

- exact application-supplied context;
- explicit application-level state/lineage control;
- fixed model/reasoning/request configuration;
- repeated trials under one frozen setup;
- prospective usage and latency logging;
- append-only request/result provenance.

Use ChatGPT UI runs when:

- product-level behavior is itself part of the question;
- ecological validity in the ordinary product matters more than exact request control;
- a comparison explicitly treats UI and API as different configurations.

Do not infer independence from either configuration merely because it is a fresh session or stateless request.

> **Statelessness is a controlled execution property, not an independence guarantee.**
