# Section 6 prose support audit V0

Status: **semantic-drift / support audit of `06-success-can-answer-wrong-question-v0.md`**

Canonical comparison set:

- `CLM-0005`
- `CLM-0006`
- `CLM-0007`
- their listed EVD support/counter-pressure

This audit asks whether the prose changed certainty, scope, causality, aggregation level, or evidence role while becoming more readable.

## Result

**Core argument survives. Revision required in a few interpretation-heavy sentences before freezing the pilot.**

No new empirical claim is needed.

## Findings

### 1. Assisted performance versus unaided performance

**Pass.**

The Bastani discussion preserves the canonical boundary:

- favorable assisted-practice results are separated from later unassisted-exam performance;
- the unrestricted condition's 17% worse-than-control exam result is not generalized into `AI causes deskilling`;
- the guardrailed tutor is correctly described as avoiding the same penalty without producing a positive unassisted-exam effect over control;
- Brynjolfsson outage evidence is retained as suggestive counter-pressure rather than treated as a matched replication.

No material drift found.

### 2. Local versus collective/organizational outcomes

**Pass with one sentence to narrow.**

The Doshi/Hauser discussion correctly avoids turning greater story similarity into proof of cultural harm.

The Dillon enterprise discussion correctly says local email-time gains did not by themselves establish broad organizational change.

However, the sentence suggesting that an organization `may need to change processes before local time savings become visible` introduces a plausible mechanism that the canonical claim does not establish.

**Required change:** replace that mechanism suggestion with the narrower statement that individual tool provision and coordinated organizational redesign are different interventions, so the study does not tell us what a broader redesign would produce.

### 3. `AI productivity` as a flattened outcome label

**Pass.**

The list of outcomes is supported through CLM-0005's explicitly heterogeneous evidence base. The prose does not treat them as one latent outcome.

The analogy to `medicine improves health by 30%` is rhetorical/interpretive and does not change the empirical claim.

### 4. Assistance design as part of the intervention

**Pass with wording cleanup.**

Legal highlighting versus summaries, unrestricted versus guardrailed tutoring, and just-in-time feedback support treating `AI-assisted` as too coarse for some comparisons.

The phrase `if the design is part of what might cause the result` is more causal than necessary.

**Required change:** say `if the design is part of the intervention being compared`.

### 5. Worker/baseline moderators

**Pass.**

The prose correctly preserves the asymmetric evidence:

- several settings report larger gains among lower-experience/lower-baseline/difficulty groups;
- Otis points in the opposite direction;
- experience, baseline performance, skill, and self-identified difficulty are explicitly not treated as interchangeable constructs;
- no universal novice/expert rule is inferred.

This matches CLM-0005 closely.

### 6. Aggregation-level checklist language

**Minor framework-smuggling risk.**

The list of questions under `So what should you measure?` is useful reader guidance, not a new empirical model. But the phrase `moving up a level requires new evidence` can sound like a universal formal hierarchy and `market, system` extends beyond CLM-0007's directly supported collective/organizational scope.

**Required change:** keep the broader levels as examples of possible decision levels, but say `changing the level changes the evidentiary question` rather than implying the current corpus empirically establishes one full hierarchy.

Add an explicit sentence that this is **not a new six-part framework**; it is a checklist for preventing outcome slippage.

### 7. Practitioner implication

**Pass as labeled synthesis.**

`The amount of measurement should match the stakes` is not a literature-established effect. It is practitioner guidance. The surrounding prose presents it normatively rather than as a quantitative result, which is acceptable for the manuscript layer.

### 8. Tone versus semantic precision

**Pass.**

The jokes (`percentage in a slide deck`, `unpaid conceptual labor`, `beige paste`, `worker cheat code`) do not materially alter the evidence meaning.

The chapter remains positive-evidence-compatible: it repeatedly acknowledges genuine local/assisted gains rather than reframing every favorable result as fake.

## Revision gate

Before calling this prose pilot V1-ready:

1. remove the unmeasured organizational-redesign mechanism suggestion;
2. replace causal-ish interface wording with intervention wording;
3. narrow the aggregation-level checklist language;
4. explicitly state that the measurement questions are not a replacement framework.

After those changes, the section is suitable for a first **reader** review. That future review should test comprehension, perceived claim, bullshit smell, and overstatement—not redo the evidence extraction.