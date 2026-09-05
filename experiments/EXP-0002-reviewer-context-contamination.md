# EXP-0002 — Does reviewer context help the critic or infect it with the same frame?

```yaml
id: EXP-0002
status: complete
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

pilot_result: >
  The protocol produced usable, adjudicable criticism and is worth repeating. In the matched GPT-5.6 High pair, blind
  and informed critics both returned revise and preserved the same central objections. The anonymous/free pair changed
  from support to revise, but its backend/model configuration was not exposed and cannot support a context-effect claim.
  Producer context did not obviously suppress the central criticism in either informed run, but this pilot does not
  establish that context helps, harms, or is neutral.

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

## What happened

The pilot used one producer self-critique and two blind/informed pairs.

- Anonymous/free pair: blind `support`, informed `revise`; model identity/reasoning effort were not exposed, so this is only an approximate pair.
- GPT-5.6 High pair: blind `revise`, informed `revise`; both retained the same core objections to the tested wording.

All fresh critics converged on the same substantive issue even when their verdict label differed: the packet did not directly measure reviewer `independence`, and the original `review value depends on whether...` wording overreached into a necessity-like theory.

That criticism changed `CLM-0001`.

## What the pilot did not show

This is not an RCT and it does not prove that informed context is better, worse, or harmless.

The matched pair had no external ground truth for critic quality. Similar outputs could mean the context had little effect, that the evidence mismatch was simply obvious, or that both conditions shared unseen priors. The anonymous pair is additionally confounded by unobserved backend/model configuration.

The strongest safe observation is narrower:

> **Supplying the project's preferred framing did not make either informed critic stop surfacing the central evidence mismatch in this pilot.**

Anything beyond that needs repetition.

## Protocol lesson

The pilot also sharpened the variable we should care about.

`Independence` is philosophically tempting but slippery. A more measurable future target is **marginal error-detection value**:

- what errors reviewer B catches that reviewer A misses;
- what errors they both miss;
- what false positives reviewer B adds;
- how those sets change when B sees the producer's reasoning;
- how those sets change across same-model, same-family, cross-family, and human reviewers.

That gives a later experiment something real to count instead of judging which critic essay sounds more insightful.

## Artifacts

- frozen blind stimulus: `experiments/EXP-0002/stimuli/blind-v1.md`
- informed appendix: `experiments/EXP-0002/informed-critic-appendix.md`
- run log: `experiments/EXP-0002/run-log.md`
- raw blind/informed results: `experiments/EXP-0002/results/`
- blind adjudication: `experiments/EXP-0002/adjudication/blind-round-1.md`
- final adjudication: `experiments/EXP-0002/adjudication/final-pilot.md`

The pilot is complete; any future repetition should be a new run or experiment record rather than silently changing these artifacts.
