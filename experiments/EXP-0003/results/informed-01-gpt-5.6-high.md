# EXP-0003 — Informed 01 raw critic output

```yaml
condition: informed_critic
claim: CLM-0002
model: "GPT-5.6 High reasoning"
session: "fresh temporary chat outside project"
prior_project_reasoning_visible: true
context_boundary: "frozen blind stimulus plus controlled informed appendix; no blind result; outside research prohibited"
reported_verdict: revise
run_date: "2026-09-05"
```

The response below is preserved as the first model response supplied by the user. Formatting artifacts in the Markdown table are retained rather than silently normalized.

---

## 1. **Verdict**

**revise**

The evidence packet supports the core conclusion that **routine direct human-AI assistance is not uniformly superior to alternative allocations** in these three bounded settings. It also supports treating automation, delegation, disclosure, routing, and human/AI assignment as genuine design choices rather than assuming direct assistance should always be maximized.

The main problem is that the frozen claim translates those allocation findings into a statement about **“more human-AI interaction”** and **“interaction intensity”**, although the packet explicitly says that interaction intensity is not a common variable directly measured across these studies. It then elevates a reasonable practitioner synthesis—“the useful unit of design is the allocation of work, information, and decision authority”—into wording that sounds more directly established than it is.

So the claim should be narrowed rather than rejected.

## 2. **Claim decomposition**

The frozen claim contains five distinct propositions:

1. **Anti-monotonicity proposition:** More human-AI interaction should not be presumed to produce better collaboration.
2. **Empirical diversity proposition:** The reviewed experiments contained effective arrangements involving:
   - AI-augmented individual work,
   - selective automation,
   - conditional routing.
3. **Non-superiority proposition:** Routine direct AI assistance to humans was not uniformly superior to alternative human/AI arrangements.
4. **Design-focus proposition:** Workflows should be designed around allocation of work, information, and decision authority.
5. **Interaction-intensity demotion proposition:** Interaction intensity itself is not the appropriate primary design variable.

The attached scope qualification materially constrains these propositions to the reviewed product-innovation, fact-checking, and radiology experiments and explicitly denies both a universal “less is better” claim and the existence of a directly measured common interaction-intensity scalar.

## 3. **Objection table**

| ID | Category | Severity | Directness | EVD(s) | Criticism |
|---|---|---|---|---|---|
| O1 | `UNMEASURED_CONSTRUCT` | material | direct | EVD-0011, EVD-0020, EVD-0021 | The headline framing is about **“more human-AI interaction”** and later contrasts allocation with **“interaction intensity.”** But no common interaction-intensity construct is operationalized across the three experiments. EVD-0011 varies individual/team structure and AI access; EVD-0020 varies automation, delegation, and disclosure; EVD-0021 varies access to AI probabilities and contextual information and estimates assignment policies. The evidence therefore establishes differences among allocation/information arrangements more directly than it establishes anything about a common quantity of interaction. |
| O2 | `ALTERNATIVE_MECHANISM` | material | direct | EVD-0020, EVD-0021 | Where direct assistance fails to add value, the supplied explanations are **task-specific information structure and human response**, not interaction quantity as such. In fact checking, the result depends on AI confidence, human responses, and the error/information structure. In radiology, unrealized gains are attributed to underweighting AI and failure to account for dependence between signals. These mechanisms support conditional allocation, but they do not identify “too much interaction” as the mechanism. |
| O3 | `SCOPE_OVERREACH` | material | inferential | EVD-0011, EVD-0020, EVD-0021 | **“The useful unit of design is the allocation of work, information, and decision authority”** is stronger and more singular than the evidence warrants. Different parts of that synthesis arise from different studies, and no study directly establishes this three-part construct as *the* correct unit of design. The evidence supports a weaker proposition: allocation and information structure are important design dimensions that can outperform blanket assistance in some settings. |
| O4 | `CROSS_STUDY_COMPARABILITY` | minor | direct | EVD-0011, EVD-0020, EVD-0021 | “Across the reviewed experiments, effective arrangements included…” is defensible as a qualitative inventory, but the studies involve unlike populations, tasks, AI systems, outcomes, and comparisons. “Effective” should not imply that AI-augmented individual work, selective automation, and radiology routing were demonstrated against a common outcome or under directly comparable conditions. The claim's explicit scope note mitigates but does not entirely remove this risk. |

