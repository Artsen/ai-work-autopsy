# DEC-0003 — Prefer the most objective valid verification layer, not a fixed cheapest-first ladder

```yaml
id: DEC-0003
date: 2026-09-05
status: accepted
title: "Verification layers should be selected by validity and residual risk, not a universal fixed ordering"

context: >
  The original verification workflow said to use the cheapest reliable layer available and presented a fixed ladder
  from deterministic checks through primary evidence, independent model review, adversarial review, and human judgment.
  Primary-source ingestion now gives us enough evidence to reject that as a universal ordering. UTBoost shows that
  deterministic tests can objectively certify an incomplete specification. LLM code-review experiments show useful but
  inadequate standalone reviewer accuracy. Selective-evaluation research shows that calibrated abstention/escalation can
  provide stronger guarantees than trusting every judge verdict. Cross-model auditing and repeated-judge experiments show
  that reviewer quality is failure-specific and individual judge calls can be unstable.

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
      - "'reliable' is underspecified"
      - a cheap verifier can be reliably wrong when its oracle is incomplete
      - encourages premature cost optimization before validity is established
  - option: "Use the most objective valid layer available, then add complementary checks and escalate by residual risk"
    advantages:
      - preserves deterministic verification where it is genuinely strong
      - makes oracle adequacy explicit
      - treats AI/human reviewers as fallible detectors rather than magical final gates
      - supports calibrated abstention, routing, and complementary checks
      - reserves scarce human attention for ambiguity and expensive residual risk
    problems:
      - less slogan-friendly
      - requires thinking about failure classes and verifier coverage

decision: >
  Replace the universal fixed ladder with a verification architecture. First define the property/error class that matters.
  Prefer the most objective valid check available for that property. Treat oracle adequacy as part of verification. Add
  complementary evidence or reviewers for failures the first check cannot observe. Allow automated reviewers to abstain
  or escalate when confidence is insufficient. Route unresolved or high-cost ambiguity to human judgment. No verifier—
  deterministic, model-based, or human—receives universal authority merely because it appears later in a pipeline.

why:
  - "Passing the test only proves what the test actually tested."
  - "Verification quality depends on objectivity, oracle adequacy, and error coverage."
  - "An AI critic is another detector, not a magic truth machine."
  - "EVD-0030 shows that uncertainty can be a routing decision instead of a forced verdict."
  - "EVD-0032 shows meaningful AI-review utility alongside an accuracy ceiling far below unattended approval."
  - "EVD-0031 and EVD-0033 show that reviewer choice and reviewer stability must themselves be calibrated."

rejected_because: []
supersedes: []
superseded_by: []
related_claims: []
related_sources:
  - yu-2025-utboost
  - jung-2024-trust-or-escalate
  - cihan-2025-llm-code-review
  - wang-2026-chain-of-models
  - yagubyan-2026-coin-flip-judge
related_evidence:
  - EVD-0019
  - EVD-0030
  - EVD-0031
  - EVD-0032
  - EVD-0033
related_commits: []
```

## Operational consequence

`workflow/VERIFICATION.md` should be read as a routing architecture, not a staircase.

Start by asking **what failure are we trying to catch?** Then choose the verifier that can actually observe it, calibrate uncertainty where possible, and escalate what remains.
