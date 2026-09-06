# REV-0015 — Issue #24 blind claim-boundary review

## Purpose

Adversarially review the claim pressure created by Issue #24 **before** changing any canonical claim wording or support edges.

This is one blind evidence-only reviewer call, not a blind/informed matched pair.

## Why only one call

The project has no concrete contamination question that requires showing a second reviewer the producer's adjudication. A second same-model call would be provenance-distinct but would not become independent evidence merely because it received more context.

The review therefore spends one call on the thing that has marginal value: a fresh critic seeing the claim/evidence packet without producer reasoning.

## Harness choice

The paired `tools/run_api_review.py` harness always schedules both `blind` and `informed` conditions. Modifying that validated paired-review behavior solely to suppress an unnecessary call would create machinery for the experiment rather than serve the experiment.

REV-0015 instead reuses the already-tested `tools/run_api_research.py` condition runner in its simplest mode:

- exactly one condition;
- `tool_mode: none`;
- GPT-5.6 Sol / High;
- stateless application execution;
- `store: false`;
- zero automatic retries inherited from the shared client policy;
- JSON required for mechanical validity;
- 24,000 output-token ceiling.

That runner itself reuses the review harness's client, security, response-envelope, error-redaction, and validity primitives. The word `research` in the harness filename does not confer epistemic status on the output; REV-0015 remains a model review artifact.

## Blindness boundary

The reviewer receives:

- current/candidate claim wording;
- source-bounded evidence summaries;
- explicit same-source-family dependence;
- caveats and counter-pressure.

The reviewer does **not** receive:

- `research/audits/ISSUE-24-claim-pressure.md`;
- the producer's preferred final adjudication;
- current chat reasoning about which claims should survive;
- external browsing or tools.

This is blindness to the producer's adjudication, not model-prior independence.

## Replacement policy

Exactly one valid completed condition is authorized.

A valid but inconvenient result is never retried. If the request fails before a mechanically valid result exists, preserve the failed artifact and adjudicate whether a replacement is warranted before making another call.

## Downstream rule

The reviewer does not change claims. Its objections are inputs to orchestrator adjudication. Canonical claim changes require a separate explicit decision after the raw result is preserved.
