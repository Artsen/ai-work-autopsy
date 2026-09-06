# CLM-0002 — Direct assistance is not uniformly the best allocation

```yaml
id: CLM-0002
claim: >
  Across the reviewed product-innovation, fact-checking, radiology, and cross-domain experimental evidence, routine direct
  human-AI assistance was not uniformly superior to alternative arrangements. In the reviewed meta-analysis, human+AI
  combinations improved on humans alone on average but did not outperform the better standalone actor on average, and
  comparative outcomes varied with task type and relative human/AI capability. These results support treating allocation,
  information structure, and assistance design as task-dependent design variables rather than assuming direct interaction
  should always be maximized. They do not establish a universal routing rule or imply AI-only operation is generally superior.
status: supported
scope: >
  Human-AI task allocation and assistance design in the reviewed product-innovation, binary fact-checking, professional
  radiology, and heterogeneous human-AI experimental literature represented by EVD-0011, EVD-0020, EVD-0021, and
  EVD-0117 through EVD-0119. This is a qualitative cross-setting synthesis, not a common effect-size claim, not evidence for
  one scalar called collaboration or interaction intensity, and not a prospective routing algorithm.

supporting_evidence:
  - EVD-0011
  - EVD-0020
  - EVD-0021
  - EVD-0117
  - EVD-0118
  - EVD-0119
supporting_sources: []
counterevidence: []
field_evidence: []

assumptions:
  - "Unlike experiments and a heterogeneous meta-analysis can support the bounded proposition that routine direct assistance is not uniformly the best arrangement without implying one common outcome or effect size."
  - "Allocation, information structure, and assistance design are practitioner-relevant variables, while the evidence does not establish them as the uniquely correct abstraction for all human-AI work."

caveats:
  - "EVD-0011 is positive evidence for AI-assisted individual work, not evidence that less human-AI interaction is better."
  - "EVD-0020 found statistical indistinguishability and negligible incremental assistance in a binary fact-checking setting; it did not show direct assistance was harmful."
  - "EVD-0021's routing result is conditional on the estimated radiology information/behavior environment and does not directly study generative-LLM knowledge work."
  - "EVD-0117 through EVD-0119 come from one preregistered meta-analysis of 106 experiments / 370 effects and must not be counted as 106 independent replications of this claim."
  - "The meta-analysis covers heterogeneous systems, tasks, populations, and a literature window ending in June 2023; its moderator results do not create a universal prospective router."
  - "Positive augmentation over humans alone is not the same comparison as synergy over the better standalone actor."
  - "The current evidence does not operationalize a common `interaction intensity` construct."

what_would_change_our_mind:
  - "Matched evidence showing routine direct assistance reliably dominates alternative allocation policies across the kinds of settings represented here."
  - "Evidence that the apparent routing/automation benefits disappear when direct assistance is redesigned under matched information, interface, calibration, and decision-right conditions."
  - "A broader updated evidence base showing that the negative pooled synergy result is an artifact of the older literature window or comparison design and that human+AI combinations reliably exceed the better standalone actor across relevant tasks."

wording_risks:
  causal: false
  quantitative: true
  universalizing: false
  time_sensitive: true

synthesis_provenance:
  actor: mixed
  model: "GPT-5.6 Sol"
  run_id: "REV-0015 adjudication / Issue #24"
  context_pack: "EVD-0011, EVD-0020, EVD-0021, EVD-0117, EVD-0118, EVD-0119; REV-0015 blind claim-boundary review"
  synthesized_at: "2026-09-06"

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
  - actor: model
    model: "GPT-5.6 Sol"
    run_id: "REV-0015 / 20260906T230043Z-7eae052a"
    blind_to_prior_reasoning: true
    criteria: "Frozen Issue #24 claim-boundary packet; no tools; attack allocation, meta-analysis scope, and claim role"
    result: pass
    reviewed_at: "2026-09-06"

used_in: []
last_reviewed: "2026-09-06"
notes:
  - "The original `interaction intensity` abstraction was removed in prior review because the evidence did not measure it."
  - "Issue #24 adds a separate augmentation-versus-synergy comparison from EVD-0117 through EVD-0119 without changing the claim into a universal routing rule."
  - "Same-model review provenance is preserved as provenance-distinct, not epistemically independent confirmation."
  - "Practitioner shorthand: `Direct assistance is a configuration, not a default.` This is writing, not a separate empirical result."
```

## What the expanded evidence adds

The core claim has not changed identity: **routine direct assistance did not uniformly dominate other arrangements**.

Issue #24 adds a stronger comparison standard. The reviewed meta-analysis distinguishes:

- **augmentation** — the human+AI combination beats humans alone;
- **synergy** — the combination beats whichever standalone actor is better.

Those are not synonyms. The pooled literature reviewed in EVD-0117 improved over humans alone on average while still falling short of the better standalone actor on average. EVD-0118 and EVD-0119 further show that task type and relative standalone capability materially changed the comparison.

That does not tell us a universal routing rule. It tells us that `put AI next to the human` is not a sufficient optimization principle.

## Evidence roles

- `EVD-0011` keeps the claim from becoming anti-collaboration rhetoric by showing a successful AI-assisted individual configuration.
- `EVD-0020` shows negligible incremental value from supplying AI predictions to delegated human fact-checkers beyond selective automation in that experiment.
- `EVD-0021` shows a professional setting where a more accurate AI signal did not improve average assisted-human performance and conditional assignment was preferred for many cases under the estimated environment.
- `EVD-0117` distinguishes augmentation from synergy and reports the pooled comparison.
- `EVD-0118` shows task type moderated synergy in the reviewed literature.
- `EVD-0119` shows relative standalone human/AI capability strongly moderated whether the combination gained or lost.

The common thread remains **conditional configuration**, not `less interaction`.
