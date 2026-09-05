# REV-0009 — API reviewer harness producer code review

Date: 2026-09-05
Reviewer role: producer/orchestrator code review
Independence: **not independent** — same project/orchestrator context that proposed DEC-0010 and EXP-0008
Target branch: `feat/api-review-harness-evaluation`
Reviewed head lineage: through `2748ef0c5d1f7e4c5b882d6b0f4c2a1c17bfc8d6`

## Verdict

**Revise before any live API call.**

The Windows fix and isolated preflight are good changes. The preflight itself is substantially better instrumented than the original experimental execution path. That difference exposed several places where the *real ten-trial path* still does not satisfy the control claims EXP-0008 is trying to make.

Do not execute either the preflight or experimental calibration until these are resolved and re-reviewed.

## What looks good

- The Windows failure was a test portability defect, not validator behavior. Comparing `Path` objects is the correct cross-platform fix.
- Preflight is isolated from EXP-0002 stimuli and cannot accidentally schedule experimental trials.
- Preflight uses the same request-body structure helper as the experiment for model, reasoning, developer/user roles, `tools=[]`, `store=false`, truncation, and output-token cap.
- Preflight disables SDK automatic retries and writes a separate non-trial artifact.
- Preflight requires a completed response, exact sentinel, model ID, and serializable usage before passing.
- Preflight avoids serializing raw SDK exception text and has explicit credential-redaction tests.
- Offline tests prohibit sockets and verify that the experiment stimuli are not loaded by preflight.

## Material objections

### O1 — Experimental trials still use SDK automatic retries

**Material. Direct from code.**

The preflight constructs `OpenAI(api_key=..., max_retries=0, timeout=60.0)`, but the actual experiment constructs `OpenAI()` with SDK defaults.

The OpenAI Python SDK currently retries several error classes twice by default. Therefore one nominal scheduled trial can silently become multiple provider executions. That breaks the intended interpretation of `5 blind + 5 informed independent trials` and makes request count/cost less inspectable.

**Required change:** set an explicit retry policy for the experimental client, preferably `max_retries=0`, and record it in the run manifest/results. Any failed trial should remain a visible failed trial; reruns, if ever authorized, should be explicit new events rather than hidden SDK retries.

### O2 — Preflight and experiment differ at the client/network layer

**Material. Direct from code.**

The preflight validates a no-retry, explicit-timeout client. The experiment currently uses a default client with default retry and timeout behavior. A passing preflight therefore does not validate the exact network/client configuration that will generate experimental observations.

**Required change:** share one client-construction policy or otherwise make the difference deliberate and documented. The simplest design is one helper with explicit `max_retries` and timeout settings used by both paths.

### O3 — Experimental path performs an unnecessary separate `models.retrieve` call

**Material to instrumentation; minor to model context. Direct from code.**

Before writing the experimental run directory, the runner calls `client.models.retrieve(model)`. The preflight correctly removed this and lets the Responses request itself validate authentication/model access/parameter compatibility.

The extra call is not a reviewer trial and does not provide model conversation context, but it adds another network operation, another failure surface, and a request not represented in the 10-trial schedule/cost story.

**Required change:** remove the separate model retrieval unless there is a specific measured reason to keep it. Record the model requested/returned from each Responses result instead.

### O4 — Experimental error handling can serialize raw exception text

**Material security/provenance defect. Direct from code.**

Preflight deliberately omits `str(exc)` because SDK error bodies/messages can contain sensitive request information. The experimental path still writes `"error": str(exc)` to its error artifact.

Even if API keys normally do not appear in these messages, the project explicitly promises that secrets cannot enter result artifacts. The safer preflight rule should apply to the actual experiment too.

**Required change:** do not serialize raw exception messages/headers/bodies in experimental artifacts. Record safe error class, HTTP status where available, request ID if safely available, timestamps, and a generic detail. Add a regression test with a fake exception containing the placeholder credential.

### O5 — Experimental success does not validate response completeness or usable output

**Material to data quality. Direct from code.**

The preflight treats incomplete status, missing output, missing model, or bad usage as failure. The experimental path writes a normal trial artifact after any successful SDK return without recording/checking response status. A response truncated or incomplete because reasoning consumed the output budget could therefore be silently counted as a completed reviewer trial.

**Required change:** record `response.status`, incomplete details when present, model ID, usage, and output text validity. Define prospectively what makes a trial valid. A failed/incomplete trial should remain visible and must not be automatically replaced unless the protocol explicitly authorizes a replacement trial.

## Minor / design observations

### O6 — 512 preflight output tokens may cause a compatibility false negative

The preflight intentionally requests `high` reasoning so it can validate that parameter. For reasoning models, the output-token budget includes reasoning tokens as well as visible output. A 512-token cap may be enough for a sentinel, but an incomplete response caused solely by the cap would look like API incompatibility.

This is not necessarily a bug. Consider increasing the preflight cap modestly (for example 2,048) while keeping the prompt trivial and cost negligible, or explicitly classify `max_output_tokens` exhaustion separately from structural incompatibility.

### O7 — The live calibration should pin the exact post-preflight harness commit

Already conceptually intended. After any preflight-driven code change, rerun offline tests/CI, then record the exact final harness SHA in the experiment run log before the ten calls. Do not let local edits exist during execution.

## Decision impact

- `DEC-0010`: remain **proposed**.
- `EXP-0008`: remain **proposed / validation in progress**.
- PR #16: remain **draft**.
- Live preflight authorization: **withhold until O1–O5 are resolved**. Although several defects affect only the ten-trial path, aligning the paths before spending the first token makes the preflight a cleaner validation of the actual instrument.

## What this review does not establish

This is a correlated producer review, not an independent code audit. Passing it would establish only that the harness matches the project's stated protocol more closely. It would not establish that OpenAI API behavior is equivalent to ChatGPT UI behavior, that provider-level hidden context is absent, or that the reviewer is epistemically independent.
