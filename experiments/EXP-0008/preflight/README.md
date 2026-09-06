# API compatibility preflight (not experimental trials)

This directory holds separately identified live compatibility checks. Five raw
preflights are preserved: four HTTP 400 failures followed by passing preflight
`20260906T015129Z-6276c981`. See the [chronological run log](../run-log.md) for the
operator-attributed credential-entry postmortem and subsequent ten-trial run.

Offline preview, without reading a key or contacting the API:

```powershell
py -B tools/run_api_review.py --preflight --dry-run
```

Live command reference, **not authorization for another execution**:

```powershell
py -B tools/run_api_review.py --preflight
```

The live mode requires `OPENAI_API_KEY` in the local environment. It makes at most
one Responses request with SDK retries disabled and an explicit 600-second SDK
network timeout. Both execution paths use `create_client()` with the same settings
and a fresh client per request. The longer timeout accommodates full reviewer
outputs; it is a network timeout, not a total wall-clock deadline. There is
no separate model-retrieval call: a successful Responses request tests access to
the requested model and acceptance of the supplied parameters together.

It uses the configured model, reasoning effort, invariant developer message,
`tools=[]`, `store=false`, and truncation setting. It supplies neither conversation
state nor a previous response ID. Only the dedicated committed
`../stimuli/preflight-v1.txt` user stimulus is read; the EXP-0002 blind and informed
stimuli are not loaded. The token cap is 2,048, versus 12,000 for a reviewer trial.

The cap includes reasoning tokens as well as visible output. An incomplete
response, a missing/wrong sentinel, a missing model ID, or missing/unserializable
usage fails the preflight. A response with `status=incomplete` and
`incomplete_details.reason=max_output_tokens` is classified separately as
`output_budget_exhausted`, not evidence of API incompatibility. Other invalid
responses are classified as `invalid_response`; a completed usable response with
the wrong sentinel is `sentinel_mismatch`. A failure never triggers an automatic rerun or the
ten-trial calibration. A timeout can leave remote completion unknown; inspect the
record before deciding whether another paid request is warranted.

Each live invocation writes `<timestamp>-<unique-id>/preflight.json`, including
request content/settings, hashes, SDK/commit identity, timestamps, response model,
text, usage, and validation checks. Records explicitly say
`counts_as_experiment_trial: false` and contain no trial number or condition.
Raw exception messages and HTTP headers are omitted; any exact credential echoed
in response metadata is redacted before serialization. Console output reports only
the result status and relative artifact location. Tests use a placeholder credential
and a fake client, with socket creation forbidden.

The shared [trial-validity protocol](../trial-validity.md) applies to both paths;
preflight additionally requires the exact sentinel. Request errors retain only an
allowlisted exception class, integer HTTP status, safe request identifier, timing,
and generic detail. No raw exception text, body, or headers are read by the error
serializer. The experiment uses the same error and redaction helpers.

A passing preflight establishes compatibility of this small request at that time.
It does not validate the full experimental prompt, scientific results, provider
hidden context, or future model availability. EXP-0008 and DEC-0010 remain proposed.

Implementation references: [Responses API request fields](https://developers.openai.com/api/reference/python/resources/responses/methods/create)
and [configured GPT-5.6 Sol model](https://developers.openai.com/api/docs/models/gpt-5.6-sol),
consulted 2026-09-05. The preserved passing preflight demonstrates compatibility
of its small request at that time only; no additional live request is authorized here.
