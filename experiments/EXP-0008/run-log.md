# EXP-0008 validation log

## 2026-09-05 — Initial Windows dry run

- Tested branch: `feat/api-review-harness-evaluation`.
- Tested commit: `baf9c3d0d486606af02f1cf6726809069f973ff8`.
- Environment: Windows PowerShell, Python 3.13.14; installed API SDK 3.8.0.
- Dry run completed successfully, without requesting or reading an API key.
- Envelope: `EXP-0008`, harness `v0.1`, `gpt-5.6-sol`, reasoning `high`,
  `application_state: stateless`, `store: false`.
- Schedule seed: `8008`; five blind and five informed trials, reproducibly shuffled.
  Execution order: blind-1, blind-5, informed-2, informed-3, informed-1, blind-4,
  blind-2, informed-5, blind-3, informed-4.
- Developer SHA-256: `17606375c523c41bf6aba9d91bf6ed77d6183429daec204c5b7e15550e47d243`.
- Blind SHA-256: `06e4062fcbbb6d895b8f457c56dffce4740ef88128fbb63295958eae45d33149`.
- Informed appendix SHA-256: `9f6f559cf98252e0ba9655ac2abae83b7b47d0c51354e02e62e9759156cd4f1a`.
- All three harness tests passed locally. Full suite: 14/15 initially.
- [Research Integrity CI run 108](https://github.com/Artsen/ai-work-autopsy/actions/runs/33995641844)
  completed successfully on this commit under Linux.
- Local ledger: 0 errors, 23 warnings, 67 informational findings; five-claim index synchronized.

The dry run proves local input loading and plan generation. It does **not** prove
live authentication, model access, parameter acceptance, response extraction, or
usage capture against the API. No experiment API calls occurred.

## 2026-09-05 — Windows correction and offline preflight implementation

Local validation discovered a portability defect in
`test_unreferenced_evidence_remains_orphan_even_with_empty_legacy_backlink`:
the assertion compared a literal POSIX path with a native Windows path string.
Commit `a0e060697e9eb800f7662e8ab92538ece6f03655` changes all three related orphan
assertions to compare `Path` objects, including the two negative assertions that
could otherwise silently pass on a separator mismatch. No validator semantics
changed. The original full suite then passed **15/15** locally.

A dedicated `--preflight` mode is implemented and tested offline. It uses a trivial
committed sentinel stimulus, makes at most one Responses request when explicitly
invoked live, and writes records separately from experimental results. Offline
coverage includes request settings, stimulus isolation, no retries, missing keys,
incomplete/invalid responses, usage serialization, and credential-safe error and
response records. The expanded full suite passes **25/25** locally.

Both the ordinary experiment dry run and `--preflight --dry-run` remain offline.
No live preflight or experiment call has been executed. See
[preflight instructions](preflight/README.md) for the proposed command and limits.

DEC-0010 remains `proposed`; EXP-0008 remains `proposed` and is not declared
successful. PR #16 remains a draft and unmerged. Live compatibility and calibration
require the next explicit execution instruction.

## 2026-09-05 — REV-0009 producer code-review corrections (offline)

Current producer review:
[REV-0009 API harness code review](../../reviews/REV-0009-api-review-harness-producer-code-review.md),
pulled at `414e7c29dd039ae30feb0781e999917d26bc6ca3`. This is a correlated
producer/orchestrator review, not an independent audit. Its O1–O6 corrections are
implemented in this cycle:

- **O1/O2:** both paths use the shared `create_client()` policy:
  `max_retries=0`, `timeout=600.0`, one fresh client per request. Retry policy,
  timeout, and client lifetime appear in preview/manifest/trial/preflight metadata.
  The shared network timeout accommodates full reviewer responses; it is not a
  total wall-clock deadline.
- **O3:** removed the experiment's separate `models.retrieve()` request. Each
  scheduled attempt makes only its Responses request; requested/returned model
  identity comes from that observation.
- **O4:** experiment and preflight use the same allowlisted error metadata and
  recursive credential redaction. Raw exception text, body, and headers are not
  read or serialized. The regression exception contains a placeholder credential
  and raises if its string/body/header accessors are touched.
- **O5:** [response-envelope-v1](trial-validity.md) prospectively requires completed
  status, no incomplete details, a nonblank returned model, strict JSON usage with
  nonnegative integer token counts, and nonblank text with no structured refusal.
  Invalid/error trials remain explicitly failed; the run stops without retry or
  replacement and records attempted/valid counts and the failed schedule position.
- **O6:** increased preflight output budget from 512 to 2,048 while retaining high
  reasoning, and separately classifies `max_output_tokens` incompleteness as
  `output_budget_exhausted`. It is not presented as structural incompatibility.

The mocked full-experiment tests also exposed a pre-existing serialization bug:
the unquoted pricing date was parsed by YAML as a Python date, which JSON cannot
serialize. Quoting `pricing.source_date` preserves `2026-09-05` as a string.
Frozen developer/blind/informed input hashes and the seeded schedule are unchanged.

Windows validation: **34/34 tests passed**. Coverage includes ten scheduled mocked
requests, identical constructor policy in both paths, no model lookup, stop after
an invalid second trial, response/usage/refusal validity, budget exhaustion, safe
errors/identifiers, nested credential redaction, missing keys, and both dry runs.
Tests use only placeholder credentials and fake SDK clients with sockets forbidden.
Research Integrity: **0 errors, 23 warnings, 67 informational findings**; claim
index synchronized (five claims). Both CLI dry runs passed without reading a key.

No live preflight or EXP-0008 trial has occurred. No real API key was read or used.
DEC-0010 and EXP-0008 remain proposed; PR #16 remains draft/unmerged. CI for the
pushed correction commit is checked separately and reported with the handoff.

O7 remains a prospective execution requirement: after reviewing a later live
preflight, pin the exact final harness commit in this log before calibration.
Any intervening code change requires fresh offline checks/CI and a clean live
checkout. No live execution is authorized by this implementation record.

## 2026-09-05 — Live compatibility preflight 01

The first authorized live compatibility preflight was executed from exact harness
commit `c6f6bf7d8d7a2bb5c55fe81f95ea74acf94bd411`.

Run ID: `20260905T233725Z-63c9e1fa`.

Observed configuration:

- requested model: `gpt-5.6-sol`;
- reasoning effort: `high`;
- application state: stateless;
- `store=false`;
- `tools=[]`;
- no Conversation object;
- no `previous_response_id`;
- max output tokens: 2,048;
- SDK retries: 0;
- SDK timeout: 600 seconds;
- SDK version: 3.8.0.

Result: **HTTP 400 `BadRequestError`** after approximately **2.96 seconds**.
The run was correctly recorded as `counts_as_experiment_trial: false`, `valid: false`,
`failure_class: request_or_processing_error`. No EXP-0008 reviewer trial was attempted.
The API key was removed from the local environment immediately after the attempt and
was not present in the supplied artifact.

The preflight therefore succeeded as a gate: it prevented calibration from starting
with an unvalidated live request. It did **not** establish compatibility.

The current error recorder intentionally suppresses raw exception text, response body,
and headers for credential safety. That also suppressed the server's structured error
fields, so the exact cause of the 400 is unresolved. Before another live request, the
next revision should record only the SDK-parsed scalar `code`, `param`, and `type`
fields plus existing status/request ID, with strict character/length checks and secret
redaction. Do not record the raw error message/body/headers.

DEC-0010 and EXP-0008 remain `proposed`. PR #16 remains draft. No calibration run is
authorized until a diagnostic preflight succeeds and the resulting exact harness
commit is pinned.

## 2026-09-05 - Offline structured-error diagnostics after live preflight 01

Live preflight 01 (`20260905T233725Z-63c9e1fa`, harness commit
`c6f6bf7d8d7a2bb5c55fe81f95ea74acf94bd411`) exposed insufficient structured
error diagnostics: `BadRequestError` / HTTP 400 was recorded, but its cause could
not be determined from the credential-safe artifact. This revision does not infer
that cause or retroactively modify the failed preflight record.

The shared error serializer now records only SDK-parsed `code`, `param`, and
`type` as `api_error_code`, `api_error_param`, and `api_error_type`, alongside
the existing safe exception class, HTTP status, request ID, generic detail, and
surrounding record timestamps. Each new field accepts only a plain string of
1-128 ASCII letters/digits/underscores/hyphens/dots/square brackets; missing,
non-string, disallowed-character, overlength, or credential-containing values
become `null`. Dotted/indexed parameter paths are allowed. Neither `str(exc)`,
`exc.message`, `exc.body`, nor raw HTTP responses/headers are accessed.

Offline verification on Windows: all 38 tests passed; Research Integrity reported
0 errors, 23 warnings, and 67 informational notices; the claim index remains
synchronized (5 claims). Regression tests cover parsed-field capture, bounds,
character checks, credential rejection, forbidden raw-content accessors, and
saved preflight/experiment error records. Existing credential-poisoned exception
tests remain in place. GitHub CI must also pass on the pushed revision before
any separately authorized live request.

Client/request settings, retry policy, stimuli, schedule, and validity rules are
unchanged. No additional live preflight or other live API call was made during
this implementation; zero EXP-0008 experiment trials occurred. The existing local
live artifact is preserved and is not added to this implementation commit.
DEC-0010 and EXP-0008 remain `proposed`; PR #16 remains draft. Another live
preflight requires explicit authorization and was not run by this revision.

## 2026-09-05 - Live preflight 02 report and isolated service-tier control

The operator reported live preflight #2, run ID
`20260905T235649Z-418b002a`, using harness commit
`fffa59b0d33b882883ff3845e201142aaf5719af`. It returned HTTP 400
`BadRequestError`; `api_error_code`, `api_error_param`, and `api_error_type`
were all `null`. The cause of the failure remains unresolved.

The operator's environment-contamination check was clean: `OPENAI_BASE_URL`,
`OPENAI_ORG_ID`, `OPENAI_PROJECT_ID`, and `OPENAI_CUSTOM_HEADERS` were unset;
the SDK reported `base_url=https://api.openai.com/v1/`, `organization=None`,
and `project=None`. These are reported diagnostic observations, not a new live
check performed during this implementation.

This isolated revision adds `service_tier: default` to the committed config.
Both preflight and experiment requests explicitly pass that configured value;
both dry-run previews, the experiment manifest, every trial record (including
failures), and preflight records retain it as `service_tier`. This field records
the requested tier, not a claim about a provider-returned tier.

The [Responses API specification](https://developers.openai.com/api/reference/python/resources/responses/methods/create)
states that an omitted service tier behaves as `auto`, which uses Project
configuration. Making it explicit removes an uncontrolled request variable;
it is an experimental control, **not evidence that service tier caused the
HTTP 400 or that this revision fixes it**.

No changes were made to the model, reasoning effort, tools, store, truncation,
prompts/stimuli, retries, timeout, trial schedule, or validity rules.
Offline Windows validation passed: 40 tests; Research Integrity with 0 errors,
23 warnings, and 67 informational notices; synchronized claim index (5 claims);
and both `--dry-run` and `--preflight --dry-run`. Tests cover configured-value
propagation through both request paths, previews, manifests, and saved records.
GitHub CI must also pass on this pushed revision before any separately
authorized live request.

No additional live API call was made, live preflight #3 was not run, and no
EXP-0008 experiment trials were executed. Existing local live artifacts remain
untouched and are not included in this implementation commit. DEC-0010 and
EXP-0008 remain `proposed`; PR #16 remains draft.
