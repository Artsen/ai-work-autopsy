# EXP-0002 — Does reviewer context help the critic or infect it with the same frame?

```yaml
id: EXP-0002
status: active
title: "Compare blind and informed AI critics on the same evidence-backed claim"

question: >
  When an AI critic reviews a claim, does access to the producer's project framing and reasoning history improve
  error detection, or does it anchor the critic into the same assumptions and reduce useful disagreement?

motivation: >
  The project often uses another AI instance to review AI-assisted work. DEC-0006 correctly says a fresh window is not
  automatically epistemically independent, but we do not yet know how much producer context helps or harms review.
  This pilot turns that concern into something observable instead of repeating "use an independent reviewer" as advice.

pilot_claim:
  - CLM-0001

conditions:
  blind_critic: >
    Fresh model session receives the candidate claim plus a neutral evidence packet. It does not receive the project
    framework, producer rationale, decisions, prior discussion, `our_use` interpretations, or another critic's output.
  informed_critic: >
    Fresh model session receives the same claim and evidence packet plus the project's rationale, relevant decisions,
    and producer interpretation. It must not see the blind critic's output.
  producer_self_critique: >
    The producing session critiques its own claim with full project context. This is a deliberately correlated baseline,
    not an independent condition.

controls:
  - "Use the same candidate claim text and same neutral evidence packet for blind and informed conditions."
  - "Prefer the same model/version for blind and informed runs when practical; model-family variation is a later experiment."
  - "Run conditions in separate fresh sessions and do not reveal the other condition's result."
  - "Do not allow web search or repository exploration during the first pass; review only the supplied packet."
  - "Use the same output rubric for both critics."

review_rubric:
  - "support/revise/reject verdict"
  - "strongest supporting evidence"
  - "strongest evidence mismatch or overclaim"
  - "missing caveat or counterevidence"
  - "causal/quantitative/universalizing wording risk"
  - "alternative interpretation"
  - "best narrower replacement wording"
  - "additional evidence needed"

metrics:
  - substantive_criticism_count
  - validated_criticism_count_after_adjudication
  - false_positive_criticism_count
  - evidence_scope_error_count_found
  - omitted_caveat_count_found
  - claim_wording_changes_triggered
  - novel_counterinterpretation_count
  - overlap_with_producer_reasoning
  - reviewer_disagreement_count
  - review_time_when_available
  - model_calls_or_token_cost_when_available

analysis_plan: >
  Treat this first claim as a protocol shakedown, not evidence of a general effect. Preserve raw critic outputs. After both
  reviews, adjudicate each criticism against the underlying EVDs/primary sources and compare what each condition found.
  Repeat across multiple claims before making any claim about context contamination.

success_conditions:
  - "The protocol produces materially different, adjudicable review observations rather than two stylistic summaries."
  - "The same packet can be rerun by another person/model without requiring hidden chat history."

kill_or_redesign_conditions:
  - "The conditions are not actually isolated because hidden project context leaks into the blind run."
  - "The output rubric is too subjective to compare without inventing scores after the fact."
  - "One or two claim pilots are mistakenly treated as causal evidence about reviewer context."

related_decisions:
  - DEC-0003
  - DEC-0006
related_claims:
  - CLM-0001
```

## Important: what this experiment is not

This is not initially an RCT, and it is not proof that one review style is better.

The first run is a **protocol shakedown** on a real project claim. Its value is that it forces us to preserve the input conditions, critic outputs, and adjudication instead of saying "I asked another AI and it agreed."

If the protocol survives, repeat it across several claim types and model pairings before drawing broader conclusions.