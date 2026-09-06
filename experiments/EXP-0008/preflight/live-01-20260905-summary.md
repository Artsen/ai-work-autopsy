# EXP-0008 API preflight — live attempt 01

Date: 2026-09-05
Harness commit: `c6f6bf7d8d7a2bb5c55fe81f95ea74acf94bd411`
Run ID: `20260905T233725Z-63c9e1fa`
Counts as experiment trial: no

## Result

The first authorized live API compatibility preflight returned an HTTP 400 `BadRequestError` after approximately 2.96 seconds.

Observed configuration:

- model requested: `gpt-5.6-sol`
- reasoning effort: `high`
- application state: stateless
- `store=false`
- `tools=[]`
- no Conversation object
- no `previous_response_id`
- max output tokens: 2,048
- SDK retries: 0
- timeout: 600 seconds
- SDK version: 3.8.0

No EXP-0008 reviewer trial was attempted. The API key was removed from the local environment immediately after the attempt and was not serialized in the supplied artifact.

## Interpretation

This is a successful *gate* in the sense that the preflight stopped the calibration before any experimental calls occurred. It is not a successful compatibility result.

The current error recorder intentionally omits raw exception text/body/headers for credential safety. That policy also suppressed the server's structured diagnostic fields, leaving the exact 400 cause unresolved.

Before another live request, improve the allowlisted diagnostic metadata to capture only the SDK-parsed scalar error fields `code`, `param`, and `type` plus the existing status/request ID, with length/character validation and credential redaction. Do not record the raw message or body.

DEC-0010 and EXP-0008 remain proposed. PR #16 remains draft. No calibration run is authorized yet.
