# DEC-0013 — Remove the uncalibrated claim-confidence scalar

```yaml
id: DEC-0013
date: 2026-09-06
status: accepted
title: "Remove the uncalibrated claim-confidence scalar instead of multiplying pseudo-measurement"

context: >
  REV-0008 and Issue #13 identified that all five canonical supported claims carry `confidence: medium` without a calibrated
  rule for what low, medium, or high means. The claim ledger already records scope, evidence edges, caveats, assumptions,
  counterevidence, review provenance, wording risks, and revision conditions. A bounded repository audit found that the only
  executable consumer of the claim-level confidence scalar is the convenience claim index, which duplicates the value and
  checks synchronization. Research Integrity does not use the scalar as an evidentiary predicate.

options_considered:
  - option: "Define thresholds for low / medium / high now"
    advantages:
      - "preserves a compact familiar label"
      - "could make future claims visually comparable"
    problems:
      - "no prospective calibration exists"
      - "the five current claims already all landed at medium, inviting retrospective rubric-fitting"
      - "evidence directness, independence, generalizability, temporal stability, and quality do not naturally collapse into one ordinal value"

  - option: "Replace confidence with several scored dimensions"
    advantages:
      - "makes heterogeneous uncertainty more visible"
      - "could support future filtering or comparison"
    problems:
      - "would create several uncalibrated scores instead of one unless each predicate and consumer is defined"
      - "much of the underlying information already exists in scope, caveats, provenance, evidence relations, and review records"
      - "no current decision or integrity consumer requires a six-axis scorecard"

  - option: "Remove confidence from current canonical claim state and preserve uncertainty in explicit fields"
    advantages:
      - "eliminates pseudo-measurement"
      - "reduces duplicated synchronization work"
      - "keeps uncertainty attached to the actual reason for uncertainty"
      - "adds no new methodology machinery"
    problems:
      - "loses a one-word shorthand"
      - "future consumers needing one specific uncertainty dimension will have to define it explicitly"

decision: >
  ACCEPTED. Remove claim-level `confidence: low | medium | high` from the current canonical claim schema, the five current
  canonical claim records, and the human-facing current claim index. Do not replace it with a composite score or a fixed
  multidimensional ordinal scorecard. Treat `supported` as a bounded project state meaning: supported at the claim's current
  wording and scope by the currently reviewed corpus under the project's current evidence and review policy. It does not mean
  proven, universally true, independently replicated, temporally stable, or high-confidence. Preserve uncertainty through the
  existing explicit fields and relationships. Add a future uncertainty dimension only when its predicate is operationally
  defined and a concrete consumer requires it.

why:
  - "The scalar currently has no calibrated semantics and no discriminative value across the five canonical claims."
  - "The only current machine consumer mechanically duplicates the scalar rather than using it to make an epistemic decision."
  - "The ledger already exposes the underlying reasons for uncertainty more faithfully than one ordinal label."
  - "Deleting unsupported precision is preferable to inventing a larger rubric whose scores would still be editorial judgments."
  - "Historical records should preserve what the project said at the time rather than being rewritten after this decision."

rejected_because:
  - "Operationalizing low/medium/high now is rejected because no prospective calibration or decision threshold exists."
  - "A six-dimension scorecard is rejected because the project has not shown that the added scoring machinery changes a decision or improves reliability."

supersedes: []
superseded_by: []
related_claims:
  - CLM-0001
  - CLM-0002
  - CLM-0003
  - CLM-0004
  - CLM-0005
related_sources: []
related_evidence: []
related_commits:
  - c80bc7ac61f2d9f72ae860e7a22ba5950c788633
```

## Canonical meaning of `supported`

Use this wording in current public/project surfaces:

> **Supported at its current wording and scope by the currently reviewed corpus.**

This is a workflow/evidence-state assertion. It does not imply:

- a calibrated probability that the claim is true;
- universal generalization beyond the recorded scope;
- independence of all supporting evidence or reviews;
- absence of counterevidence;
- temporal stability as models, tools, or evidence change;
- that the current wording will survive future evidence.

## Where uncertainty lives now

The project should prefer the actual uncertainty-bearing structures already present in claim records:

- `scope`;
- `supporting_evidence`, `counterevidence`, and `field_evidence`;
- `assumptions` and `caveats`;
- `what_would_change_our_mind`;
- `wording_risks`;
- synthesis/review provenance and review outcomes;
- claim status and last-review metadata.

These are not converted into a hidden aggregate score.

## Historical compatibility

Historical experiments, adjudications, reviews, and manuscript-development notes that say `medium confidence` remain untouched. They are records of prior project state, not current canonical confidence assertions.

## Reconsideration trigger

Revisit this decision only when a concrete consumer needs a specific uncertainty property and the project can define how that property is observed, what states mean, and what decision changes as a result. Repeated desire for a dashboard-friendly score is not sufficient.

## Basis

See `research/audits/claim-confidence-audit-v1.md` and REV-0008 / Issue #13.
