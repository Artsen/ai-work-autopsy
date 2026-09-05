# EXP-0005 Blind 01 — GPT-5.6 High

```yaml
experiment: EXP-0005
condition: blind_01
claim: CLM-0004
status: complete
model: "GPT-5.6 High reasoning"
environment: "fresh Temporary Chat outside project, as reported by user"
prior_project_reasoning_visible: false
web_or_github_allowed: false
verdict: revise
recorded_at: "2026-09-05"
```

The response below is preserved from the user's first model response without substantive editing.

---

## 1. **Verdict** — `revise`

The empirical ingredients are well supported, and a narrower cross-study design principle is warranted. The claim overreaches mainly where it turns those ingredients into a categorical rejection of a “universal hierarchy” and presents the proposed complementary-routing architecture with more normative force than the packet directly validates.

The evidence supports **property-/failure-sensitive verifier choice as a defensible design principle** and undermines assuming that one verifier type is universally sufficient. It does **not** establish that every universal or fixed hierarchy is inferior to property-based selection.

## 2. **Claim decomposition**

### Direct empirical propositions

- **Incomplete deterministic oracles can pass erroneous outputs.** EVD-0019 directly establishes this for SWE-Bench test suites: 345 erroneous patches had been labeled passing by the original tests.
- **Calibrated abstention can support selective routing/escalation.** EVD-0030 directly establishes this for LLM judges evaluated against human preferences on a ChatArena subset.
- **Auditor effectiveness can depend strongly on the failure mode.** EVD-0031 directly establishes this across the tested cognitive-bias manipulations; a per-bias selector outperformed the strongest fixed auditor.
- **LLM code reviewers can have substantial classification and repair error.** EVD-0032 directly establishes this relative to its unit-test-derived correctness labels.
- **Individual LLM-judge verdicts can be unstable.** EVD-0033 directly establishes substantial repeated-trial, prompt-template, and cross-judge inconsistency in its tested setting.

### Cross-study synthesis

- A verifier's usefulness depends on **what property it observes, the adequacy of its oracle/reference, the failure mode, and its uncertainty/stability**.
- The packet therefore supports caution against treating a verifier type's apparent strength as unconditional.
- It reasonably supports **matching verification mechanisms to known or anticipated failure modes**, although this principle is synthesized rather than jointly tested across all four domains.
- It supports the proposition that **a single verifier result may leave consequential residual uncertainty**.

### Practitioner recommendations

- Make **oracle adequacy** explicit.
- Make **residual uncertainty** explicit.
- Add another check or escalate when the current verifier has insufficient coverage or confidence.
- Prefer property-/failure-sensitive verifier selection over an assumed type-level ranking.

Those recommendations are substantially informed by the evidence, but the **general architecture as a whole has not been experimentally compared with fixed hierarchies across the stated scope**.

## 3. **Objections**

| ID | Criticism | Evidence basis | Materiality | EVD(s) |
| --- | --- | --- | --- | --- |
| O1 | **“Not by a universal hierarchy of verifier types” is too categorical.** The packet shows failures of particular fixed verifiers and, in one study, superiority of a per-bias selector over a fixed auditor. It does not establish that no fixed or hierarchical verifier architecture could perform best when properly calibrated for a domain. | direct | material | EVD-0031; EVD-0030 |
| O2 | **“Selected by the property or failure class a check can validly observe” is broader than the direct experiments.** EVD-0031 most directly supports failure-specific selection, but only where the bias type is known. EVD-0019 supports oracle-coverage sensitivity, not a general property-to-verifier routing rule. Extending this to code, factual research, preference evaluation, and professional tasks is a reasonable synthesis, not a directly tested law. | inferential | material | EVD-0019; EVD-0031 |
| O3 | **The proposed “complementary checks or escalation” architecture is only partly validated.** The packet contains examples of test augmentation, selective escalation, and failure-specific auditor choice, but no study tests the generic rule “when the first verifier cannot cover a consequential failure, add a complementary verifier” as an end-to-end architecture across domains. | direct | material | EVD-0019; EVD-0030; EVD-0031 |
| O4 | **“Deterministic tests can certify bad outputs” is slightly stronger than the evidence's operational wording.** EVD-0019 shows erroneous patches being labeled as passing by benchmark tests; “certify” could imply a stronger formal guarantee than was actually provided. “Pass erroneous outputs” or “incorrectly validate erroneous patches” is more exact. | direct | minor | EVD-0019 |
| O5 | **The code-review evidence establishes error relative to a test-derived label, not independent objective correctness.** Because EVD-0032 explicitly says its labels inherit oracle-completeness limitations, it should not be used without qualification as independent proof that an LLM reviewer was wrong about true program correctness in every disputed case. | direct | minor | EVD-0032 |

