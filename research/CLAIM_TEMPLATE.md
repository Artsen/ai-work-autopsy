# Claim Record Template

```yaml
id: CLM-0001
claim: ""
status: proposed | supported | contested | rejected | superseded
scope: ""
confidence: low | medium | high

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
- how strong the evidence is;
- where the evidence is weak;
- what competing explanation exists;
- what evidence would force us to revise it.

Do not use `supported` to mean "we found a source that sounds similar." Support should match the actual scope and wording of the claim.

Prefer `supporting_evidence` over source-level handwaving. A whole paper rarely supports a sentence; particular EVD records do.

Record enough synthesis/review provenance to detect when a producer, critic, and final reviewer are really the same epistemic event wearing different hats.