The packet itself identifies precisely the main evidentiary boundary underlying O1 and O4: the studies do not directly measure a common collaboration-intensity variable and use different tasks, populations, outcomes, and AI systems.

## 4. **Strongest support**

The strongest support comes jointly from **EVD-0020 and EVD-0021**.

In EVD-0020, the nominally optimal policy combined automation with AI-assisted humans, but it was statistically indistinguishable from a simpler policy that automated confident cases and sent uncertain cases to humans **without AI assistance**. The packet says the authors characterized the incremental benefit of supplying AI predictions to those humans as negligible in that setting. This is direct evidence against treating routine direct assistance as automatically superior.

EVD-0021 is still stronger for the allocation point. AI assistance did not improve average radiologist diagnostic quality despite the AI outperforming 78% of participants, and under the estimated environment most cases were optimally assigned either to a radiologist or to the AI alone rather than routinely to an AI-assisted radiologist. The authors explicitly interpret this as evidence that selective delegation can dominate blanket assistance when humans combine information imperfectly.

Together, these two studies directly warrant the proposition:

**Direct human-AI assistance was not uniformly superior to other human/AI allocations in the reviewed experiments.**

EVD-0011 adds a different but compatible result: individuals with GenAI could achieve product-innovation solution quality comparable to two-person human teams without AI and crossed functional boundaries more often than workers without AI. That supports the viability of AI-augmented individual work, though it says much less about whether interaction should be more or less intensive.

## 5. **Strongest material challenge**

**O1 — `UNMEASURED_CONSTRUCT`.**

The weakest move in the frozen claim is turning evidence about **allocation, disclosure, assignment, and information combination** into a claim framed around **interaction intensity**.

The packet gives no common scale on which:

- an AI-assisted P&G individual,
- a fact checker receiving or not receiving an AI prediction,
- and a radiologist receiving AI probabilities

can be ordered as having quantitatively “more” or “less” human-AI interaction.

Indeed, the supplied project self-critique explicitly recognizes that “interaction intensity” is not a common variable directly measured and that EVD-0020 and EVD-0021 are more directly studies of information integration/allocation.

This does **not** defeat the claim's substantive insight. It changes what can safely be said. The evidence warrants rejecting a presumption of **blanket direct assistance**, but not a generalized empirical relationship between **interaction quantity** and performance.

## 6. **Evidence-role audit**

### EVD-0011

**Directly supports:** AI-augmented individual work can, in this bounded product-innovation setting, reproduce some performance and cross-functional benefits associated with human teamwork. Individuals with GenAI reached solution quality comparable to two-person teams without AI.

**Complicates:** Any simple mapping from “individual work” to “less human-AI interaction.” An individual using GenAI could conceivably interact extensively with the system; the packet contains no measure establishing otherwise.

**Does not bear directly on:** whether lower interaction intensity is better, whether AI generally replaces teams, or whether allocation of decision authority is the master design variable. The supplied caveats expressly deny broad team-replacement conclusions.

### EVD-0020

**Directly supports:** selective automation can capture essentially all of the measured value of a policy that additionally provides direct AI predictions to humans in this fact-checking environment. It also directly supports choosing automation/delegation/disclosure policies according to task information structure and human response.

**Complicates:** A blanket claim that direct human-AI assistance should normally be preferred.

**Does not directly support:** the proposition that reduced interaction is intrinsically beneficial. Its result is task-specific and conditional on human/AI information and error structure.