## 4. **Strongest support**

The strongest support for the central design principle is the combination of **EVD-0031 and EVD-0019**.

EVD-0031 shows most directly that verifier effectiveness is conditional on the **failure being audited**: no auditor dominated all tested biases, a per-bias selector materially outperformed the strongest fixed auditor, and one otherwise strong auditor was worse than no audit on the sycophancy slice. That directly undermines the simple rule “use the strongest auditor everywhere.”

EVD-0019 independently demonstrates a different conditionality: a deterministic verifier can be highly objective in execution while still being **invalid as a complete correctness oracle** because the tests omit relevant requirements. Together, these studies give real support to asking “what does this verifier validly observe?” rather than assigning verifier quality solely by type.

EVD-0030 and EVD-0033 then strengthen the uncertainty side of the synthesis: some LLM judgments are uncertain or unstable enough that forcing every case through one verdict is not necessarily justified.

## 5. **Strongest material challenge**

The largest overstatement is the move from:

**“Verifier effectiveness is conditional, and fixed choices sometimes lose to failure-sensitive selection”**

to:

**“Verification should … not [be selected] by a universal hierarchy of verifier types.”**

The packet can undermine an **assumed** universal hierarchy; it cannot establish the nonexistence or inferiority of every universal hierarchy.

A fixed hierarchy could, in principle, itself incorporate calibrated thresholds, domain-specific branches, sufficiently comprehensive deterministic checks, or other mechanisms not tested here. Nothing in the packet directly compares such a hierarchy against the proposed architecture.

Accordingly, the defensible conclusion is closer to **“the evidence does not justify assuming a universal verifier hierarchy”** than **“verification should not use one.”**

## 6. **Evidence-role audit**

| EVD | Directly supports | Complicates | Does not establish |
| --- | --- | --- | --- |
| **EVD-0019** | Incomplete executable test suites can incorrectly pass erroneous patches; stronger test augmentation can expose failures missed by the original oracle. | Even augmented tests remain incomplete; software is unusually machine-checkable. | Deterministic verification is generally inferior; AI/human review is superior; every task needs multiple verifier types. |
| **EVD-0030** | Confidence-calibrated selective evaluation can abstain and route cases rather than requiring every LLM judge to decide; cascades can trade coverage, cost, and agreement. | Target is human preference agreement rather than objective truth; calibration may fail under distribution shift. | A universal escalation threshold; applicability to code or factual research; that escalation should terminate with a human; superiority over every fixed hierarchy. |
| **EVD-0031** | Auditor effectiveness varied by tested failure mode; no tested auditor was best everywhere; a known-bias selector beat the strongest fixed auditor. | Bias type had to be known and deployment requires recalibration; setting was single-turn cognitive-bias auditing. | A universal property-routing architecture; superiority of different-family review; independence of reviewer errors; applicability across all professional verification tasks. |
| **EVD-0032** | Tested LLMs made substantial code-classification and repair errors relative to the study labels; context affected performance. | Correctness labels came from unit tests and inherit oracle limitations; HumanEval is not production software review. | That humans are always required; that humans are more accurate; that LLM review is categorically inferior; that its error rates generalize to other judges/tasks. |
| **EVD-0033** | Single LLM-judge verdicts can be unstable under repetition, prompt changes, order, and judge choice; uncertainty reporting and aggregation address measurement stability. | Majority stability is not factual correctness; evidence covers only two judges from one provider. | That voting removes systematic bias; that all current LLM judges have similar flip rates; that another verifier type necessarily resolves the uncertainty. |

## 7. **Architecture audit**

The proposed architecture contains a mixture of **directly evidenced local mechanisms** and **practitioner-level synthesis**.

| Architecture component | Status | Assessment |
| --- | --- | --- |
| Check whether the deterministic oracle actually covers the relevant requirement | **Directly evidenced in one domain** | EVD-0019 directly motivates oracle-adequacy scrutiny for software tests. Generalizing that scrutiny beyond executable software is synthesis. |
| Abstain instead of forcing an uncertain LLM judgment | **Directly evidenced in a specific setting** | EVD-0030 directly demonstrates calibrated selective evaluation for preference judging. |
| Escalate uncertain cases to a stronger LLM judge | **Directly evidenced in a specific setting** | EVD-0030 directly tests cascades of weaker and stronger LLM judges. It does not establish the optimal escalation destination generally. |
| Choose an auditor according to a known failure class | **Directly evidenced in a specific setting** | EVD-0031 directly tests a calibrated per-bias selector. The requirement that the bias class be known is important. |
| Treat a single stochastic LLM judgment as carrying residual uncertainty | **Directly evidenced** | EVD-0033 directly supports this for the tested LLM-as-a-judge tasks. |
| Add augmented tests when an initial test suite is inadequate | **Directly evidenced in software** | EVD-0019 provides a concrete complementary-check mechanism within deterministic testing. |
| Make both oracle adequacy and residual uncertainty explicit in one general verification framework | **Practitioner synthesis** | Strongly motivated by EVD-0019 plus EVD-0030/EVD-0033, but not jointly evaluated as an architecture. |
| Add complementary verifier types whenever the first verifier cannot cover a consequential failure | **Practitioner synthesis** | Consistent with the packet, but no experiment validates this generic routing rule or identifies the best complement. |
| Reject universal verifier-type hierarchies as an architectural class | **Not established** | EVD-0031 rejects simple fixed-auditor dominance in its setting, not all possible hierarchies. |

