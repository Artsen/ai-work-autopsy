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
