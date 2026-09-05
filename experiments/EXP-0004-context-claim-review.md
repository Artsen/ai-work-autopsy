# EXP-0004 — Objection-first blind/informed review of CLM-0003

```yaml
id: EXP-0004
status: active
title: "Compare blind and informed critics with objections primary and labels secondary"

question: >
  On a claim that intentionally synthesizes several different context/state failure modes, does producer context change the
  substantive objections a critic raises, and can we compare those objections without pretending category labels are measurements?

pilot_claim:
  - CLM-0003

conditions:
  blind_critic: >
    Fresh GPT-5.6 High reasoning session receives the frozen CLM-0003 candidate, neutral EVD summaries, and an
    objection-first rubric. It receives no framework history, producer interpretation, self-critique, repo access, web research,
    or other critic output.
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

## Protocol change from EXP-0003

EXP-0003 showed that typed objections helped comparison, but reviewers disagreed about which category/severity label belonged on essentially the same criticism.

EXP-0004 therefore makes the **objection proposition** canonical and the label secondary.

The question is no longer "did both reviewers emit `UNMEASURED_CONSTRUCT`?"

It is:

> Did both reviewers notice that prompt context and persistent memory are distinct experimental objects that we may be lazily bundling into one framework-shaped idea?

If the labels disagree but the criticism is the same, that is overlap—not reviewer disagreement.
