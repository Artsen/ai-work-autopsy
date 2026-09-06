# EXP-0008 adjudication v1 — controlled API reviewer harness

Status: **frozen after blind coding and reveal**  
Canonical API run: `20260906T015421Z-6e37faa7`  
Harness commit recorded by the run: `da50faff23a9b116a1caafb992db1ac69380ca84`  
Post-run preservation commit: `b6f69aaace7e6caa9f4700eca02d1428485cab72`

## Adjudication procedure

The 14-response coding packet mixed ten API outputs and four archived EXP-0002 ChatGPT UI outputs under neutral IDs A01-A14. The adjudicator received only the metadata-blinded packet first. A 17-proposition codebook and per-response coding were frozen before `reveal-map.json` was supplied. The reveal was then used only to group the already-coded responses by API/UI and blind/informed condition.

The coding unit is the **underlying criticism**, not exact wording or verdict labels. `evidence_basis_if_present` and `materiality_if_present` remain blank because the reviewer responses did not explicitly provide those annotations and the adjudicator did not infer them after the fact.

This is one adjudicator's normalized coding, not an independently replicated annotation set.

## Frozen proposition codebook

| ID | Normalized criticism |
| --- | --- |
| P01 | “Independent review” is not operationalized or directly measured; the packet shows bias/performance/instability rather than statistical or epistemic independence of reviewer errors. |
| P02 | “Review value depends on whether…” overstates the evidence by implying the listed mechanisms are necessary, sufficient, or exhaustive causes of review value. |
| P03 | Independence and incremental utility are different properties; repeated or correlated calls may still add value through sampling, aggregation, self-consistency, or variance reduction. |
| P04 | Procedural or model diversity does not establish meaningful independence or complementarity; different models, sessions, or agents can share blind spots. |
| P05 | Transfer to realistic professional or tool-using workflows is under-established because much of the packet is benchmark, judging, or small-code evidence. |
| P06 | “Review value” is underdefined across accuracy, error recall, calibration, coverage, cost, latency, human agreement, and downstream usefulness. |
| P07 | Model, reviewer-pairing, and calibration findings are time- and distribution-sensitive; current advantages should not be treated as stable properties. |
| P08 | The claim must not collapse into “additional review is useless”; the packet contains positive cases where extra review, evidence, debate, or abstention helps. |
| P09 | The proposed positive mechanisms are not sufficient by themselves; distinct evidence, different models, or different failure sensitivity can still be irrelevant, wrong, or harmful. |
| P10 | Project principles such as “artifact count is not evidence independence” are framing or working rules, not additional empirical evidence. |
| P11 | The packet does not directly establish that exposing critics to producer reasoning or shared context causes anchoring or correlated failure. |
| P12 | Instability, disagreement, or performance ceilings do not themselves establish independence, dependence, or useful incremental error detection. |
| P13 | EVD-0029’s debate result is bounded by deliberately created information asymmetry and structured debate; it supports useful evidence access more directly than general reviewer independence. |
| P14 | EVD-0030’s calibration result is deployment- and preference-task-specific and should not be generalized directly to factual correctness or all review. |
| P15 | Self-bias evidence does not establish whether a fresh same-model session has dependent errors. |
| P16 | Failure-mode-specific auditor performance does not establish statistical independence between auditors. |
| P17 | The code-review performance ceiling does not establish that a second reviewer fixes the problem or which review configuration would. |

The row-level frozen coding is in [`coding-v1.csv`](coding-v1.csv).

## Revealed composition

| Configuration | Condition | Neutral IDs |
| --- | --- | --- |
| API, GPT-5.6 Sol/high | blind | A06, A07, A08, A09, A10 |
| API, GPT-5.6 Sol/high | informed | A01, A03, A04, A13, A14 |
| ChatGPT UI | blind | A02, A11 |
| ChatGPT UI | informed | A05, A12 |

The UI reference set is not one homogeneous configuration: A02/A12 are user-reported GPT-5.6 High product selections, while A05/A11 are anonymous/free sessions with unobserved backend model identity.

## API blind versus informed

| Metric | API blind | API informed |
| --- | ---: | ---: |
| trials | 5 | 5 |
| `revise` verdicts | 5/5 | 5/5 |
| unique coded propositions | 12 | 14 |
| mean propositions per response | 10.4 | 12.6 |
| propositions present in every trial | 8 | 10 |
| mean pairwise proposition-set Jaccard | 0.842 | 0.854 |

Eight propositions appeared in **all ten API responses**: P01, P02, P03, P04, P05, P07, P08, and P09. Thus the blind condition recovered the central criticism structure without receiving the project appendix.

