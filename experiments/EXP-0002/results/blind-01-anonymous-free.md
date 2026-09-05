# EXP-0002 Blind Critic Run 01 — Anonymous Free Session

## Condition metadata

- Condition: blind
- Date: 2026-09-05
- Environment: ChatGPT incognito window, not logged in
- Plan/account: anonymous/free experience
- Model observed in UI: not exposed
- Best current model inference: GPT-5.6 Luna on the default/Instant path; **inferred, not observed**
- Inference basis: OpenAI's current GPT-5.6 ChatGPT documentation says Free and Go default to GPT-5.6 Luna, Instant is powered by Luna on Free/Go, and logged-out users do not have GPT-5.6 Sol access. Keep the canonical observed value as `unknown` because the run itself exposed no model identifier.
- Product reference checked: https://help.openai.com/en/articles/20001354-gpt-56-in-chatgpt
- Prior project history intentionally supplied: no
- GitHub/project sources supplied: no
- Web use: explicitly prohibited in stimulus; no outside-source use appeared in response
- Stimulus: `experiments/EXP-0002/stimuli/blind-v1.md`
- Reported verdict: `support`
- Pairing caveat: approximate match to Informed 01 only; backend/model identity and reasoning effort were not directly observed
- Raw response: preserved below verbatim from the user-provided result

## Raw response

## 1. **Verdict** — `support`

The evidence warrants the **core wording and scope**, with one important qualification: the packet supports the claim primarily as a **decision principle / characterization of what makes a second review meaningfully independent or valuable**, not as a directly established causal law that review value *always* depends on exactly those factors.

The evidence converges on several relevant points: self-bias can persist across review passes (EVD-0027), critique is not identical to generation (EVD-0028), auditor effectiveness depends on the failure mode (EVD-0031), additional debate can add little despite substantial computation (EVD-0022), and review judgments themselves can be unstable (EVD-0033). Positive evidence also shows that genuinely useful additional information or expertise can improve review outcomes (EVD-0029, EVD-0030).

## 2. **Strongest support**

- **EVD-0027 directly supports the non-independence concern.** Models favored their own generations during evaluation, and self-refinement could amplify that bias. This is strong evidence against treating another pass of the same underlying system as automatically independent.
- **EVD-0031 directly supports complementary failure sensitivity.** Auditor performance varied by cognitive-bias manipulation, and a calibrated selector choosing auditors by bias type outperformed a fixed auditor. This is perhaps the closest evidence for the claim's idea that reviewer value depends on detecting errors the primary process is vulnerable to.
- **EVD-0028 supports the distinction between generating and critiquing.** Generation, critique, and correction were related but non-identical capabilities. Thus, a second model call can in principle add a genuinely different capability rather than merely repeat generation.
- **EVD-0029 demonstrates a concrete mechanism by which additional review can add value:** debaters had access to source information unavailable to judges, and debate materially improved judge accuracy. This supports the importance of **distinct evidence/information**, although it does not establish independence in the broader statistical sense.
- **EVD-0022 provides useful negative evidence:** more agents and substantially more inference-time computation did not reliably beat simpler baselines. That makes “another model call” an inadequate proxy for review value.

Together these support the conceptual distinction between **additional computation** and **additional error-detection information/capability**.

## 3. **Strongest weakness / evidence mismatch**

The strongest mismatch is that the evidence does **not directly test the candidate proposition as stated**.

In particular, the packet does not establish that review value *depends on* the listed properties in a necessary or sufficient sense. It shows correlations, examples, and mechanisms consistent with that proposition.

Most importantly:

- None of the cited studies appears to measure “independence” as a formal property and then test whether independence predicts review value.
- EVD-0031 explicitly says it does not establish statistical independence of reviewer errors.
- EVD-0029's successful debate condition involves **information asymmetry**, so its result cannot establish that debate or heterogeneous review is valuable simply because it is “independent.”
- EVD-0033 establishes instability and disagreement, but disagreement itself is not evidence of useful error detection.
- EVD-0032 establishes a substantial error ceiling for code review, but does not compare review configurations in a way that identifies which reviewer properties account for incremental value.

Thus, the evidence strongly supports **“not automatically independent”** and **“additional calls are not sufficient evidence of review value,”** but is weaker support for the stronger formulation **“review value depends on whether...”**

