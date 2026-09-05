# REV-0009 — Producer critique of the proposed API reviewer harness

## Context

This is a correlated producer-side critique of `DEC-0010` and `EXP-0008` before any harness is adopted. It is not an independent review.

## Verdict

**revise, then implement the minimal pilot**

The hybrid/API-first-for-controlled-experiments direction is sound, but several experimental details need tightening before we treat the harness as a better instrument.

## Material concerns

### 1. `Stateless` must be scoped to application conversation state

A request with no Conversation object and no `previous_response_id` gives us no intentionally carried application conversation lineage. That is useful and much more inspectable than a product chat session.

It does **not** prove that the provider/model has no higher-priority instructions, routing behavior, safety behavior, or other serving-layer state. The harness should therefore record `application_state: stateless` rather than making a stronger claim like `no hidden context`.

### 2. `store=false` is a retention control, not a context-isolation proof

`store=false` changes normal Response-object persistence. It should be recorded because it matters for data handling and reconstructibility of the experiment, but it must not be cited as evidence that the model received less hidden context or that the call is more independent.

### 3. Alias drift can confound repeated trials

The API documentation recommends pinned model versions when stable prompting behavior matters because model behavior can change between snapshots. If a dated/pinned GPT-5.6 Sol snapshot is available to the account, prefer it for the calibration run. If only `gpt-5.6-sol` is available, record that the alias may move and keep the 10-call calibration tightly time-bounded.

Do not silently fall back to a different model.

### 4. Blind and informed runs should be interleaved/randomized

Running five blind calls and then five informed calls creates a small time/order confound. The harness should generate the full condition schedule first, shuffle it from a recorded random seed, and then execute the ten independent calls in that order.

This is cheap to control and makes the matched comparison cleaner.

### 5. Repeated calls are samples, not replications of a deterministic instrument

Five trials per condition are enough for a calibration/shakedown but not enough to estimate small effects precisely. EXP-0008 should use them to expose within-configuration variation, not to turn percentages from ten calls into inferential statistics.

### 6. Cost estimates need pricing provenance

Usage tokens are direct run metadata. Dollar cost is derived from a pricing schedule that can change. Record token counts directly and, if cost is calculated, record the pricing assumptions/date separately rather than embedding an unexplained dollar number.

### 7. Prompt caching should be visible in cost/latency metadata when exposed

Repeated frozen prompts may use cached input tokens. That does not invalidate the reviewer comparison, but it affects cost and latency. Record cached-token detail when the API returns it instead of treating every input token as identically billed/processed.

### 8. The invariant developer message should be intentionally boring

The API calibration should not introduce a new elaborate reviewer persona in the developer role. The experimental substance already lives in the frozen user stimulus. The developer message should only establish invariant execution constraints, such as using only supplied material and following the requested format.

Otherwise the harness validation becomes a prompt redesign experiment at the same time.

## What survives

The proposed hybrid policy remains the best current option:

- use API calls when the research question depends on controlled application-supplied context, repeated trials, explicit lineage, or cost/provenance instrumentation;
- keep ChatGPT UI runs as a distinct product-realism configuration;
- never collapse UI and API reviewers merely because they share a model-family label;
- validate on completed EXP-0002 before touching unresolved Issue #12.

## Required revisions before the first paid run

1. Interleave/randomize blind and informed trials with a recorded seed.
2. Prefer a pinned model snapshot if one is actually available; otherwise record the alias and run window.
3. Capture SDK version, response model ID, request/response timestamps, usage details including cached tokens when available, and pricing assumptions separately from raw usage.
4. Keep the developer message minimal and invariant.
5. Make `application_state: stateless` the exact claim; do not claim total hidden-context control.
6. Add a dry-run mode that validates files/config/output paths without making an API request.

## Bottom line

The API is a **better-controlled application harness**, not a magical clean-room model.

That distinction is enough to justify building the pilot, but not enough to accept `DEC-0010` before the calibration run.