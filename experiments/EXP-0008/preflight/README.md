# API compatibility preflight (not experimental trials)

This directory holds separately identified live compatibility checks. No preflight
has been executed as of the 2026-09-05 local implementation review.

Offline preview, without reading a key or contacting the API:

```powershell
py -B tools/run_api_review.py --preflight --dry-run
```

Proposed live command, **not yet executed or authorized for execution**:

```powershell
py -B tools/run_api_review.py --preflight
```

The live mode requires `OPENAI_API_KEY` in the local environment. It makes at most
one Responses request with SDK retries disabled and a 60-second timeout. There is
no separate model-retrieval call: a successful Responses request tests access to
the requested model and acceptance of the supplied parameters together.

It uses the configured model, reasoning effort, invariant developer message,
`tools=[]`, `store=false`, and truncation setting. It supplies neither conversation
state nor a previous response ID. Only the dedicated committed
`../stimuli/preflight-v1.txt` user stimulus is read; the EXP-0002 blind and informed
stimuli are not loaded. The token cap is 512, versus 12,000 for a reviewer trial.

The cap includes reasoning tokens as well as visible output. An incomplete
response, a missing/wrong sentinel, a missing model ID, or missing/unserializable
usage fails the preflight. A failure never triggers an automatic rerun or the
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

A passing preflight establishes compatibility of this small request at that time.
It does not validate the full experimental prompt, scientific results, provider
hidden context, or future model availability. EXP-0008 and DEC-0010 remain proposed.

Implementation references: [Responses API request fields](https://developers.openai.com/api/reference/python/resources/responses/methods/create)
and [configured GPT-5.6 Sol model](https://developers.openai.com/api/docs/models/gpt-5.6-sol),
consulted 2026-09-05. Live account access remains untested.