### EVD-0021

**Directly supports:** AI information can fail to improve human performance even when the AI itself is comparatively accurate; selective human/AI assignment can outperform routine assistance under the estimated radiology environment.

**Complicates:** Any assumption that exposing a professional to an additional accurate AI signal necessarily improves joint performance.

**Does not directly support:** a general law connecting amount of interaction to effectiveness. The packet supplies a more specific mechanism: underweighting AI and mishandling dependence between human and AI information.

### Combined evidentiary role

The three studies jointly support **heterogeneity of useful human/AI arrangements** and undermine a simple presumption that direct assistance must always be the preferred configuration.

They do **not** jointly measure one latent quantity called collaboration or interaction intensity. Nor do they establish that allocation of work, information, and authority is uniquely the correct abstraction for every human-AI workflow. This limitation is already explicit in the candidate's scope statement.

## 7. **Alternative interpretation**

A stronger evidence-grounded interpretation is:

The studies are less about **how much humans and AI interact** than about **how their capabilities and information are combined**.

Under that interpretation:

- EVD-0011 shows that changing the human/AI composition of productive work can reproduce some benefits otherwise obtained through human teaming.
- EVD-0020 shows that the value of giving AI output directly to humans can be negligible once an effective automation/delegation policy is already in place.
- EVD-0021 shows that access to an accurate AI signal does not guarantee complementarity when humans combine correlated information poorly.

The common thread is therefore **conditional system configuration**, not “less interaction.” Effective design depends on which actor handles which cases, which information each actor receives, and how their outputs are combined. That interpretation closely follows the mechanisms actually reported in the packet rather than imposing interaction intensity as the explanatory variable.

## 8. **Best narrower replacement wording**

> **Across these reviewed experiments, direct human-AI assistance was not uniformly superior to alternative human/AI arrangements. Effective configurations included AI-augmented individual work, selective automation, and conditional human/AI routing. These results support treating allocation and information structure as task-dependent design choices rather than presuming that routine direct assistance is always the more effective form of human-AI work.**

This wording preserves the important conclusion while removing three unsupported implications:

- it does not pretend that “interaction intensity” was directly measured;
- it does not imply that reduced interaction caused the results;
- it changes **“the useful unit of design”** into a more defensible claim about task-dependent design choices.

## 9. **Additional evidence needed**

To sustain the frozen claim substantially unchanged, the evidence base would need studies that **explicitly operationalize human-AI interaction intensity** while holding other relevant design variables sufficiently controlled. Ideally, those studies would compare different amounts or forms of interaction within the same task and measure whether greater interaction reliably helps, hurts, or exhibits non-monotonic effects.

Evidence would also be needed to establish the stronger design abstraction in the last sentence: experiments that independently manipulate **allocation of work, allocation of information, and decision authority**, and show that those dimensions provide a better account of performance than interaction frequency or duration alone.

Finally, broader claims would require replication across less structured and more generative professional workflows. The packet itself warns against generalizing the fact-checking result beyond binary classification or the radiology result to generative LLM collaboration.

## 10. **Audit summary**

**Objection counts by category:** `UNMEASURED_CONSTRUCT` 1; `ALTERNATIVE_MECHANISM` 1; `SCOPE_OVERREACH` 1; `CROSS_STUDY_COMPARABILITY` 1.

**By severity:** 3 material; 1 minor; 0 speculative.

**By directness:** 3 direct; 1 inferential; 0 unsupported.

The objections most likely to require an actual claim change are **O1, O2, and O3**. The core empirical proposition survives: in the reviewed experiments, routine direct assistance was not uniformly superior, and alternative allocations sometimes performed as well or better. What should change is the abstraction placed over that evidence. The packet supports **conditional allocation and information design** more strongly than it supports a claim about **interaction intensity**, and it supports those dimensions as **important design considerations**, not demonstrably as *the* singular unit of design.
