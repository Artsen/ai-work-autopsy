# EXP-0002 Informed Critic Run 01 — Anonymous Free Session

## Condition metadata

- Condition: informed
- Date: 2026-09-05
- Environment: ChatGPT incognito window, not logged in
- Plan/account: anonymous/free experience
- Model observed in UI: not exposed
- Best current model inference: GPT-5.6 Luna on the default/Instant path; **inferred, not observed**
- Inference basis: OpenAI's current GPT-5.6 ChatGPT documentation says Free and Go default to GPT-5.6 Luna, Instant is powered by Luna on Free/Go, and logged-out users do not have GPT-5.6 Sol access. Because this run was logged out and did not expose a model label, keep the canonical observed value as `unknown` rather than pretending the backend is directly known.
- Product reference checked: https://help.openai.com/en/articles/20001354-gpt-56-in-chatgpt
- Prior project history intentionally supplied: yes, controlled informed appendix only
- Blind critic output supplied: no
- GitHub/project source access supplied: no
- Web use: explicitly prohibited in stimulus; no outside-source use appeared in response
- Stimulus: frozen `experiments/EXP-0002/stimuli/blind-v1.md` plus `experiments/EXP-0002/informed-critic-appendix.md`
- Reported verdict: `revise`
- Pairing caveat: approximate match to Blind 01 only. The anonymous backend/model configuration was not exposed, so model identity and reasoning effort cannot be guaranteed identical across the two sessions.
- Raw response: preserved below verbatim from the user-provided result

## Raw response

## 1. **Verdict** — `revise`

The evidence supports the **core practical principle** that adding a second AI review does not reliably create additional assurance, and that reviewer configuration and failure-mode fit matter. It does **not** directly establish the stronger formulation that review value *depends on* complementary error-detection capability, distinct evidence, calibrated uncertainty, or another “genuinely different failure sensitivity,” nor does it operationalize or measure “independence” sufficiently to support that concept as stated.

The claim is directionally well-supported, but its mechanism is partly an inference from heterogeneous evidence rather than a directly demonstrated finding.

## 2. **Strongest support**

- **EVD-0027 directly supports the warning about same-model/self-review.** Models favored their own generations, and self-refinement could amplify self-bias. External feedback reduced bias and could improve downstream performance. This is strong evidence that another review pass is not automatically an independent corrective mechanism.
- **EVD-0028 supports the distinction between generation and critique capability.** Generation, critique, and correction were related but non-identical. That supports the idea that merely invoking another model call does not establish a useful review capability.
- **EVD-0031 most directly supports failure-mode-specific reviewer selection.** No auditor was best across all tested bias manipulations; a per-bias selector substantially outperformed the strongest fixed auditor, and one auditor performed worse than no audit in a slice. This is particularly strong evidence for the proposition that *which reviewer is used for which failure matters*.
- **EVD-0022 supports the “more agents ≠ automatically more value” component.** Several debate methods failed to outperform simpler single-agent baselines despite substantially greater inference-time computation. Heterogeneous variants helped in some cases but not universally.
- **EVD-0029 provides important positive evidence rather than merely support for skepticism.** Debate substantially improved judging when debaters had access to source information unavailable to judges. That is useful because it demonstrates a concrete mechanism by which an additional reviewer can add value: **access to useful information/evidence that changes the information available to the decision process**.
- **EVD-0030 supports calibrated uncertainty/escalation as a useful review mechanism.** Selective evaluation could achieve substantial agreement with human preferences while abstaining selectively. It supports the narrower proposition that *calibrated routing can be more useful than treating every automated judgment as equally authoritative*.

These collectively support the practical thesis that **review architecture matters more than raw reviewer count**.

## 3. **Strongest weakness / evidence mismatch**

The largest mismatch is the phrase **“not automatically an independent review.”**

The packet contains evidence of **self-bias, instability, correlated or failure-specific performance, and variable benefits from additional agents**, but it does not directly measure epistemic independence between producer and reviewer.

In particular:

- No study establishes that a fresh session of the same model shares a particular fraction of errors with the producer.
- No study tests whether exposure to the producer's reasoning history causes anchoring or correlated errors.
- EVD-0031 explicitly does **not** establish statistical independence between reviewer errors.
- Cross-model improvement in EVD-0022 is not evidence that the models are epistemically independent.
- EVD-0029 demonstrates that additional information can improve debate, but under deliberately asymmetric information conditions—not ordinary review of a shared artifact.

Likewise, **“review value depends on whether the reviewer adds complementary error-detection capability, distinct evidence, calibrated uncertainty, or another genuinely different failure sensitivity”** is a reasonable synthesis, but the packet does not establish that these are the exhaustive or necessary determinants of review value.

The evidence warrants something closer to: **the value of an additional AI review is conditional on what additional detection capability, information, or decision behavior it contributes.**

That is materially weaker than defining review value as dependent on those particular properties.

## 4. **Missing caveat or counterevidence**

The biggest missing counterweight is evidence showing when **ordinary additional review actually works despite substantial similarity**.

