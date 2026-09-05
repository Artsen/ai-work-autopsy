# DEC-0003 — Prefer the most objective valid verification layer, not a fixed cheapest-first ladder

```yaml
id: DEC-0003
date: 2026-09-05
status: proposed
title: "Verification layers should be selected by validity and residual risk, not a universal fixed ordering"

context: >
  The current verification workflow says to use the cheapest reliable layer available and presents a ladder from
  deterministic checks through primary evidence, independent model review, adversarial review, and human judgment.
  DR-0001 surfaced candidate evidence that attacks the universal ordering. In software, deterministic tests can
  objectively certify an incomplete specification; AI reviewers have error modes of their own; selective escalation
  may outperform blanket review; and reviewer diversity appears dependent on failure type rather than merely model identity.

options_considered:
  - option: "Keep a universal deterministic -> evidence -> AI -> adversarial -> human ladder"
    advantages:
      - simple
      - easy to teach
      - often sensible in software-like domains
    problems:
      - confuses objectivity with completeness
      - implies later layers are always more expensive and more authoritative
      - may hide error classes the first verifier cannot observe
      - overstates evidence for a universal ordering
  - option: "Use the cheapest reliable layer"
    advantages:
      - preserves the original goal of reducing human review burden
      - optimization-oriented
    problems:
      - 'reliable' is underspecified
      - a cheap verifier can be reliably wrong when its oracle is incomplete
      - encourages premature cost optimization before validity is established
  - option: "Use the most objective valid layer available, then escalate by residual uncertainty and error cost"
    advantages:
      - preserves deterministic verification where it is genuinely strong
      - makes oracle adequacy explicit
      - treats AI/human reviewers as fallible detectors rather than magical final gates
      - supports risk-based escalation and complementary checks
    problems:
      - less slogan-friendly
      - requires an error model and judgment about verifier coverage

decision: >
  PROPOSED pending primary-source ingestion. Replace the universal fixed ladder with a verification architecture that
  prefers objective checks when their oracle is valid for the property being tested, then adds complementary evidence,
  model review, adversarial review, or human judgment according to residual uncertainty, error class, and cost of escape.

why:
  - "Passing the test only proves what the test actually tested."
  - "Verification quality depends on both objectivity and oracle adequacy."
  - "Human attention should still be conserved, but cost is not the first criterion if the cheap check cannot see the failure."

rejected_because: []
supersedes: []
superseded_by: []
related_claims: []
related_sources:
  - yu-2025-utboost-candidate
  - cihan-2025-llm-code-review-candidate
  - jung-2024-trust-or-escalate-candidate
related_commits: []
```

## Acceptance gate

Do not mark this decision `accepted` until the cited candidate primary sources have been opened and normalized into source/EVD records.

The current `workflow/VERIFICATION.md` remains canonical until then.