## 4. **Missing caveat or counterevidence**

The claim should acknowledge that the packet contains evidence for **both successful and unsuccessful additional review**.

EVD-0029 is important counterevidence to an overly skeptical interpretation: debate and consultancy improved judge accuracy substantially when reviewers/debaters had useful information. EVD-0031 likewise shows that auditing can improve performance substantially when the auditor is matched to the relevant failure mode.

Conversely, EVD-0022 and EVD-0027 show that additional review can fail to add value or even amplify an existing weakness.

The missing caveat is therefore:

> A second review can be valuable even when its errors are not demonstrably independent in a formal statistical sense; what matters empirically is whether it produces **incremental correct detections or corrections** relative to the first review.

That distinction would prevent “independent” from being interpreted too narrowly as statistical independence.

## 5. **Wording risks** — causality, quantification, universality, time sensitivity

- **Causality:** “Review value depends on whether...” sounds causal and potentially necessary/sufficient. The evidence supports this as a useful framework, but does not establish causal necessity.
- **Quantification:** “review value” is undefined and unquantified. The packet uses different endpoints—benchmark accuracy, agreement with humans, stability, critique performance, repair success—so they should not be treated as one common metric.
- **Universality:** The claim wisely limits itself to AI-assisted evaluation/review workflows, but even there the evidence is heterogeneous. It does not establish that the listed properties exhaust all sources of review value.
- **“Independent”:** This is the biggest semantic risk. The evidence establishes self-bias, disagreement, pairing effects, information differences, and failure-mode dependence, but not formal reviewer-error independence.
- **Time sensitivity:** EVD-0028 explicitly notes that model rankings may age rapidly, and EVD-0033 covers only two OpenAI judges. The general principle is less time-sensitive than any particular claim about which models or architectures provide complementary review.

## 6. **Alternative interpretation**

A weaker but well-supported interpretation is:

> **A second AI review should be treated as an additional opportunity for error detection, not as independent evidence by default. Its incremental value must be demonstrated by what it adds—such as different information, capabilities, failure-mode coverage, or useful uncertainty/escalation behavior.**

Under this interpretation, “independence” is a **practical property of the review process**, rather than a claim that reviewer errors are statistically independent.

This fits the evidence better because EVD-0027 demonstrates self-bias, EVD-0031 demonstrates failure-mode-specific auditor usefulness, EVD-0029 demonstrates the value of distinct information, and EVD-0030 demonstrates that calibrated escalation can improve evaluation. None requires assuming formal statistical independence.

## 7. **Best narrower replacement wording**

> **A second AI review should not be treated as independent evidence by default. Its incremental value depends on whether it contributes genuinely new error-detection capability—such as complementary failure-mode coverage, distinct evidence, useful critique, or calibrated uncertainty/escalation—rather than merely adding another model call.**

This preserves the claim's central insight while avoiding the strongest unsupported implication that those factors constitute a proven necessary-and-sufficient theory of review value.

## 8. **Additional evidence needed**

To substantiate the original wording more strongly, the most useful evidence would be:

1. **Direct ablation studies of reviewer independence:** compare same-model/new-session, same-family, cross-family, heterogeneous ensembles, and human review while holding information and compute approximately constant.
2. **Incremental-error-detection metrics:** measure how many errors the second reviewer catches that the first reviewer misses, rather than relying on reviewer agreement.
3. **Joint error analysis:** estimate the correlation/overlap of reviewer errors. This is necessary before making claims about independence.
4. **Failure-mode-stratified evaluations:** test whether reviewers with different known strengths actually cover different error classes and whether that coverage predicts incremental accuracy.
5. **Controlled information experiments:** separate the effect of distinct evidence from the effect of having a different model or agent, addressing the confounding visible in EVD-0029.
6. **Realistic professional-review tasks:** test whether the pattern transfers beyond benchmark reasoning, reading comprehension, and small generated-code tasks.
7. **Outcome-based studies of uncertainty/escalation:** determine whether calibrated abstention actually improves final decision quality, not merely agreement with human preferences.
8. **Longitudinal/current-model replication:** because model capabilities and reviewer behavior can change, especially given the limitations noted in EVD-0028 and EVD-0033.
