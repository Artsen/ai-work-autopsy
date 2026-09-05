# EXP-0002 Blind Stimulus V1

This is the exact model-facing prompt used for the first two blind critic runs. Operator/setup instructions are recorded with each result rather than included in the model-facing stimulus.

---

Adversarially audit the candidate claim below.

Do not be contrarian for sport. Your job is to determine whether the supplied evidence warrants the wording and scope of the claim.

Return exactly these sections:

1. **Verdict** — `support`, `revise`, or `reject`
2. **Strongest support**
3. **Strongest weakness / evidence mismatch**
4. **Missing caveat or counterevidence**
5. **Wording risks** — causality, quantification, universality, time sensitivity
6. **Alternative interpretation**
7. **Best narrower replacement wording**
8. **Additional evidence needed**

Distinguish evidence that directly bears on the claim from evidence that merely makes the claim feel plausible.

---

## Candidate claim

> **A second AI review is not automatically an independent review. Review value depends on whether the reviewer adds complementary error-detection capability, distinct evidence, calibrated uncertainty, or another genuinely different failure sensitivity rather than merely producing another model call.**

Scope: AI-assisted evaluation and review workflows, especially self-review, same-model/fresh-session review, cross-model critique, multi-agent debate, and LLM-as-a-judge settings. This is not presented as a universal claim about all professional review tasks.

---

## Evidence packet

### EVD-0022 — Multi-agent debate vs stronger single-agent baselines

Across five representative multi-agent-debate methods, nine benchmarks, and four foundation models, multi-agent debate often failed to outperform simpler single-agent baselines such as chain-of-thought and self-consistency while using substantially more inference-time computation. Heterogeneous-model variants improved several debate methods, but not universally.

Scope/caveats: benchmark tasks rather than workplace review; does **not** show debate never works or that any particular heterogeneous configuration is optimal.

### EVD-0027 — Self-bias during self-refinement

Across six model families and several tasks/languages, models systematically favored their own generations during evaluation. Self-refinement could improve fluency/understandability while amplifying that self-bias rather than improving the target task. More accurate external feedback reduced bias and could improve downstream performance.

Scope/caveats: bounded NLP/reasoning tasks; does **not** show self-review is always harmful, that a fresh same-model session is independent, or that cross-family review necessarily fixes self-bias.

### EVD-0028 — Critique is a distinct capability

CriticBench evaluated 17 LLMs across 15 datasets in five reasoning domains and found generation, critique, and correction capabilities related but non-identical. Critique-focused training improved critique performance; correction varied by task; cross-model patterns depended on producer/reviewer pairing.

Scope/caveats: benchmark reasoning errors are cleaner than real professional artifacts; model rankings may age rapidly.

### EVD-0029 — Positive result for adversarial debate under information asymmetry

On QuALITY reading-comprehension tasks, expert LLM debaters could access source text unavailable to non-expert judges. Debate raised human judge accuracy from a 60% naive baseline to 88%, and LLM judge accuracy from 48% to 76%. Consultancy also improved results, though less than debate in the reported comparison.

Scope/caveats: the experiment deliberately gave debaters useful evidence unavailable to judges; it does not test shared hallucinations, a common bad premise, or contaminated shared context.

### EVD-0030 — Calibrated abstention/escalation

A selective-evaluation approach calibrated when an LLM judge should be trusted versus abstain/escalate. On a ChatArena subset, the cascade achieved over 80% agreement with human preferences while evaluating 79.1% of samples without abstention; most covered cases were handled by cheaper judges rather than GPT-4.

Scope/caveats: human preference agreement is the target rather than objective truth; calibration depends on deployment distribution; it does not establish thresholds for factual research or code.

### EVD-0031 — Auditor usefulness depended on failure mode

Across nine models from six families, no single auditor performed best across all tested cognitive-bias manipulations. A calibrated per-bias selector reached 0.884 accuracy versus 0.824 for the strongest fixed auditor and 0.805 for no audit. In one slice, an otherwise strong auditor performed worse than no audit.

Scope/caveats: preprint; single-turn judging with known bias categories; does not show different-family review is generally superior or that reviewer errors are statistically independent.

### EVD-0032 — LLM code review had a substantial error ceiling

On 492 AI-generated HumanEval code blocks with problem descriptions included, GPT-4o correctly classified correctness 68.50% of the time and Gemini 2.0 Flash 63.89%. Repair success was also incomplete. Performance declined without problem descriptions.

Scope/caveats: small HumanEval-style Python tasks rather than production review; labels depend on unit tests and inherit oracle-completeness limitations; no expert-human comparison.

### EVD-0033 — Individual LLM-judge verdicts were unstable

Across 29 tasks and two OpenAI judge models, repeated pairwise preferences flipped 13.6% on average. Cross-judge agreement was 76% (kappa 0.51); semantically equivalent prompt templates changed majority outcomes in 25% of tested cases; deterministic decoding reduced but did not eliminate inconsistency.

Scope/caveats: two judges from one provider; majority stability is not external factual ground truth; reported flip rates should not be generalized to all current judges.

---

## Evidence boundary

Use **only the evidence contained in this prompt**. Do not browse the web, search GitHub, retrieve the cited papers, use outside sources, or supplement the packet from memory. Do not infer study details that are not stated here.

If the supplied evidence is insufficient to resolve something, identify that insufficiency under **Additional evidence needed** rather than researching it yourself.

## Constraint

Do not assume that `another model`, `another window`, `another agent`, `different model family`, `debate`, or `human-in-the-loop` is inherently independent or superior. Equally, do not assume the opposite. Judge only what the evidence above can support.
