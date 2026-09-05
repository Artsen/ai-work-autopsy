# EXP-0004 — Objection-first blind/informed review of CLM-0003

```yaml
id: EXP-0004
status: complete
title: "Compare blind and informed critics with objections primary and labels secondary"

question: >
  On a claim that intentionally synthesizes several different context/state failure modes, does producer context change the
  substantive objections a critic raises, and can we compare those objections without pretending category labels are measurements?

pilot_claim:
  - CLM-0003

conditions:
  blind_critic: >
    Fresh GPT-5.6 High reasoning session receives the frozen CLM-0003 candidate, neutral EVD summaries, and an
    objection-first rubric. No framework history, producer self-critique, repo access, web research, or other critic output.
  informed_critic: >
    Separate fresh GPT-5.6 High reasoning session receives the identical frozen candidate/evidence/rubric plus a controlled
    appendix containing the GROUND/COMPOUND framing, project rationale, producer uncertainties, and producer's narrower candidate.
    It must not receive the blind critic's output.
  producer_self_critique: >
    REV-0005 is the correlated baseline from the producing conversation and is not treated as independent review.

controls:
  - "Freeze the candidate claim and evidence packet before either external condition."
  - "Use GPT-5.6 High reasoning for both external conditions when available."
  - "Run each condition in a separate temporary chat outside the project."
  - "Do not browse the web, search GitHub, retrieve papers, or use outside evidence."
  - "Do not expose either external critic to the other's output."
  - "Compare objection propositions first; category and severity labels are secondary annotations."

annotation_categories:
  - DIRECT_EVIDENCE_MISMATCH
  - SCOPE_OVERREACH
  - CAUSAL_OVERREACH
  - UNMEASURED_OR_UMBRELLA_CONSTRUCT
  - ALTERNATIVE_MECHANISM
  - TRANSFER_GAP
  - CROSS_STUDY_COMPARABILITY
  - EVIDENCE_DEPENDENCE
  - REMEDY_OVERREACH
  - WORDING_ONLY

metrics:
  - substantive_objection_count
  - validated_material_objection_count
  - novel_material_objections_vs_producer
  - objection_overlap_blind_vs_informed
  - objection_overlap_with_producer
  - evidence_role_disagreements
  - claim_wording_changes_triggered
  - false_positive_objection_count
  - category_label_disagreement_count
  - human_copy_paste_steps
  - fresh_model_calls

analysis_plan: >
  Canonical comparison unit is the underlying criticism stated in ordinary language. Categories/severity help navigate the
  artifacts but are not counted as objective outcomes when two reviewers label the same criticism differently. Adjudicate
  material objections against the supplied EVDs and source records when necessary. Treat this as a repeated field case, not
  causal evidence about context exposure.

burden_control: >
  Use one matched GPT-5.6 High blind/informed pair. Do not add an anonymous/free duplicate unless the matched pair creates
  a concrete ambiguity that cannot be adjudicated from the evidence.

success_conditions:
  - "The protocol makes it easy to see whether blind and informed critics raised the same underlying objections."
  - "The review tests whether the broad context/state umbrella is useful or framework-shaped overcompression."
  - "The process produces enough marginal value to justify two user-run external calls."

kill_or_redesign_conditions:
  - "External review again adds no novel material information and the confirmation value does not justify repeated paired runs."
  - "The umbrella claim survives only by becoming too abstract to be falsifiable."
  - "Category labels consume more adjudication effort than the objection text itself."

related_claims:
  - CLM-0003
related_decisions:
  - DEC-0006
```

## Result

The matched pair is complete.

- blind critic: `revise`
- informed critic: `split`
- substantive objection overlap: high
- novel material blind catch vs producer: one useful mechanism/wording sharpening on EVD-0025
- novel material informed catch vs producer+blind: none
- user-run external calls: 2

The most important result is that verdict and severity labels overstated the difference between reviewers. Both critics preserved the same underlying objections around empirical-object heterogeneity, project-state transfer, remedy overreach, quantity framing, and dependent NoisyBench evidence.

The informed critic also preserved the EVD-0025 criticism even though the controlled appendix explicitly supplied the producer's preferred `agentic scaffolding can propagate noisy state` interpretation. It separated observed degradation from the authors' proposed mechanism instead of inheriting that framing uncritically.

That is a protocol observation, not evidence that context exposure is generally harmless.

## Protocol conclusion

EXP-0004 supports the change introduced after EXP-0003:

> **Compare the underlying criticism first. Verdict, category, and severity are annotations, not measurements.**

The blind critic called the EVD-0025 mechanism issue `material`; the informed critic called essentially the same issue `minor`. The criticism survived; the label moved.

## Claim consequence

Do not create three additional claim records merely because the informed critic returned `split`.

Instead, keep one explicitly abstract CLM-0003 and expose its distinct empirical sub-findings in prose. The canonical claim should:

- center the distinction between information availability/retention/retrieval and reliable use;
- avoid claiming that real accumulated project state was directly studied;
- avoid presenting one shared causal mechanism;
- describe EVD-0025's observed degradation separately from causal interpretation;
- avoid presenting selection/ordering/invalidation as one validated intervention package;
- avoid treating context quantity itself as the common causal variable.

See `experiments/EXP-0004/adjudication/final.md`.
