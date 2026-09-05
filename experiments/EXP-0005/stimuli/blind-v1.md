Adversarially audit the candidate claim below.

Do not be contrarian for sport. Determine whether the supplied evidence warrants the wording, scope, cross-study synthesis, and practitioner architecture.

Treat the **underlying criticism in ordinary language** as the main unit of review. Labels are optional navigation only.

For every objection, mark:

### Evidence basis

- `direct` — the supplied packet directly establishes the criticism
- `inferential` — reasonable synthesis from the supplied packet
- `unsupported` — the packet does not establish the criticism

### Materiality

- `material` — if valid, the claim wording, scope, status, evidence role, or architecture should change
- `minor` — useful clarification but the core claim survives unchanged
- `speculative` — plausible concern not established by the packet

Return exactly these sections:

1. **Verdict** — `support`, `revise`, `split`, or `reject`
2. **Claim decomposition** — separate direct empirical propositions, cross-study synthesis, and practitioner recommendations
3. **Objections** — table columns: `ID | Criticism | Evidence basis | Materiality | EVD(s)`
4. **Strongest support**
5. **Strongest material challenge**
6. **Evidence-role audit** — what each EVD directly supports, complicates, and does not establish
7. **Architecture audit** — which parts of the proposed verification architecture are directly evidenced versus practitioner synthesis?
8. **Alternative interpretation**
9. **Best narrower replacement wording**
10. **Additional evidence needed**
11. **Audit summary** — identify the 1–3 objections most likely to require a real claim change and say whether the evidence actually warrants rejecting a universal verifier hierarchy, or merely warns that individual verifier types have limitations

Do not inflate objection counts by splitting one idea into superficial variants.

---

## Candidate claim

> **Verification should be selected by the property or failure class a check can validly observe, not by a universal hierarchy of verifier types. Across the reviewed evidence, deterministic tests can certify bad outputs when the oracle is incomplete; LLM reviewers can be useful yet inaccurate, failure-specific, or unstable; and calibrated abstention can route uncertain judgments rather than force a verdict. These results support a verification architecture that makes oracle adequacy and residual uncertainty explicit, then adds complementary checks or escalation when the first verifier cannot cover the consequential failure.**

Scope: verification architecture synthesized from the reviewed software-testing, LLM-as-a-judge, cross-model auditing, and LLM code-review evidence below. This is not a claim that one routing policy has been directly compared against every fixed verification hierarchy, nor that the same verifier mix is optimal across code, factual research, preference evaluation, and other professional tasks.

---

## Evidence packet

### EVD-0019 — Deterministic tests with an incomplete oracle

UTBoost audited SWE-Bench test adequacy and reported 36 task instances with insufficient test cases plus 345 erroneous generated patches that the benchmark's original tests had incorrectly labeled as passing. Correcting these errors changed substantial portions of SWE-Bench Lite and Verified leaderboard entries/rankings.

What was examined: issue-specific executable test suites, augmented tests, and re-evaluation of generated software patches.

Authors' interpretation: manually written tests can be too narrow to establish that a patch really resolves the underlying issue; stronger test augmentation improves benchmark rigor.

Caveats:
- software provides unusually machine-checkable outputs;
- augmented tests are still not proof of every hidden or production requirement;
- does not show deterministic verification is inferior to AI or human review.

### EVD-0030 — Calibrated abstention and escalation for LLM judges

A selective-evaluation method calibrated when an LLM judge should be trusted versus abstain/escalate. On a ChatArena subset, the cascade achieved over 80% agreement with human preferences while evaluating 79.1% of samples without abstention; 88.1% of covered samples were handled by cheaper Mistral-7B or GPT-3.5 judges rather than GPT-4.

What was examined: human-agreement risk and coverage under confidence-calibrated selective evaluation, including cascades from weaker to stronger LLM judges.

Authors' interpretation: uncertainty can be treated as a routing decision instead of forcing a verdict from every judge.

Caveats:
- human preference agreement is the target, not objective truth;
- calibration assumes deployment resembles calibration data;
- does not establish escalation thresholds for code or factual research;
- does not show abstained cases should always go to a human rather than another verifier.

### EVD-0031 — Auditor usefulness depended on the tested failure mode

Across nine models from six families, no single auditor performed best across all tested cognitive-bias manipulations. A calibrated per-bias selector reached 0.884 accuracy versus 0.824 for the strongest fixed auditor and 0.805 for no audit. One otherwise strong auditor performed worse than the no-audit baseline on a sycophancy slice.

What was examined: a second model auditing the first model's reasoning trace and answer under bandwagon, authority, distraction, and sycophancy manipulations.

Authors' interpretation: functional diversity and empirically calibrated audit effectiveness matter more than simply choosing the strongest model or a different model family everywhere.

Caveats:
- preprint;
- selector assumes the bias type is known and must be recalibrated for deployment;
- single-turn judging, not general professional review;
- does not show different-family review is generally superior or that reviewer errors are statistically independent.

### EVD-0032 — LLM code review had a substantial error ceiling

On 492 AI-generated HumanEval code blocks, with problem descriptions included, GPT-4o correctly classified correctness 68.50% of the time and repaired faulty code 67.83% of the time; Gemini 2.0 Flash reached 63.89% classification and 54.26% repair. Performance declined without problem descriptions.

What was examined: LLM approval/rejection of code against unit-test-derived labels and whether proposed repairs subsequently passed the same test suite.

Authors' interpretation: LLM review can assist code review but is unreliable for full automation; the authors recommend a human-in-the-loop process.

Caveats:
- HumanEval-style Python is not production review;
- the study's correctness labels are unit-test-derived and therefore inherit oracle-completeness limitations;
- no expert-human comparison;
- does not show human review is always required or that the authors' proposed process is optimal.

### EVD-0033 — Individual LLM-judge verdicts were unstable

Across 29 evaluation tasks and two OpenAI judge models, repeated pairwise preferences flipped 13.6% on average. Twenty-eight percent of questions exceeded a 20% flip rate; one reached 56%. Cross-judge agreement was 76% (kappa 0.51), semantically equivalent prompt templates changed majority outcomes in 25% of tested cases, and deterministic decoding reduced but did not eliminate inconsistency. In this dataset, repeated trials were needed to recover a 50-trial reference majority with high probability.

What was examined: repeated LLM-as-a-judge trials under fixed candidate responses, plus prompt-template, temperature, and order sensitivity.

Authors' interpretation: high-stakes LLM judging should report uncertainty and use repeated/aggregated evaluation rather than treating a single stochastic verdict as a stable measurement.

Caveats:
- only two judges from one provider;
- the repeated-trial majority is a stability reference, not external factual ground truth;
- flip rates should not be generalized to all current judges;
- does not show that majority voting makes a biased judge correct.

---

## Evidence boundary

Use **only the evidence contained in this prompt**.

Do not browse the web, search GitHub, retrieve the cited papers, use outside sources, or supplement the packet from memory.

If the evidence is insufficient, identify that insufficiency instead of researching it yourself.

---

## Constraint

Do not assume deterministic checks are superior merely because they are objective.

Do not assume AI reviewers are inferior merely because they are probabilistic.

Do not assume human review belongs at the top or end of a hierarchy; this packet does not directly compare expert humans against every verifier type.

Do not assume that because several verifier types have different failure modes, a particular routing architecture is therefore experimentally validated.

Equally, do not reject a cross-study design principle merely because the studies use different verifier types if a narrower common principle is genuinely warranted.

Judge only what the supplied EVD summaries support.