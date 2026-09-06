# Claim Record Template

```yaml
id: CLM-0001
claim: ""
status: proposed | supported | contested | rejected | superseded
scope: ""

supporting_evidence: []
supporting_sources: []
counterevidence: []
field_evidence: []

assumptions: []
caveats: []
what_would_change_our_mind: []

wording_risks:
  causal: false
  quantitative: false
  universalizing: false
  time_sensitive: false

synthesis_provenance:
  actor: human | model | mixed | unknown
  model: ""
  run_id: ""
  context_pack: ""
  synthesized_at: ""

reviews:
  - actor: human | model | mixed | unknown
    model: ""
    run_id: ""
    blind_to_prior_reasoning: true | false | unknown
    criteria: ""
    result: pass | revise | dispute | unknown
    reviewed_at: ""

used_in: []
last_reviewed: ""
notes: []
```

## Claim discipline

Every important claim should be easy to attack.

A good record makes it obvious:

- what we think is true;
- why we think it;
- where the evidence is strong or weak;
- where the claim applies and where it does not;
- what competing explanation exists;
- what evidence would force us to revise it.

Do not use `supported` to mean "we found a source that sounds similar." In this project, `supported` means **supported at its current wording and scope by the currently reviewed corpus** under the current evidence/review policy. It does not mean proven, universally true, independently replicated, temporally stable, or high-confidence.

Prefer `supporting_evidence` over source-level handwaving. A whole paper rarely supports a sentence; particular EVD records do.

Preserve uncertainty in the fields that explain it: scope, caveats, counterevidence, assumptions, what-would-change-our-mind, wording risks, evidence relationships, and review provenance. Do not collapse those judgments into a claim-level confidence score unless a future operationally defined consumer earns one.

Record enough synthesis/review provenance to detect when a producer, critic, and final reviewer are really the same epistemic event wearing different hats.