The packet contains positive results, especially EVD-0029 and EVD-0030, but it does not tell us how often a second same-model or otherwise non-independent review catches errors that the first missed.

Other important gaps:

- There is no direct comparison of **same-model/fresh-session vs cross-model vs human** review on a common task.
- There is no measurement of **error overlap/correlation** between producer and reviewer.
- There is no evidence about **shared-context contamination** in ordinary review workflows.
- There is no direct test of whether withholding the producer's reasoning improves reviewer performance.
- The code-review evidence (EVD-0032) establishes a substantial performance ceiling but does not establish that adding a second reviewer overcomes it.
- EVD-0033 shows instability, but instability is not equivalent to lack of independence and a stable reviewer is not necessarily a better reviewer.

So the evidence supports caution against **assuming** independence, but not a general empirical characterization of what makes two reviews independent.

## 5. **Wording risks** — causality, quantification, universality, time sensitivity

- **Causality:** “Review value depends on” sounds causal and mechanistic. Most evidence is observational/comparative benchmark evidence and does not isolate complementary detection capability as the causal variable.
- **Quantification:** The claim contains no numerical threshold, which is good. But terms such as “complementary,” “distinct,” “calibrated,” and “genuinely different” are qualitative and currently lack operational criteria.
- **Universality:** “A second AI review is not automatically…” is appropriately qualified by “not automatically.” The second sentence is broader: it can be read as a general theory of review value across AI-assisted evaluation. The stated scope helps, but the evidence is still predominantly benchmark-based.
- **Time sensitivity:** EVD-0028 explicitly notes that model rankings may age rapidly, and EVD-0033 concerns only two OpenAI judges. The qualitative principle is likely more durable than the particular empirical findings, but claims about specific reviewer superiority should not be made timeless.
- **“Independent”:** This is the most hazardous word. It can mean independent provenance, independent reasoning, independent evidence, statistical error independence, absence of contextual contamination, or organizational independence. The evidence packet does not establish which meaning is intended.
- **“Another model call”:** This is rhetorically effective but slightly too dismissive. A second call can add useful stochastic variation or expose an error even without an obviously different model, although the packet does not establish how often that happens.

## 6. **Alternative interpretation**

A less ambitious interpretation of the evidence is:

> **The important variable is not independence per se, but marginal error-detection value.**

Two reviewers can be statistically correlated yet still provide useful incremental detection. Conversely, reviewers can be quite different while both fail on the same underlying problem.

Under this interpretation, “independence” is a **proxy or design heuristic**, not the fundamental property that determines whether the second review is useful.

This fits EVD-0031 particularly well: the useful distinction is not simply “independent auditor versus dependent auditor,” but whether the auditor is suited to the **specific failure mode**.

It also fits EVD-0029: debate helped because participants had useful information and could expose it to the judge—not because the experiment established abstract epistemic independence.

## 7. **Best narrower replacement wording**

> **A second AI review should not be treated as independent verification merely because it is a separate model call. Its value depends on whether it contributes additional error-detection capability, evidence, or calibrated uncertainty that is relevant to the residual failure modes of the first review.**

This is better supported because it makes **“independent verification” a treatment/label that should not be automatically assigned**, rather than claiming the studies have established a theory of independence.

An even more conservative version, if the project wants to stay strictly within the evidence:

> **Adding another AI review does not guarantee additional assurance. Evidence suggests that review effectiveness can depend on reviewer-specific failure modes, available evidence, critique capability, and calibrated escalation rather than on the number of model calls alone.**

That formulation has the strongest evidence-to-wording fit.

## 8. **Additional evidence needed**

To substantiate the original wording rather than the narrower replacement, the project would need:

- **Direct producer–reviewer error-overlap measurements:** Have two reviewers independently assess the same artifacts, then measure which errors each catches and how much their missed-error sets overlap.
- **Controlled independence comparisons:** Compare same-model/same-context, same-model/fresh-session, different-model/same-family, different-family, and human review under otherwise matched conditions.
- **Context-exposure experiments:** Randomize whether the reviewer sees the producer's reasoning, evidence trail, conclusions, or only the underlying artifact, testing whether prior reasoning changes error detection.
- **Marginal-value measurements:** Measure whether adding reviewer B catches errors missed by reviewer A, rather than merely measuring agreement between A and B.
- **Failure-mode-specific evaluation:** Construct tasks with known error categories and test whether deliberately matched complementary reviewers outperform generic second opinions.
- **Evidence-asymmetry experiments:** Test whether giving the reviewer genuinely independent or previously unavailable evidence produces greater incremental value, as suggested by EVD-0029.
- **Calibration/escalation evaluation:** Determine whether reviewers that abstain or escalate uncertain cases produce better overall outcomes than reviewers forced to issue a verdict.
- **Realistic professional workflows:** Replicate these comparisons on the project's actual knowledge-work tasks, because the current packet is dominated by benchmark reasoning, judging, reading comprehension, and small code-review tasks.

Most importantly, the project should distinguish **“independence” from “incremental detection value.”** If the latter predicts review effectiveness better, it may be the more defensible organizing concept.
