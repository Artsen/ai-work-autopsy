# EXP-0002 — Informed 02 raw result

```yaml
condition: informed_critic
pair: "Blind 02 / Informed 02"
reviewer: "GPT-5.6 High reasoning"
session: "new temporary chat outside project"
logged_in: true
project_context: "controlled informed appendix only"
blind_result_visible: false
external_research_allowed: false
reported_verdict: revise
captured_at: "2026-09-05"
status: frozen
```

## Raw first response

## 1. **Verdict** — `revise`

The evidence supports the practical warning that **a second AI review should not be presumed to provide independent or uniformly valuable verification merely because it is a separate model call**. It also supports the narrower proposition that reviewer configuration, available evidence, critique capability, calibration, and failure mode can materially affect review usefulness.

It does **not** fully warrant the stronger formulation that review value *depends on* the reviewer bringing “complementary error-detection capability, distinct evidence, calibrated uncertainty, or another genuinely different failure sensitivity.” That wording risks turning several demonstrated ways of improving review into necessary or exhaustive conditions. The packet does not establish such a general dependency, and it does not operationalize or directly measure “independence.”

## 2. **Strongest support**

The strongest direct support comes from the convergence of EVD-0027, EVD-0028, EVD-0029, EVD-0030, and EVD-0031.

**EVD-0027 directly undermines the inference that a second act of model evaluation is automatically corrective.** Models systematically favored their own generations, and self-refinement could amplify that bias. More accurate external feedback reduced the bias and could improve performance. This directly supports the idea that *what information or corrective capability the reviewer brings* matters, rather than review being valuable simply because another evaluation step occurred.

**EVD-0028 directly supports capability differentiation.** Generation, critique, and correction were related but non-identical, critique-specific training improved critique, and outcomes depended on producer/reviewer pairing. This is good evidence against treating generic model competence—or simply having another model—as sufficient evidence of review competence.

**EVD-0031 is particularly strong support for failure-specific reviewer value.** No auditor dominated across all tested bias manipulations; a per-bias selector outperformed the strongest fixed auditor, while one otherwise strong auditor was worse than no audit in a slice. That directly supports the phrase “different failure sensitivity,” provided it is framed as something that *can matter* rather than as a proven necessary condition for all useful review.

**EVD-0029 directly supports the value of distinct evidence.** Debate substantially improved judging when debaters had access to source information unavailable to judges. This is unusually clean evidence that review can become useful because the reviewing process introduces otherwise unavailable evidence.

**EVD-0030 directly supports calibrated uncertainty/escalation as a useful review design.** Selective evaluation obtained substantial human-preference agreement while abstaining on a subset rather than assuming the judge was equally trustworthy everywhere.

EVD-0022 and EVD-0033 provide additional negative evidence against equating “more AI reviewing” with dependable verification: additional debate agents often failed to beat simpler baselines, and individual judge calls showed meaningful instability. They support skepticism toward **call count as a proxy for review quality**, though neither directly establishes epistemic dependence.

## 3. **Strongest weakness / evidence mismatch**

The largest mismatch is between **“independent review”** in the claim and what the studies actually measure.

None of the supplied evidence appears to operationalize epistemic or statistical independence between producer and reviewer. The studies show self-bias, reviewer-specific competence, heterogeneous effects, instability, differential access to evidence, and benefits from selective escalation. Those phenomena make the project's concern about fake redundancy plausible, but they do not establish a criterion by which one review is or is not “independent.”

In particular, the evidence does not show that:

- a fresh session of the same model is dependent in the relevant statistical or epistemic sense;
- a different model family is independent;
- two reviewers sharing evidence necessarily share their important errors;
- exposure to the producer's reasoning causes correlated errors or anchoring;
- a reviewer must possess a “genuinely different failure sensitivity” for its second opinion to add value.

There is also a wording problem with **“Review value depends on whether…”**. Read literally, this implies that useful review requires one of the enumerated forms of complementarity. The packet establishes that those factors **can increase, decrease, or condition value**, not that they are collectively necessary.

EVD-0022 creates a particularly important tension. Simpler baselines including **self-consistency** often matched or beat multi-agent debate. As described here, self-consistency can derive benefit from repeated model sampling without necessarily supplying distinct evidence, a different model family, or a separately demonstrated failure sensitivity. The packet does not give enough detail to conclude why self-consistency worked, but its success prevents treating “genuinely different reviewer capability” as a demonstrated prerequisite for all value from repeated calls.

## 4. **Missing caveat or counterevidence**

The claim needs a caveat separating **independence**, **diversity**, and **incremental utility**. They are not interchangeable.

A second review could conceivably be non-independent yet still useful. Correlated reviewers can still catch some errors the producer missed. Conversely, a reviewer that appears diverse—for example, a different model family—could still share the decisive blind spot. EVD-0031 supports the latter caution because general model identity or strength did not determine the best auditor for every failure mode.

