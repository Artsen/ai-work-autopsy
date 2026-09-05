# EXP-0008 prospective trial-validity protocol

Rule ID: `response-envelope-v1`. Defined before any live call, in response to
[REV-0009 producer code review](../../reviews/REV-0009-api-review-harness-producer-code-review.md).
This is a mechanical validity rule for observations, not a judgment that a review
is scientifically correct, complete in substance, or formatted adequately for analysis.

## Client and request policy

Both preflight and scheduled experiment requests use `create_client(api_key)`:

- `OpenAI(api_key=..., max_retries=0, timeout=600.0)`.
- One fresh client per request, closed after the request; no shared conversation lineage.
- The timeout is an SDK network timeout, not a total run deadline. It is explicitly
  longer than the original preflight timeout to accommodate full reviewer output.
- No application retry, replacement trial, or separate `models.retrieve()` call.
- The Responses call itself tests model access and authentication. Each trial
  records `model_requested` and `model_returned`; no model fallback is performed.
- Configured model: `gpt-5.6-sol`; reasoning: `high`; `tools=[]`; `store=false`;
  `truncation=disabled`; no Conversation object or `previous_response_id`.
- Reviewer cap: 12,000 output tokens. Preflight cap: 2,048 output tokens.

The retry, timeout, client lifetime, and validity-rule identifier are recorded in
the dry-run preview, experiment manifest, every trial record (including failures),
and preflight records. Client defaults unrelated to these explicit settings remain
SDK/environment controlled; the two paths use the same helper and environment.

## Valid observation

All of the following must hold:

1. `response.status == "completed"`.
2. `incomplete_details` is absent (`null`).
3. The returned model is a non-whitespace string. Alias/snapshot identity is
   retained for adjudication; this rule does not assert equality with an alias.
4. Usage can be serialized as strict JSON, including nested detail fields. NaN,
   infinity, and unsupported objects fail this check.
5. Usage includes nonnegative integer `input_tokens`, `output_tokens`, and
   `total_tokens` (booleans do not count as integers).
6. Extracted visible text contains non-whitespace content and the response has no
   structured refusal content. This deliberately does not attempt to decide whether
   fluent text is a useful critique; that remains an adjudication question.

Preflight additionally requires trimmed visible text to equal `API_PREFLIGHT_OK`.
It never loads the EXP-0002 stimuli and never counts as a scheduled trial.

## Failed or interrupted observation

Each experiment artifact starts with `trial_status=started` and `valid=false`
before its request. A successful SDK return is checked and becomes either `valid`
or `invalid`; a request/processing exception becomes `error`. Filenames do not
determine success: consumers must inspect `valid` and `trial_status`.

Records retain response status, requested/returned model, safe response/request IDs,
usage when serializable, output text, checks, and incomplete details. The documented
incomplete reasons `max_output_tokens` and `content_filter` are retained; unknown
reason values are recorded as `unrecognized` rather than copying arbitrary objects.

An incomplete response whose reason is `max_output_tokens` is classified as
`output_budget_exhausted`. Other returned-but-invalid observations are
`invalid_response`. Neither is counted as a valid reviewer trial. Budget exhaustion
does not by itself establish API incompatibility. Preflight uses these same classes,
plus `sentinel_mismatch` when otherwise-valid text does not match its sentinel.

The run stops on its first invalid/error trial, exits nonzero, and records
`status=stopped_on_failed_trial` in the manifest with attempted/valid counts,
failure position, and timestamp. Unattempted entries remain in the original
schedule. No further calls, retries, replacement trials, or automatic resumption
occur. Interrupted `started` artifacts remain invalid/unfinished. A timeout or
interruption can leave remote execution unknown; any later replacement requires a
separately authorized protocol and must not overwrite the original observation.

## Credential-safe records

Both paths use the same error helper. It reads only exception class, integer HTTP
status, and a bounded alphanumeric/underscore/hyphen request identifier that does
not contain the credential. It also reads SDK-parsed `code`, `param`, and `type` into
`api_error_code`, `api_error_param`, and `api_error_type`. These accept only plain
strings of 1-128 ASCII letters/digits/underscores/hyphens/dots/square brackets,
allowing paths such as `reasoning.effort` and `input[0].content`. Missing, non-string,
out-of-bounds, disallowed-character, or credential-containing values become `null`.
It never reads/serializes `str(exc)`, `exc.message`, `exc.body`, raw HTTP responses,
headers, or the client object. Generic detail explicitly notes that remote completion
may be unknown. All saved manifests/results also redact any exact API-key value
echoed in strings, nested mappings, or sequences. Tests use a placeholder credential,
including an exception whose text/body/header accessors raise if accessed.

## Next live review gate

No live compatibility or experimental results are established by these offline
changes. DEC-0010 and EXP-0008 remain proposed; PR #16 remains draft. Before the
ten calls, the orchestrator must review the preflight result and pin the exact
post-preflight harness commit in the run log. Any ensuing code change requires new
offline checks/CI. The live checkout must have no uncommitted code/config changes.
