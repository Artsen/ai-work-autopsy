# EXP-0005 — Blind external audit of CLM-0004 verification routing

```yaml
id: EXP-0005
status: complete
title: "Test whether verifier limitations warrant a routing architecture"

question: >
  Does the reviewed evidence support the frozen CLM-0004 verification-routing claim, or does the project turn several
  domain-specific verifier limitations into a broader normative architecture than the evidence warrants?

pilot_claim:
  - CLM-0004

conditions:
  producer_self_critique: >
    REV-0006 is the correlated baseline from the producing project conversation. It can see DEC-0003 and the project's
    existing verification philosophy and is explicitly not independent.
  blind_critic: >
    One fresh GPT-5.6 High reasoning session received only the frozen CLM-0004 candidate, neutral summaries of
    EVD-0019 and EVD-0030 through EVD-0033, and an objection-first rubric. It received no project framework, DEC-0003,
    workflow/VERIFICATION.md, producer self-critique, repo access, or web research.

controls:
  - "Frozen candidate wording and evidence packet before the external review."
  - "Critic run in a separate temporary chat outside the project."
  - "GPT-5.6 High reasoning used as reported by the user."
  - "No web, GitHub, paper retrieval, or outside evidence permitted."
  - "Critic was not told that the project had already accepted a verification-routing decision."
  - "Underlying criticism propositions compared before verdict/category labels."

metrics:
  substantive_objection_count: 5
  validated_material_objection_count: 3
  novel_material_objections_vs_producer: 0
  novel_minor_wording_sharpenings: 1
  false_positive_objection_count: 0
  human_copy_paste_steps: 1
  fresh_model_calls: 1

analysis_result: >
  Producer and blind critic converged on the same material distinction: the packet directly establishes verifier-specific
  limits and some local routing mechanisms more strongly than it validates the project's full cross-domain routing
  architecture. The blind critic sharpened the universal-hierarchy wording and added one minor lexical correction to
  EVD-0019 (`pass erroneous patches` is more exact than `certify bad outputs`).

outcome: >
  CLM-0004 was narrowed and promoted to supported at medium confidence. DEC-0003 remains accepted as the project's
  operating decision, but its record now explicitly distinguishes an evidence-informed architecture from a universal
  empirical claim that routing dominates every possible fixed hierarchy. workflow/VERIFICATION.md now carries the same
  architecture/evidence boundary.

related_claims:
  - CLM-0004
related_decisions:
  - DEC-0003
  - DEC-0006
```

## Result

The experiment succeeded at its main purpose: it prevented an accepted project decision from being laundered back into the claim ledger as though the motivating studies uniquely proved the architecture.

The final evidence-backed principle is narrower than the original slogan:

> **Verifier type is not verifier validity. Ask what this check actually establishes.**

The project still chooses routing as its operating architecture, but complementary checks, escalation destinations, residual-risk thresholds, and cost-of-escape decisions are identified as practitioner engineering rather than direct experimental findings.

## External-review burden result

The one-blind-review policy worked as intended.

- one user copy/paste;
- one fresh external call;
- zero novel material defects versus the producer baseline;
- one useful minor wording correction;
- strong independent confirmation of the architecture-overreach problem.

No informed duplicate was needed.

This does **not** prove future blind reviews will always be worth their cost. It is another field case for EXP-0001's larger overhead question.

## Files

- frozen stimulus: `experiments/EXP-0005/stimuli/blind-v1.md`
- raw result: `experiments/EXP-0005/results/blind-01-gpt-5.6-high.md`
- adjudication: `experiments/EXP-0005/adjudication/blind-round-1.md`
- producer baseline: `reviews/REV-0006-clm-0004-producer-self-critique.md`
