# CLM-0004 — Verifier type is not verifier validity

```yaml
id: CLM-0004
claim: >
  Verifier type alone does not determine verification quality. In the reviewed settings, incomplete deterministic test
  oracles passed erroneous patches; LLM reviewers showed substantial error, failure-dependent effectiveness, and judgment
  instability; and calibrated abstention successfully routed uncertain preference judgments. These findings support
  evaluating a verifier against the property or reference it is intended to establish and its known failure or uncertainty
  characteristics rather than assuming a universal ranking from verifier type alone. They motivate, but do not by themselves
  validate, a broader architecture of complementary checks and escalation; those choices remain task- and risk-specific.
status: supported
scope: >
  Cross-study synthesis from reviewed software-testing, LLM-as-a-judge, cross-model auditing, and LLM code-review evidence
  represented by EVD-0019 and EVD-0030 through EVD-0033. The claim rejects assuming context-independent authority from
  verifier category; it does not establish that every fixed hierarchy is inferior, that one routing architecture is universally
  optimal, or that the same verifier mix applies across code, factual research, preference evaluation, and professional tasks.
confidence: medium

supporting_evidence:
  - EVD-0019
  - EVD-0030
  - EVD-0031
  - EVD-0032
  - EVD-0033
supporting_sources: []
counterevidence: []
field_evidence: []

assumptions:
  - "The distinct verifier studies can support an abstract principle that verifier adequacy is conditional on what is being measured or checked without implying one common routing variable."
  - "Property/reference adequacy, known failure specificity, calibration, and stability are useful dimensions for evaluating a verifier even though they are operationalized differently across the evidence."

caveats:
  - "EVD-0019 is software-specific and shows incomplete test-oracle coverage, not that deterministic verification is generally inferior."
  - "EVD-0030 targets human preference agreement and directly validates calibrated abstention/escalation only in its studied evaluation regime."
  - "EVD-0031 assumes the tested bias/failure category is known; it does not establish a general router for latent or unknown failures."
  - "EVD-0032 evaluates HumanEval-style code against unit-test-derived labels that themselves inherit oracle-completeness limitations."
  - "EVD-0033 measures judge stability rather than factual correctness; repeated agreement can stabilize a biased judge without making it true."
  - "The packet motivates complementary checking and escalation more directly than it proves a general end-to-end routing architecture."
  - "A fixed hierarchy could in principle encode valid property-sensitive checks, calibration, and escalation; this evidence does not compare all such architectures."
  - "Cost of an escaped failure is part of the project's risk-engineering policy, not a quantity directly validated by this packet."

what_would_change_our_mind:
  - "Strong evidence that verifier category alone predicts validity or reliability across failure classes well enough that property/reference-specific evaluation adds negligible value."
  - "Matched evidence showing a simple type-level ordering performs as well as or better than property/failure-aware selection across relevant domains and costs."
  - "Evidence that the abstract verifier-adequacy principle is too weak to improve decisions beyond simpler guidance such as use a strong verifier."

wording_risks:
  causal: false
  quantitative: false
  universalizing: false
  time_sensitive: true

synthesis_provenance:
  actor: mixed
  model: "GPT-5.6 Sol"
  run_id: "current ChatGPT project conversation; no stable exported run ID recorded"
  context_pack: "EVD-0019, EVD-0030, EVD-0031, EVD-0032, EVD-0033; DEC-0003; REV-0006; EXP-0005 blind review"
  synthesized_at: "2026-09-05"

reviews:
  - actor: model
    model: "GPT-5.6 Sol"
    run_id: "current producing project conversation"
    blind_to_prior_reasoning: false
    criteria: "producer self-critique against verifier evidence, architecture overreach, uncertainty, complementarity, and decision confirmation bias"
    result: revise
    reviewed_at: "2026-09-05"
  - actor: model
    model: "GPT-5.6 High reasoning"
    run_id: "EXP-0005 blind-01"
    blind_to_prior_reasoning: true
    criteria: "frozen evidence-only audit of empirical support versus practitioner verification architecture"
    result: revise
    reviewed_at: "2026-09-05"

used_in:
  - DEC-0003
  - workflow/VERIFICATION.md
last_reviewed: "2026-09-05"
notes:
  - "Fourth claim-synthesis pilot and first ordinary claim review using the reduced one-blind-critic burden."
  - "The frozen candidate said verification should not use a universal verifier hierarchy and presented complementary routing more strongly than the packet warranted."
  - "Producer and blind critic independently converged that the evidence supports conditional verifier adequacy more directly than universal architectural superiority."
  - "Blind review added a minor wording correction: EVD-0019 directly shows original tests passing erroneous patches; `certify bad outputs` sounded stronger than the operational benchmark result."
  - "DEC-0003 remains an accepted project design decision, but its evidence boundary is amended alongside this claim: routing is the project's chosen architecture, not a theorem that every possible fixed hierarchy is inferior."
```

## What the evidence actually supports

The evidence damages the idea that verifier **category** determines verifier **authority**.

### Deterministic checks

`EVD-0019` shows that repeatable executable tests can pass erroneous patches when the oracle is incomplete.

That is not an argument against deterministic verification. It is an argument against confusing objective execution with complete specification.

### LLM reviewers

`EVD-0032` shows substantial classification and repair error against the study's test-derived labels.

`EVD-0031` shows something more structural: auditor usefulness varied by the tested failure class, and a selector calibrated to known bias types beat the strongest fixed auditor in that setting.

`EVD-0033` shows that one LLM-judge call can also be a noisy measurement. Stability and correctness remain different questions.

### Abstention and escalation

`EVD-0030` demonstrates a concrete selective-evaluation regime in which calibrated LLM judges can abstain and escalate uncertain preference judgments instead of forcing every case to receive a verdict.

That is direct evidence for **a routing mechanism in one setting**, not proof of our entire cross-domain verification architecture.

## The synthesis

The durable evidence-backed principle is:

> **Verifier type is not verifier validity. Ask what this check actually establishes.**

A check can be objective but incomplete, powerful but failure-specific, useful but inaccurate, or stable only after aggregation.

That supports evaluating verifier adequacy against the intended property/reference and known failure conditions rather than granting authority based on whether the verifier happens to be a test, an AI critic, or a human.

## Architecture boundary

The project's broader operating architecture still says:

> **Verification is routing, not a staircase.**

But CLM-0004 does not pretend the cited studies proved that architecture is universally superior.

Complementary checks, escalation destinations, residual-risk thresholds, and cost-of-escape decisions remain **practitioner engineering choices informed by evidence**. The distinction is deliberate: an operating decision can be reasonable without being uniquely established by the studies that motivated it.
