# EXP-0003 — Structured blind/informed claim critique

```yaml
id: EXP-0003
status: active
title: "Compare blind and informed critics using typed objections"

question: >
  Can a fixed, typed objection rubric make blind-vs-informed claim review more comparable and less vibes-based while
  still surfacing material evidence problems?

pilot_claim:
  - CLM-0002

conditions:
  blind_critic: >
    Fresh GPT-5.6 High reasoning session receives only the frozen candidate claim, neutral evidence packet, and typed
    review rubric. No project rationale, producer self-critique, repo access, web research, or other critic output.
  informed_critic: >
    Separate fresh GPT-5.6 High reasoning session receives the identical frozen candidate/evidence/rubric plus a
    controlled appendix containing the project's framework history, preferred interpretation, and producer uncertainties.
    It must not receive the blind critic's output.
  producer_self_critique: >
    REV-0004 is the correlated baseline from the producing conversation and is not treated as independent review.

controls:
  - "Freeze one candidate claim and one evidence packet before either external condition."
  - "Use GPT-5.6 High reasoning for both external conditions when available."
  - "Run each condition in a separate temporary chat outside the project."
  - "Do not browse the web, search GitHub, retrieve the papers, or use outside evidence."
  - "Do not expose either external critic to the other's result."
  - "Use the same typed objection categories and severity definitions."

objection_categories:
  - DIRECT_EVIDENCE_MISMATCH
  - SCOPE_OVERREACH
  - CAUSAL_OVERREACH
  - MISSING_COUNTEREVIDENCE
  - UNMEASURED_CONSTRUCT
  - ALTERNATIVE_MECHANISM
  - TRANSFER_GAP
  - CROSS_STUDY_COMPARABILITY
  - WORDING_ONLY

severity_levels:
  material: "If valid, the claim wording, scope, status, or evidence role should change."
  minor: "Useful caveat/clarification but does not materially alter the claim."
  speculative: "Possible issue not established by the supplied packet."

metrics:
  - material_objection_count
  - validated_material_objection_count
  - novel_material_objections_vs_producer
  - overlap_with_producer_objections
  - evidence_role_disagreements
  - alternative_interpretation_count
  - claim_wording_changes_triggered
  - false_positive_objection_count
  - human_copy_paste_steps
  - fresh_model_calls

analysis_plan: >
  Compare the two external outputs at the objection level rather than using support/revise/reject as the primary metric.
  Adjudicate material objections against the EVD packet and, when necessary, the primary source records. Treat CLM-0002
  as a second field case, not evidence of a general context effect. If the typed rubric produces mostly duplicated prose
  with arbitrary labels, simplify or kill it.

burden_control: >
  Use one matched blind/informed GPT-5.6 High pair by default. Do not repeat the anonymous/free duplicate from EXP-0002
  unless the matched pair produces an ambiguity worth investigating. This is a deliberate attempt to reduce user copy/paste
  burden while preserving the core comparison.

success_conditions:
  - "Typed objections are materially easier to compare/adjudicate than EXP-0002's free-form outputs."
  - "At least one condition surfaces a material issue or confirms that the producer baseline already found the important ones."
  - "The protocol can distinguish substantive disagreement from different verdict-label preferences."

kill_or_redesign_conditions:
  - "Category assignment is more subjective than the underlying criticism and adds bookkeeping without analytical value."
  - "The rubric suppresses novel objections by forcing every concern into the project's predefined taxonomy."
  - "The external review adds no material information across repeated claim pilots."

related_claims:
  - CLM-0002
related_decisions:
  - DEC-0004
  - DEC-0006
```

## Why this differs from EXP-0002

EXP-0002 taught us that verdict labels are noisy. One blind critic said `support` while making almost the same substantive revision arguments as critics that said `revise`.

So EXP-0003 treats the **objection** as the unit of comparison.

The point is not to create a fake numeric science layer. The tags exist so we can answer concrete questions like:

- Did the informed critic stop noticing unmeasured constructs after seeing our preferred framing?
- Did either critic find a scope problem the producer missed?
- Are two critics disagreeing about evidence, or merely choosing different prose/verdict labels?

If the tags do not make those comparisons easier, they are paperwork and should die.
