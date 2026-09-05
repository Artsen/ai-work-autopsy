# DEC-0003 — Prefer validity-aware verification over a presumed verifier ladder

```yaml
id: DEC-0003
date: 2026-09-05
status: accepted
title: "Use validity-aware verification routing as the project's operating architecture, without claiming universal superiority over every fixed hierarchy"

context: >
  The original verification workflow said to use the cheapest reliable layer available and presented a fixed ladder
  from deterministic checks through primary evidence, independent model review, adversarial review, and human judgment.
  Primary-source ingestion gave us enough evidence to reject treating that type-level ordering as automatically valid.
  UTBoost shows that deterministic tests can objectively execute an incomplete specification. LLM code-review experiments
  show useful but limited reviewer accuracy against their study labels. Selective-evaluation research demonstrates calibrated
  abstention/escalation in one preference-evaluation regime. Cross-model auditing and repeated-judge experiments show that
  reviewer usefulness can be failure-specific and that individual judge calls can be unstable.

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
      - a cheap verifier can be repeatably wrong when its oracle is incomplete
      - encourages premature cost optimization before validity is established
  - option: "Use a validity-aware routing architecture as the project's operating policy"
    advantages:
      - preserves deterministic verification where it is genuinely strong
      - makes oracle adequacy explicit
      - treats AI/human reviewers as fallible detectors rather than magical final gates
      - permits abstention, routing, and complementary checks where useful
      - reserves scarce human attention for unresolved ambiguity and risk that cheaper checks cannot settle
    problems:
      - less slogan-friendly
      - requires thinking about failure classes and verifier coverage
      - the full architecture is practitioner synthesis rather than a universally validated empirical result

decision: >
  For this project, replace the presumed fixed verifier ladder with a validity-aware verification architecture. First define
  the property/error class that matters. Prefer checks that validly observe that property, and treat oracle/reference adequacy
  as part of verification. Where the chosen check leaves important failures unresolved, consider complementary evidence,
  additional review, abstention, or escalation. Route unresolved or high-cost ambiguity according to task and risk rather
  than assuming deterministic, model-based, or human review has universal authority because of verifier type or pipeline position.

why:
  - "Passing the test only proves what the test actually tested."
  - "Verifier category does not itself establish oracle adequacy or error coverage."
  - "An AI critic is another detector, not a magic truth machine."
  - "EVD-0030 demonstrates that uncertainty can be a routing decision in at least one selective-evaluation setting."
  - "EVD-0032 shows meaningful AI-review utility alongside a substantial error ceiling against the study labels."
  - "EVD-0031 and EVD-0033 show that reviewer usefulness and stability can be conditional rather than intrinsic properties of a reviewer type."

rejected_because: []
supersedes: []
superseded_by: []
related_claims:
  - CLM-0004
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

## Evidence boundary added after CLM-0004

`CLM-0004` forced a distinction this decision did not originally state sharply enough.

The reviewed evidence supports:

- incomplete deterministic oracles can pass erroneous patches;
- auditor effectiveness can vary by a known tested failure class;
- LLM reviewers can have substantial error in bounded settings;
- individual LLM-judge calls can be unstable;
- calibrated abstention/escalation can work in a studied LLM-judge regime.

The reviewed evidence does **not** directly establish:

- that every conceivable fixed hierarchy is inferior;
- that the project's full cross-domain routing architecture is universally optimal;
- one common residual-uncertainty quantity across verifier types;
- that complementary checks always reduce error;
- that human review is the universal final escalation destination;
- the project's cost-of-escape policy as an empirical law.

DEC-0003 remains accepted because it is an **operating decision under evidence and uncertainty**, not because the cited studies uniquely prove it.

A fixed hierarchy could in principle encode valid property-sensitive checks and calibrated branching. What this project rejects is **assuming authority from verifier type or pipeline position without checking what the verifier actually establishes**.

## Operational consequence

`workflow/VERIFICATION.md` remains a routing architecture rather than a staircase.

Start by asking **what failure are we trying to catch?** Then choose a check that can actually observe it, characterize what it cannot establish, and decide whether additional checking or escalation is warranted for this task.

The architecture is evidence-informed engineering. It is not a theorem that routing dominates every possible fixed hierarchy.
