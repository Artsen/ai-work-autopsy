# EXP-0005 Run Log

## Pilot target

- Claim: `CLM-0004`
- Date started: 2026-09-05
- External reviewer configuration: GPT-5.6 High reasoning
- Fixed blind stimulus: `experiments/EXP-0005/stimuli/blind-v1.md`

| Condition | Status | Prior project reasoning visible? | Verdict | Result |
|---|---|---:|---|---|
| Producer self-critique | complete | yes | revise | `reviews/REV-0006-clm-0004-producer-self-critique.md` |
| Blind 01 | complete | no | revise | `experiments/EXP-0005/results/blind-01-gpt-5.6-high.md` |

## Producer baseline

Material concerns already on record before external review:

- the packet shows verifier limitations more directly than it validates the project's full routing architecture;
- oracle adequacy, failure-type-specific reviewer effectiveness, calibration/abstention, and stochastic stability are related but distinct dimensions;
- `residual uncertainty` is not one common calibrated quantity across verifier types;
- general complementary checking/escalation is stronger than the direct evidence;
- `cost/consequence of escape` is risk-engineering synthesis not established by the supplied EVDs;
- EVD-0032 inherits unit-test-ground-truth limitations;
- EVD-0033 measures stability, not truth.

## Blind result

Blind 01 returned `revise`.

Material criticisms substantially overlapped the producer baseline:

1. the packet does not establish that every universal/fixed verifier hierarchy is inferior;
2. property/failure-sensitive verifier selection is a synthesis broader than the directly tested settings;
3. the generic complementary-check/escalation architecture is not validated end to end across domains.

The blind critic also supplied one minor wording sharpening absent from REV-0006: `deterministic tests can certify bad outputs` overstates EVD-0019's operational result; `pass erroneous patches` is more exact.

See `experiments/EXP-0005/adjudication/blind-round-1.md`.

## Outcome

- External conditions required: 1
- External conditions completed: 1
- Novel material defects versus producer baseline: 0
- Novel minor wording sharpenings: 1
- Final claim action: revise, then promote to supported if architecture/evidence boundary remains explicit
- Decision action: keep DEC-0003 accepted as a project architecture, but amend its evidence boundary so it is not read as proof that routing universally dominates every possible fixed hierarchy

## Experimental discipline

The frozen external stimulus is now complete and may be superseded by the adjudicated claim wording.

No informed duplicate is required. EXP-0004 already established that matched informed runs should be reserved for a concrete context-contamination question rather than repeated by ritual.

Compare underlying objection propositions before labels/verdicts.