## 8. **Alternative interpretation**

The studies are also consistent with a less architectural interpretation:

**Verifier performance is conditional, not intrinsically ranked.**

On that reading, the main lesson is not necessarily to build a property-routed multi-verifier system. It is to avoid interpreting any verifier's output without understanding its measurement target and limitations:

- deterministic tests are only as conclusive as their oracle coverage;
- LLM audit quality can depend on the particular failure;
- LLM code-review accuracy depends partly on available task context and the reference used to score it;
- stochastic judges can require uncertainty characterization;
- abstention is one demonstrated mechanism for handling uncertain judgments.

A well-calibrated fixed hierarchy could potentially embody those lessons. The packet simply does not compare that possibility with the candidate architecture.

## 9. **Best narrower replacement wording**

> **Verification should be chosen with regard to the property or failure class a check is known to observe reliably, rather than assuming that one verifier type is generally strongest. In the reviewed evidence, incomplete deterministic test oracles passed erroneous patches; LLM reviewers showed substantial error, failure-dependent effectiveness, and judgment instability; and calibrated abstention successfully routed uncertain preference judgments. Taken together, these findings motivate making oracle adequacy and residual uncertainty explicit and considering additional checks or escalation when a verifier leaves a consequential failure insufficiently covered. They do not establish that one such routing architecture is universally superior to every fixed verifier hierarchy.**

This keeps essentially all of the useful synthesis while changing the two unsupported leaps: categorical rejection of hierarchy and implied validation of a generic complementary-verification architecture.

## 10. **Additional evidence needed**

To support the stronger original wording, the most useful additions would be:

1. **Direct architectural comparisons:** head-to-head evaluation of property-/failure-routed verification against plausible fixed hierarchies, under the same tasks, costs, and error criteria.
2. **Cross-domain replication:** comparable studies in software, factual research, preference evaluation, and other professional tasks showing that property-sensitive selection consistently improves consequential-error detection.
3. **Unknown-failure experiments:** EVD-0031 assumes the failure class is known. A practical architecture needs evidence about detecting or routing when the failure class is latent, ambiguous, or misclassified.
4. **Complementarity measurements:** evidence that the second verifier actually catches residual failures from the first, rather than merely introducing correlated or different errors.
5. **Oracle-independent validation:** especially for EVD-0032, stronger correctness adjudication than the same test-derived labels whose incompleteness is itself a concern.
6. **Calibration robustness:** evidence that abstention/routing remains well calibrated under deployment shift and for targets other than human preference agreement.
7. **Cost/severity-aware evaluation:** demonstrations that routing improves outcomes when false acceptance, false rejection, escalation cost, and failure consequence are jointly considered.

## 11. **Audit summary**

The objections most likely to require a real claim change are **O1, O2, and O3**.

- **O1:** The evidence does not warrant categorically saying verification should *not* use a universal hierarchy. It warrants saying a universal hierarchy should **not be assumed or inferred from verifier type alone**.
- **O2:** Failure-/property-sensitive selection is a reasonable cross-study principle, but its generality across the stated task classes remains **inferential**, with the cleanest direct evidence coming from failure-specific auditing in EVD-0031.
- **O3:** Making oracle adequacy and uncertainty explicit is well motivated, but the generic complementary-check/escalation architecture remains **practitioner synthesis**, assembled from locally demonstrated mechanisms rather than directly validated end to end.

So the packet **does not warrant rejecting a universal verifier hierarchy as an architectural possibility**. It does warrant rejecting the stronger assumption that verifier types possess a context-independent ordering such as “deterministic > AI,” “stronger model > weaker model everywhere,” or “human review must always be last.” The strongest conclusion is that **individual verifier types have consequential, context-dependent limitations, and verifier adequacy should therefore be assessed against the property, failure mode, oracle, and uncertainty relevant to the task.**