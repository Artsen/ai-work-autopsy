# CLM-0002 — Direct assistance is not uniformly the best allocation

```yaml
id: CLM-0002
claim: >
  Across the reviewed product-innovation, fact-checking, radiology, cross-domain experimental, meta-analytic, and professional
  workflow evidence, routine direct human-AI assistance was not uniformly superior to alternative arrangements and broad labels
  such as `human + AI` can hide materially different divisions of work and steering authority. In the reviewed meta-analysis,
  human+AI combinations improved on humans alone on average but did not outperform the better standalone actor on average, and
  comparative outcomes varied with task type and relative human/AI capability. These results support treating allocation,
  information structure, and assistance design as task-dependent design variables rather than assuming direct interaction should
  always be maximized. They do not establish a universal routing rule, a complete taxonomy, or imply AI-only operation is
  generally superior.
status: supported
scope: >
  Human-AI task allocation and assistance design in the reviewed product-innovation, binary fact-checking, professional
  radiology, heterogeneous human-AI experimental literature, and one BCG consultant workflow field study represented by
  EVD-0011, EVD-0020, EVD-0021, EVD-0117 through EVD-0119, and EVD-0124. This is a qualitative cross-setting synthesis, not a
  common effect-size claim, not evidence for one scalar called collaboration or interaction intensity, not a prospective routing
  algorithm, and not an exhaustive ontology of human-AI work modes.

supporting_evidence:
  - EVD-0011
  - EVD-0020
  - EVD-0021
  - EVD-0117
  - EVD-0118
  - EVD-0119
  - EVD-0124
supporting_sources: []
counterevidence: []
field_evidence: []

assumptions:
  - "Unlike experiments, a heterogeneous meta-analysis, and a bounded workflow field study can support the proposition that routine direct assistance is not uniformly the best arrangement and that broad human+AI labels conceal different configurations without implying one common outcome or effect size."
  - "Allocation, information structure, assistance design, and decision rights are practitioner-relevant variables, while the evidence does not establish them as the uniquely correct abstraction for all human-AI work."

caveats:
  - "EVD-0011 is positive evidence for AI-assisted individual work, not evidence that less human-AI interaction is better."
  - "EVD-0020 found statistical indistinguishability and negligible incremental assistance in a binary fact-checking setting; it did not show direct assistance was harmful."
  - "EVD-0021's routing result is conditional on the estimated radiology information/behavior environment and does not directly study generative-LLM knowledge work."
  - "EVD-0117 through EVD-0119 come from one preregistered meta-analysis of 106 experiments / 370 effects and must not be counted as 106 independent replications of this claim."
  - "The meta-analysis covers heterogeneous systems, tasks, populations, and a literature window ending in June 2023; its moderator results do not create a universal prospective router."
  - "EVD-0124 is one field study of 244 BCG consultants and supports heterogeneity of collaboration architecture, not a universal or exhaustive Cyborg/Centaur/Self-Automator taxonomy."
  - "The Randazzo source is a working paper, and this claim does not use its skilling observations to rank collaboration modes by overall productivity."
  - "Positive augmentation over humans alone is not the same comparison as synergy over the better standalone actor."
  - "The current evidence does not operationalize a common `interaction intensity` construct."

what_would_change_our_mind:
  - "Matched evidence showing routine direct assistance reliably dominates alternative allocation policies across the kinds of settings represented here."
  - "Evidence that the apparent routing/automation benefits disappear when direct assistance is redesigned under matched information, interface, calibration, and decision-right conditions."
  - "A broader updated evidence base showing that the negative pooled synergy result is an artifact of the older literature window or comparison design and that human+AI combinations reliably exceed the better standalone actor across relevant tasks."
  - "Evidence that apparently different human-AI workflow modes reduce to one practically sufficient interaction model for the decisions this claim addresses."

wording_risks:
  causal: false
  quantitative: true
  universalizing: false
  time_sensitive: true

synthesis_provenance:
  actor: mixed
  model: "GPT-5.6 Sol"
  run_id: "REV-0015 adjudication / Issue #24 / REV-0025 targeted intake"
  context_pack: "EVD-0011, EVD-0020, EVD-0021, EVD-0117, EVD-0118, EVD-0119, EVD-0124; REV-0015 blind claim-boundary review; REV-0025 bounded primary-source intake"
  synthesized_at: "2026-09-11"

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
  - actor: model
    model: "GPT-5.6 Sol"
    run_id: "REV-0025-Randazzo-targeted-intake-20260911"
    blind_to_prior_reasoning: false
    criteria: "Check whether the Randazzo workflow-mode evidence fits the existing allocation/configuration claim without widening it into a universal taxonomy, causal mode ranking, or skilling claim."
    result: pass
    reviewed_at: "2026-09-11"

used_in: []
last_reviewed: "2026-09-11"
notes:
  - "The original `interaction intensity` abstraction was removed in prior review because the evidence did not measure it."
  - "Issue #24 adds a separate augmentation-versus-synergy comparison from EVD-0117 through EVD-0119 without changing the claim into a universal routing rule."
  - "REV-0025 adds one workflow field-study result showing that a broad human-in-the-loop label concealed three observed divisions of steering/execution authority; it does not adopt those labels as the project's own framework."
  - "Same-model review provenance is preserved as provenance-distinct, not epistemically independent confirmation."
  - "Practitioner shorthand: `Direct assistance is a configuration, not a default.` This is writing, not a separate empirical result."
```

## What the expanded evidence adds

The core claim has not changed identity: **routine direct assistance did not uniformly dominate other arrangements, and `human + AI` does not name one stable configuration**.

Issue #24 adds a stronger comparison standard. The reviewed meta-analysis distinguishes:

- **augmentation** — the human+AI combination beats humans alone;
- **synergy** — the combination beats whichever standalone actor is better.

Those are not synonyms. The pooled literature reviewed in EVD-0117 improved over humans alone on average while still falling short of the better standalone actor on average. EVD-0118 and EVD-0119 further show that task type and relative standalone capability materially changed the comparison.

REV-0025 adds a different kind of support. In one field study of 244 BCG consultants, EVD-0124 reports three observed GenAI work modes with different answers to two practical questions: who selects what needs doing, and who determines how it gets done? That does not make `Cyborg`, `Centaur`, and `Self-Automator` a universal ontology. It does give the manuscript empirical backing for the narrower point that a reassuring label like `human in the loop` can hide materially different divisions of authority.

None of this tells us a universal routing rule. It tells us that `put AI next to the human` is not a sufficient optimization principle.

## Evidence roles

- `EVD-0011` keeps the claim from becoming anti-collaboration rhetoric by showing a successful AI-assisted individual configuration.
- `EVD-0020` shows negligible incremental value from supplying AI predictions to delegated human fact-checkers beyond selective automation in that experiment.
- `EVD-0021` shows a professional setting where a more accurate AI signal did not improve average assisted-human performance and conditional assignment was preferred for many cases under the estimated environment.
- `EVD-0117` distinguishes augmentation from synergy and reports the pooled comparison.
- `EVD-0118` shows task type moderated synergy in the reviewed literature.
- `EVD-0119` shows relative standalone human/AI capability strongly moderated whether the combination gained or lost.
- `EVD-0124` shows one professional workflow in which the same broad human-in-the-loop description contained three observed modes with different allocations of steering authority.

The common thread remains **conditional configuration**, not `less interaction`.