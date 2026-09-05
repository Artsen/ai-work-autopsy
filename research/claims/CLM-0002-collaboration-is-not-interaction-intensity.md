# CLM-0002 — Direct assistance is not uniformly the best allocation

```yaml
id: CLM-0002
claim: >
  Across the reviewed product-innovation, fact-checking, and radiology experiments, routine direct human-AI assistance
  was not uniformly superior to alternative arrangements. AI-assisted individuals matched unaided two-person teams on
  solution quality in one product-innovation setting; selective automation was statistically indistinguishable from adding
  AI predictions to delegated human fact-checkers; and conditional human/AI assignment was often preferred to routine
  assisted-human diagnosis under the estimated radiology environment. These results support treating allocation and
  information structure as task-dependent design variables rather than assuming direct assistance should always be maximized.
status: supported
scope: >
  Human-AI task allocation and assistance design in the reviewed product-innovation, binary fact-checking, and professional
  radiology experiments. This is a bounded synthesis of three unlike settings, not a universal claim that less interaction is
  better and not evidence for a common scalar called collaboration or interaction intensity.
confidence: medium

supporting_evidence:
  - EVD-0011
  - EVD-0020
  - EVD-0021
supporting_sources: []
counterevidence: []
field_evidence: []

assumptions:
  - "The three unlike experiments can support a qualitative claim about the non-uniform superiority of routine direct assistance without implying a common effect size or outcome."
  - "Allocation and information structure are practitioner-relevant design variables, while the evidence does not establish them as the uniquely correct abstraction for all human-AI work."

caveats:
  - "EVD-0011 is positive evidence for AI-assisted individual work, not evidence that less human-AI interaction is better."
  - "EVD-0020 found statistical indistinguishability and negligible incremental assistance in a binary fact-checking setting; it did not show direct assistance was harmful."
  - "EVD-0021's routing result is conditional on the estimated radiology information/behavior environment and does not directly study generative LLM workflows."
  - "The studies use different tasks, outcomes, participant populations, AI systems, and comparison structures."
  - "The current evidence does not operationalize a common `interaction intensity` construct."
  - "The radiology and fact-checking mechanisms may be better described as information integration/allocation effects than effects of interaction amount."

what_would_change_our_mind:
  - "Matched evidence showing routine direct assistance reliably dominates alternative allocation policies across the kinds of settings represented here."
  - "Evidence that the apparent routing/automation benefits disappear when direct assistance is redesigned under matched information, interface, calibration, and decision-right conditions."
  - "Evidence that allocation/information variables add little practical explanatory or design value relative to a simpler alternative model in realistic knowledge-work tasks."

wording_risks:
  causal: false
  quantitative: false
  universalizing: false
  time_sensitive: true

synthesis_provenance:
  actor: mixed
  model: "GPT-5.6 Sol"
  run_id: "current ChatGPT project conversation; no stable exported run ID recorded"
  context_pack: "EVD-0011, EVD-0020, EVD-0021, DEC-0004, REV-0004, EXP-0003 matched blind/informed pair"
  synthesized_at: "2026-09-05"

reviews:
  - actor: model
    model: "GPT-5.6 Sol"
    run_id: "REV-0004"
    blind_to_prior_reasoning: false
    criteria: "Producer self-critique using typed evidence/scope/mechanism objections"
    result: revise
    reviewed_at: "2026-09-05"
  - actor: model
    model: "GPT-5.6 High reasoning"
    run_id: "EXP-0003 blind-01"
    blind_to_prior_reasoning: true
    criteria: "Frozen candidate and evidence packet with typed objection rubric; outside research prohibited"
    result: revise
    reviewed_at: "2026-09-05"
  - actor: model
    model: "GPT-5.6 High reasoning"
    run_id: "EXP-0003 informed-01"
    blind_to_prior_reasoning: false
    criteria: "Same frozen candidate/evidence/rubric plus controlled project/producer appendix; blind output hidden"
    result: revise
    reviewed_at: "2026-09-05"

used_in: []
last_reviewed: "2026-09-05"
notes:
  - "Second claim-synthesis pilot and first with prospective EXP-0001 overhead logging."
  - "All three reviews attacked the frozen claim's unmeasured `interaction intensity` abstraction; the supported wording removes it."
  - "External review found no novel material flaw absent from the producer self-critique, but independently confirmed and sharpened the evidence boundaries."
  - "EXP-0003 showed typed objection categories are useful for navigation but too unstable to treat as objective measurements."
  - "Practitioner shorthand: `Direct assistance is a configuration, not a default.` This is writing, not a separate empirical result."
```

## What survived review

The original claim tried to say something appealing but too neat:

> More interaction is not inherently better collaboration.

The problem is that none of the three studies gives us a common meter for `interaction intensity`. The external critics independently caught the same thing the producer self-critique had already found.

What the studies let us say more cleanly is that **routine direct assistance did not uniformly dominate other arrangements**.

That distinction matters. We are no longer pretending the evidence shows a dose-response curve for human-AI interaction. We are saying the arrangement itself—who handles the task, who sees what information, and how work is routed—can matter enough that `always put AI next to the human` is not a defensible default rule.

## Evidence roles

- `EVD-0011` shows a successful AI-assisted individual configuration in bounded product innovation. It prevents this claim from becoming anti-collaboration rhetoric.
- `EVD-0020` directly shows negligible incremental value from supplying AI predictions to delegated human fact-checkers beyond selective automation in that experiment.
- `EVD-0021` directly shows a professional setting where an accurate AI signal did not improve average assisted-human performance and conditional assignment was often preferred under the estimated environment.

The common thread is **conditional configuration**, not `less interaction`.

## Framework implication

This supports the already accepted `DEC-0004`: `COLLABORATE` should not be a compulsory maturity stage. It is one allocation mode among several.

The writing shorthand we can safely carry forward is:

> **Direct assistance is a configuration, not a default.**

That line is a practitioner compression of the bounded claim above, not something the three papers literally tested as a universal law.
