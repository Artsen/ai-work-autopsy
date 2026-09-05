# CLM-0002 — More interaction is not inherently better collaboration

```yaml
id: CLM-0002
claim: >
  More human-AI interaction should not be treated as inherently better collaboration. Across the reviewed experiments,
  effective arrangements included AI-augmented individual work, selective automation, and conditional routing; routine
  direct assistance was not uniformly superior. The useful unit of design is the allocation of work, information, and
  decision authority—not interaction intensity by itself.
status: proposed
scope: >
  Human-AI task allocation and assistance design in the reviewed product-innovation, fact-checking, and professional
  radiology experiments. This is not a universal claim that less interaction is better, nor a claim that these three
  settings directly measure a common scalar called collaboration intensity.
confidence: medium

supporting_evidence:
  - EVD-0011
  - EVD-0020
  - EVD-0021
supporting_sources: []
counterevidence: []
field_evidence: []

assumptions:
  - "The compared arrangements are informative about collaboration design even though the studies do not share one standardized interaction-intensity measure."
  - "Allocation of work/information is a more useful practitioner framing than treating human-AI interaction as a maturity ladder."

caveats:
  - "EVD-0011 is positive evidence for substantial AI-assisted individual work and should prevent an anti-collaboration reading."
  - "EVD-0020 is a binary fact-checking task; its selective-automation result does not establish optimal allocation for open-ended generative work."
  - "EVD-0021 is a structured medical-expert setting and does not directly study LLM workflows."
  - "The three studies use different tasks, outcomes, participant populations, and AI systems."
  - "More interaction may be beneficial in settings not represented by these EVDs."

what_would_change_our_mind:
  - "Repeated controlled evidence showing that increasing human-AI interaction intensity reliably improves important outcomes across matched task/allocation conditions."
  - "Evidence that routing/automation benefits in the cited studies disappear when compared against well-designed interactive assistance under matched information conditions."
  - "Evidence that the proposed allocation framing is less predictive/useful than a simpler collaboration-intensity model in realistic knowledge-work tasks."

wording_risks:
  causal: true
  quantitative: false
  universalizing: true
  time_sensitive: true

synthesis_provenance:
  actor: mixed
  model: "GPT-5.6 Sol"
  run_id: "current ChatGPT project conversation; no stable exported run ID recorded"
  context_pack: "EVD-0011, EVD-0020, EVD-0021, DEC-0004"
  synthesized_at: "2026-09-05"

reviews: []
used_in: []
last_reviewed: "2026-09-05"
notes:
  - "Second claim-synthesis pilot. Started after EXP-0001 prospective cost log was opened."
  - "Initial wording intentionally preserves the project's existing allocation hypothesis so critics can test whether the evidence actually earns it."
```

## Why this claim matters

The easy story about AI fluency is that users mature from asking questions into richer and richer collaboration with the model.

Our current evidence does not support treating interaction intensity as the maturity axis.

One experiment found that AI-augmented individuals could reproduce some benefits of two-person human teams. Another found that selectively automating confident cases captured essentially all of the value of directly assisting humans in its fact-checking setting. A professional-radiology experiment found that routine AI predictions did not improve average human diagnostic quality and that conditional routing was often preferred under the estimated environment.

The claim under test is therefore not "collaboration is bad." It is closer to:

> **Do not confuse more interaction with a better allocation.**

The dangerous part is that `interaction intensity` is our synthesis language, not a variable these three studies all directly measured. That is exactly what the review phase needs to attack.
