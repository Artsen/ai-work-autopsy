# DEC-0010 — Use a controlled API harness for reviewer experiments

```yaml
id: DEC-0010
date: 2026-09-05
status: proposed
title: "Use a controlled API harness for reviewer experiments"

context: >
  The project's blind and informed reviewer experiments have so far been run by copy/pasting frozen stimuli into fresh
  ChatGPT sessions. This controls the visible task packet reasonably well, but the product environment can still include
  application-level behavior we do not specify ourselves, and an informed run inside ChatGPT is harder to characterize as
  an exact context intervention. The OpenAI Responses API gives the project materially more control over application-provided
  messages, explicit conversation lineage, model configuration, reasoning effort, persistence behavior, and request logging.
  The project should decide whether that added control is worth making API execution the default experimental harness.

options_considered:
  - option: "Keep using manual ChatGPT copy/paste as the default"
    advantages:
      - "Matches the ordinary product experience being discussed."
      - "Very low implementation burden."
    problems:
      - "Application context and product behavior are not fully specified by the experimental record."
      - "Manual runs are harder to repeat at scale and harder to instrument for exact cost, latency, and request metadata."
      - "Informed-context experiments cannot precisely distinguish supplied experimental context from product-level context."

  - option: "Move all reviewer experiments to the API immediately"
    advantages:
      - "Much tighter control of supplied messages, conversation lineage, reasoning settings, and persistence."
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
      - "Requires a small harness and validation experiment before adoption."
      - "Creates another reviewer configuration that must be tracked rather than collapsed into the ChatGPT UI configuration."

decision: >
  PROPOSED: build and validate a minimal Responses API review harness before making it the default for controlled reviewer
  experiments. If validation succeeds, use stateless API calls with explicitly supplied developer/user content for blind and
  informed conditions, record the exact request/configuration/output, and treat ChatGPT UI runs as a distinct reviewer
  configuration useful when product-level behavior itself is part of the question. Do not describe the API harness as fully
  eliminating hidden model/provider context or as exactly reproducing ChatGPT High.

why:
  - "The project now studies context contamination and reviewer configuration directly; uncontrolled application context is therefore part of the measurement problem."
  - "OpenAI's Responses API lets the application provide developer/user messages explicitly and manage or omit conversation state deliberately."
  - "Reasoning effort is configurable, allowing a documented high-reasoning reviewer condition."
  - "Stateless requests can avoid intentionally carrying prior application conversation state; `store: false` can disable normal Response-object storage."
  - "API execution makes repeated trials, provenance capture, and prospective cost measurement much easier."
  - "The added control is only valuable if a pilot shows that the new configuration is understood and does not silently get treated as the same thing as the prior UI reviewer."

rejected_because: []

supersedes: []
superseded_by: []

related_claims:
  - CLM-0001
related_sources: []
related_evidence: []
related_commits: []
```

## External facts reviewed before proposing this decision

OpenAI's current API documentation says:

- the Responses API accepts application-provided `developer` and `user` messages, with developer messages taking priority over user messages;
- the `instructions` parameter applies only to the current response unless the application supplies it again;
- conversation state is explicit: it can be carried with a Conversation object or `previous_response_id`, or managed manually by resupplying history;
- Response objects are saved by default, while `store: false` disables that normal Response-object storage behavior;
- `reasoning.effort` is configurable and currently includes `high` for supported models;
- current model documentation lists `gpt-5.6-sol` as an API model ID and `gpt-5.6` as an alias;
- API keys should be supplied through environment variables or a secrets manager rather than hard-coded.

These facts support **greater application-level experimental control**. They do not establish total control of provider/model-level behavior, exact equivalence to the ChatGPT product, deterministic replay, or epistemic independence.

## Required validation before acceptance

1. Build a tiny Python harness that reads `OPENAI_API_KEY` from the environment and never writes it to logs.
2. Use the Responses API with no tools enabled, no Conversation object, no `previous_response_id`, and `store: false` for a fresh-condition run.
3. Keep one invariant developer message across blind/informed conditions; put the experimental stimulus/context in user content so changing context does not also change instruction authority.
4. Record at minimum:
   - model requested and model returned;
   - reasoning configuration;
   - exact developer/user payloads or their committed file paths + hashes;
   - response ID and request timestamp;
   - usage/token counts;
   - raw response output;
   - script commit SHA / harness version;
   - trial number and condition;
   - known cost when calculable.
5. Run repeated API trials on a previously completed frozen blind/informed experiment before using the harness on a new unresolved claim.
6. Compare substantive objections and run-to-run variation with the historical UI results. Do not require identical prose or verdict labels.
7. If API and UI behavior diverge materially, record them as different reviewer configurations rather than selecting whichever one better supports the project.

## Security rule

**Do not paste an API key into ChatGPT, a prompt, a committed config file, or GitHub history.**

The harness should read `OPENAI_API_KEY` from the local environment. If CI execution is ever added, use a repository/environment secret with appropriate spend limits instead.

## What acceptance would and would not mean

Acceptance would mean:

> For controlled reviewer experiments, the API harness gives us enough additional application-level context control and instrumentation to justify preferring it over manual copy/paste by default.

It would **not** mean:

> We now know the model's entire hidden context, can reproduce ChatGPT exactly, or have created an independent reviewer simply by calling the API.
