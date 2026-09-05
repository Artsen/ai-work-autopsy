# CLM-0004 — Verification is routing, not a staircase

```yaml
id: CLM-0004
claim: >
  Verification should be selected by the property or failure class a check can validly observe, not by a universal
  hierarchy of verifier types. Across the reviewed evidence, deterministic tests can certify bad outputs when the oracle
  is incomplete; LLM reviewers can be useful yet inaccurate, failure-specific, or unstable; and calibrated abstention can
  route uncertain judgments rather than force a verdict. These results support a verification architecture that makes
  oracle adequacy and residual uncertainty explicit, then adds complementary checks or escalation when the first verifier
  cannot cover the consequential failure.
status: proposed
scope: >
  Verification architecture synthesized from reviewed software-testing, LLM-as-a-judge, cross-model auditing, and
  LLM code-review evidence represented by EVD-0019 and EVD-0030 through EVD-0033. This is not a claim that one routing
  policy has been directly compared against every fixed verification hierarchy, nor that the same verifier mix is optimal
  across code, factual research, preference evaluation, and other professional tasks.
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
  - "Evidence from distinct verifier settings can support a common design principle without implying that they instantiate one shared benchmark or one universal routing algorithm."
  - "A verifier's usefulness can be discussed in terms of what property or failure surface it can observe even though the reviewed studies operationalize that idea differently."
  - "Residual uncertainty can justify additional checking or escalation even though the packet does not directly compare every possible escalation path."

caveats:
  - "EVD-0019 is software-specific and shows oracle incompleteness, not the optimal architecture for non-software work."
  - "EVD-0030 targets human preference agreement, not objective factual truth, and its calibrated cascade is domain-specific."
  - "EVD-0031 assumes known bias categories and does not establish a general-purpose reviewer router."
  - "EVD-0032 evaluates HumanEval-style code and inherits limitations from unit-test-derived labels."
  - "EVD-0033 measures judge stability rather than factual correctness; repetition can stabilize a biased judge without making it correct."
  - "The evidence establishes limitations and conditional reviewer usefulness more directly than it validates the project's full proposed verification architecture."

what_would_change_our_mind:
  - "Strong cross-domain evidence that a simple fixed verifier ordering performs as well as or better than failure-aware routing across matched tasks, costs, and escape risks."
  - "Evidence that oracle adequacy or reviewer failure specificity adds little practical value once a stronger universal verifier is available."
  - "Evidence that the routing principle is too abstract to predict verifier choices or improve outcomes relative to simpler guidance such as use multiple checks."

wording_risks:
  causal: false
  quantitative: false
  universalizing: true
  time_sensitive: true

synthesis_provenance:
  actor: mixed
  model: "GPT-5.6 Sol"
  run_id: "current ChatGPT project conversation; no stable exported run ID recorded"
  context_pack: "EVD-0019, EVD-0030, EVD-0031, EVD-0032, EVD-0033; DEC-0003; workflow/VERIFICATION.md"
  synthesized_at: "2026-09-05"

reviews:
  - actor: model
    model: "GPT-5.6 Sol"
    run_id: "current producing project conversation"
    blind_to_prior_reasoning: false
    criteria: "producer self-critique against EVD scope, routing dimensions, architecture overreach, and framework confirmation bias"
    result: revise
    reviewed_at: "2026-09-05"
used_in: []
last_reviewed: "2026-09-05"
notes:
  - "Fourth claim-synthesis pilot."
  - "This candidate intentionally tests whether the accepted verification architecture is empirically earned or whether the project has converted several verifier limitations into a framework-shaped normative rule."
  - "REV-0006 preserves the frozen wording but records that the evidence supports verifier-scope matching more directly than the project's full routing architecture."
```

## Why this claim matters

The project already accepted DEC-0003 and rewrote its workflow around the slogan:

> **Verification is routing, not a staircase.**

That makes this claim dangerous in a useful way. The repository has already operationalized the idea before the claim layer formally tested it.

The evidence clearly damages several naive rules:

- deterministic does not mean complete;
- another AI is not a truth oracle;
- stronger models are not uniformly better auditors for every failure;
- a single LLM-judge call can be unstable;
- uncertainty can sometimes be routed rather than hidden behind a forced verdict.

The unresolved question is whether those observations genuinely support the broader architecture we adopted, or only a weaker warning:

> **Every verifier has a scope. Know what yours actually proves.**

The review phase should be willing to narrow the claim, revise DEC-0003 later, or demote the slogan if the evidence does not support the architecture.