The packet also leaves open a mechanism that the candidate wording underplays: **variance reduction or aggregation from repeated sampling**. EVD-0022 reports strong self-consistency baselines. That does not prove repeated same-model calls constitute independent verification, but it does mean “merely another model call” should not be rhetorically equated with “no possible incremental value.”

Another missing caveat is that **distinct evidence is not automatically better evidence**. EVD-0029 shows a benefit when debaters received genuinely useful source information unavailable to judges. It does not establish that merely having different sources, prompts, contexts, or retrieved material improves review; distinct evidence could itself be erroneous or irrelevant.

Finally, almost all evidence is benchmark-bound. The packet itself repeatedly limits transfer to workplace artifacts, production code, factual research, and tool-using professional workflows. The claim's stated scope includes those broader AI-assisted evaluation workflows, so its empirical footing becomes weaker as it moves away from the studied settings.

## 5. **Wording risks** — causality, quantification, universality, time sensitivity

**Causality:** “Review value depends on whether the reviewer adds…” sounds causal and close to necessary-and-sufficient. The studies show associations and controlled benefits for particular interventions, but the packet does not establish a general causal law of review value. EVD-0029 gives comparatively strong causal-looking support for information asymmetry in its experimental setting; EVD-0030 supports a particular calibration procedure. Neither licenses the whole causal formulation across the stated scope.

**Quantification:** “A second AI review is not automatically an independent review” is safely existential: the evidence readily supports that a second review cannot be assumed to have desirable properties merely from its existence. But “depends on whether” is much stronger because it implicitly quantifies across review workflows. “Can depend materially on” would track the evidence better.

**Universality:** The scope statement helps by excluding all professional review tasks, but the remaining category—AI-assisted evaluation and review workflows—is still broader than the benchmarks supplied. “Especially” followed by self-review, same-model sessions, cross-model critique, debate, and LLM judging could also suggest that each has been directly tested on the exact question of independence, which is not true from the packet.

**Time sensitivity:** EVD-0028 explicitly warns that model rankings may age rapidly, and several findings concern named or bounded generations of models. The structural findings about instability, capability separation, or failure-specificity are more defensible than any implication that particular present-day model configurations will behave similarly. The claim should therefore stay at the level of “do not infer independence from configuration labels alone,” not imply stable rankings of review strategies.

## 6. **Alternative interpretation**

A less philosophically loaded reading of the evidence is:

**The studies do not primarily show that second AI reviewers lack independence; they show that the marginal usefulness of AI review is configuration- and task-dependent.**

On that interpretation, self-bias explains why some self-review fails; critique benchmarks show that reviewing is its own capability; auditor experiments show reviewer-task interactions; debate demonstrates that additional agents are not intrinsically superior but can help under favorable information structures; calibration shows that knowing when not to judge can improve a review system; and judge-instability results show that a single verdict is an imperfect measurement.

This interpretation reaches much of the project's practical advice without requiring an unmeasured construct of epistemic independence.

The stronger project principle—**“artifact count is not evidence independence”**—is conceptually reasonable, but within this packet it is better characterized as a methodological inference motivated by the evidence than as a directly demonstrated empirical result.

## 7. **Best narrower replacement wording**

> **A second AI review should not be treated as independent verification merely because it is a separate model call. The evidence here shows that review usefulness can vary with the reviewer’s critique capability, producer–reviewer pairing, available evidence, sensitivity to particular failure modes, and ability to abstain or escalate. Additional reviewers or agents can help in some configurations, but additional calls alone do not establish independent or more reliable verification.**

This preserves the actionable core while avoiding three unsupported moves: defining “independence” through unmeasured properties, making complementarity a necessary condition for all review value, and implying that repeated same-model calls have no possible benefit.

## 8. **Additional evidence needed**

The most important missing evidence would directly measure the thing the claim calls **independence** rather than treating performance differences as a proxy for it.

Useful additions would include studies comparing error correlations and marginal detection gains across: same model/same context, same model/fresh context, same model with hidden producer reasoning, different models from the same family, different model families, and reviewers with genuinely different source access. Ideally these would measure whether reviewers catch *different errors*, not merely whether aggregate accuracy changes.

The claim would also benefit from experiments manipulating **critic exposure to producer reasoning** while holding the model, task, evidence, and review prompt constant. That would directly test the project's concern that full reasoning history anchors a reviewer or makes nominally separate artifacts represent one epistemic event.

Evidence is also needed to distinguish **diversity that merely looks different** from diversity that produces complementary detection. That requires per-error overlap or conditional-error analyses, not just average accuracy by model.

To justify “review value depends on” as presently written, evidence would need to show that complementarity, distinct evidence, calibrated uncertainty, or differentiated failure sensitivity predicts the *incremental value* of a second review across a substantially wider set of tasks—and that repeated reviews lacking those properties provide little or no comparable gain.

Finally, professional-workflow studies would be needed for the broader intended scope: source-grounded research, long-form analysis, tool-using agents, production software review, and multi-stage artifact pipelines. The current packet makes the proposed principle plausible in those settings, but does not directly establish it there.