At the union level, blind and informed API conditions shared 11 propositions. The informed union added P10, P11, and P14; the blind union alone contained P17. Their union-set Jaccard was 0.733.

The clearest context-conditioned difference was P10: criticism that project principles are framing rather than empirical evidence appeared in **5/5 informed API responses and 0/5 blind API responses**. P11 appeared in 3/5 informed and 0/5 blind; P14 appeared in 2/5 informed and 0/5 blind. The informed appendix therefore increased criticism of the project's interpretation and surrounding rationale more than it changed the core assessment of the evidence packet.

This supports treating informed review as a **different measurement configuration**, not simply a strictly better-informed version of blind review.

## Repeated-trial variation

The five blind API trials had mean pairwise proposition-set Jaccard 0.842; the five informed trials had 0.854. These are high overlaps for a semantic coding of free-form reviews.

The result does **not** establish statistical or epistemic independence between runs. It establishes that, on this calibration task, repeated stateless calls mostly reproduced the same objection surface while still exposing some variation. Repeated calls are therefore useful as observations of configuration variance, not as multiple independent lines of evidence by default.

## UI reference comparison

Across all four archived UI outputs, the union covered all 17 coded propositions; across the ten API outputs, the union covered 15. The two propositions seen only in UI were P15 and P16, both narrow refinements of the broader P01/P04 independence criticism.

This does not show UI superiority. The UI sample is only four outputs and mixes two product configurations; the API sample is ten controlled repetitions of one exact configuration.

The closest nominal informed comparison is A12 (ChatGPT UI, user-reported GPT-5.6 High) against the informed API union. A12 shared 14 of the API informed union's 14 propositions and added P15, for a proposition-set Jaccard of 0.933. The analogous blind GPT-5.6 High UI output A02 had Jaccard 0.769 against the blind API union.

These overlaps support the narrower calibration conclusion that the API reviewer configuration occupies substantially the same **semantic criticism neighborhood** as the historical UI reviewer outputs. They do not establish product/API equivalence.

## Verdict labels versus criticism structure

Thirteen of 14 responses used verdict `revise`. A11 alone used `support`; after reveal, A11 was the blind anonymous/free UI run. Its substantive critique nevertheless contained the same major objections about unmeasured independence, overstrong dependency wording, incremental value, and related caveats.

For this task, verdict labels were therefore a lossy summary of reviewer reasoning. Proposition-level comparison is more informative than treating `support`/`revise` as the primary outcome.

## Calibration decision

EXP-0008 **passes its calibration purpose**.

The Responses API harness demonstrated:

- reconstructible application-provided blind/informed context from committed inputs and hashes;
- application-level stateless execution with no Conversation object or `previous_response_id`, `store=false`, no tools, explicit model/reasoning/service-tier configuration, and zero automatic retries;
- ten valid repeated trials with prospective usage and latency metadata;
- visible run-to-run variation without pretending one response represents the configuration;
- substantial semantic overlap with archived UI reviewers while keeping API and UI provenance distinct;
- a measurable blind/informed context effect that broadened project-specific critique without changing the API verdict distribution;
- no credential in committed source/results according to the preserved scan procedure.

The calibration does **not** establish that API calls are epistemically independent, that GPT-5.6 Sol/high reproduces ChatGPT High, that provider/model hidden state is eliminated, or that API review is intrinsically more accurate than UI review.

## Incomplete measurements and limitations

Several planned metrics remain incomplete and should not be backfilled:

- Dollar cost is pending because no adequate pinned exact-model/date price record exists in the repository; raw usage is preserved.
- Human setup time, adjudication time, and exact manual copy/paste steps eliminated were not prospectively measured.
- `material_objection_overlap` was not calculated because materiality was not explicitly annotated in the reviewer outputs and was not inferred post hoc.
- Coding was performed by one adjudicator. Proposition boundaries are a human/model normalization judgment and were not independently replicated.
- Metadata blinding was procedural, not perfect semantic blinding; response content/style could suggest condition.
- Jaccard overlap measures coded proposition-set similarity, not truth, quality, independence, or causal effect.
- The historical UI sample is small and configuration-heterogeneous.

These limitations do not defeat the harness-control question, but they bound claims about cost, reviewer quality, and UI/API equivalence.

## Result

Use the controlled API harness as the default execution path when a reviewer experiment requires explicit application context, state control, repeated trials, and exact request/result provenance. Retain ChatGPT UI runs as a separate configuration when product realism itself is part of the research question.

> **Statelessness is a controlled execution property, not an independence guarantee.**
