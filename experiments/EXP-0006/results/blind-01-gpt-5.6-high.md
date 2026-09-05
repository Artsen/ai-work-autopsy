# EXP-0006 — Blind 01 raw critic output

```yaml
condition: blind-01
status: complete
model: "GPT-5.6 High reasoning"
environment: "fresh Temporary Chat outside project, as reported by user"
prior_project_reasoning_visible: false
web_or_repo_access: false
reviewed_at: "2026-09-05"
reported_verdict: revise
```

The response below is preserved as the first model response returned to the frozen blind stimulus. Formatting artifacts in pasted tables are retained rather than silently repaired.

---

## 1. **Verdict —** **`revise`**

The core claim is well supported: the packet clearly rejects treating AI effects as uniform across tasks, workers, and modes of deployment. The consulting evidence shows gains on deliberately inside-frontier tasks and worse correctness on a deliberately outside-frontier task; customer-support gains differ substantially by experience/skill; experienced developers were slower despite believing AI helped; and the fact-checking and radiology evidence shows that routine human-with-AI assistance need not be the best system design.

Revision is warranted for two reasons. First, **“uniform productivity intervention” is narrower than the evidence actually synthesized**, because several central results concern correctness or diagnostic quality rather than productivity. Second, the move from heterogeneous observed effects to “when, where, and for whom” as part of competent use is defensible only if interpreted as a **test-and-measure allocation discipline**, not as evidence that practitioners can reliably identify the best allocation prospectively. The packet explicitly warns against that stronger inference.

## 2. **Claim decomposition**

**Direct empirical propositions**

- On selected inside-frontier consulting tasks, GPT-4 users completed more tasks, worked faster, and produced higher-quality work.
- On one deliberately outside-frontier task in the same study, AI users were 19% less likely to reach the correct solution.
- Experienced open-source developers took 19% longer when AI use was allowed, despite forecasting and perceiving speedups.
- Customer-support productivity increased 14% on average, with an estimated 34% gain for novice/lower-skilled workers and minimal impact for the most experienced/highly skilled workers.
- In fact-checking, a selective-automation policy with no AI assistance on delegated cases was statistically indistinguishable from the reported optimal policy that also disclosed AI predictions to humans.
- In professional radiology, routine AI assistance did not improve average diagnostic quality, and under the estimated environment most cases were optimally routed to either a radiologist or the AI alone.

**Cross-study synthesis**

AI effects in this packet are heterogeneous along at least three distinct dimensions: task/model fit, worker experience or skill in one deployment, and human-AI workflow/allocation design. That synthesis is reasonable, provided those dimensions are not treated as manifestations of one common moderator or universal rule.

**Practitioner recommendation**

Do not automatically generalize AI usefulness from one task, worker group, or workflow to adjacent ones. Treat deployment choices as hypotheses to be evaluated rather than assuming blanket assistance is beneficial. The packet supports that recommendation more strongly than it supports any particular ex-ante allocation rule.

## 3. **Objections**

| ID | Criticism | Evidence basis | Materiality | EVD(s) |
| --- | --- | --- | --- | --- |
| O1 | **“Uniform productivity intervention” mismatches the outcome scope.** The synthesis relies materially on correctness, diagnostic quality, and allocation-policy performance, not just productivity. The broader warranted claim is about AI **performance/effectiveness**, not productivity alone. | `direct` | `material` | EVD-0002, EVD-0020, EVD-0021 |
| O2 | **The prospective “when, where, and for whom” implication is stronger than most of the packet.** Fact-checking gives the clearest experimentally validated allocation evidence, and radiology gives conditional estimated routing; customer support and development mainly reveal heterogeneity after observing outcomes, while the consulting evidence itself says the frontier may not be obvious. | `inferential` | `material` | EVD-0002, EVD-0003, EVD-0004, EVD-0020, EVD-0021 |
| O3 | **Worker experience is directly established as a moderator in only one included setting.** The developer RCT studies experienced developers but does not compare them with less-experienced developers, so it cannot independently establish experience as the cause of the negative effect. The candidate's explicit caveat substantially limits this problem. | `direct` | `minor` | EVD-0003, EVD-0004 |

O1 follows directly from the differing outcome measures in the packet. O2 is material because the packet itself says not to infer reliable prospective allocation merely from heterogeneous effects. O3 is limited by the candidate's explicit statement that worker experience is not a universal moderator.

## 4. **Strongest support**

The strongest support is the **within-study reversal in consulting plus the explicit workflow comparisons in fact-checking and radiology**.

The consulting study holds the broad professional setting and model constant while showing benefits on selected inside-frontier tasks and worse correctness on the outside-frontier task. That is unusually strong evidence against assuming that a favorable average result generalizes automatically even to a neighboring task in the same study.

EVD-0020 and EVD-0021 then show that the issue is not merely “AI good versus AI bad”: system configuration matters. In those structured environments, selective automation or routing can be competitive with or preferable to routine direct human-AI assistance.

Together, those findings strongly warrant the negative half of the candidate claim: **do not presume uniform benefit or automatic generalization.**

## 5. **Strongest material challenge**

The strongest challenge is the transition from **“effects differ”** to **“competent users should decide when, where, and for whom to use AI.”**

Only EVD-0020 directly describes experimentally validated allocation policies. EVD-0021 supports routing only under an estimated, structured radiology environment. The consulting evidence shows that task fit matters but simultaneously emphasizes that the capability frontier can be difficult to locate. Customer support and developer evidence demonstrate heterogeneous realized outcomes without supplying a validated prospective decision rule for assigning AI.

Thus, the evidence supports **making allocation an object of explicit testing and measurement** more securely than it supports the idea that practitioners already possess useful predictors of the correct allocation.

## 6. **Evidence-role audit**

| EVD | Directly supports | Complicates | Does not establish |
| --- | --- | --- | --- |
| **EVD-0001** | AI can substantially improve speed, throughput, and quality on deliberately selected tasks fitting model capabilities. | Tasks were selected to be inside the tested frontier; frontier moves with models. | That AI improves knowledge work generally, or that users can prospectively identify all suitable tasks. |
| **EVD-0002** | AI can reduce correctness on a task deliberately chosen outside the tested frontier; over-reliance can hurt performance. | Only one such task; same study as EVD-0001; frontier location may be unclear. | That AI generally reduces accuracy, or that practitioners can reliably classify frontier position beforehand. |
| **EVD-0003** | In this experienced-developer setting, allowing AI increased measured completion time despite perceived gains. | Very small participant count, highly experienced developers, unusually familiar repositories, specific early-2025 tools. | That AI slows developers generally, or that experience itself caused the slowdown. |
| **EVD-0004** | AI productivity gains differed sharply by skill/experience in one customer-support deployment. | Experienced workers may simply have had less headroom. | A generic “AI for novices, humans for experts” allocation rule. |
| **EVD-0020** | Allocation among automation, human delegation, and disclosure matters; selective automation without routine AI assistance was competitive with the reported optimal policy. | Binary classification and setting-specific error/information structure. | That selective automation dominates collaboration in open-ended work. |
| **EVD-0021** | Routine assistance may underperform conditional routing even when the AI itself is highly accurate. | Highly structured domain; routing is conditional on the estimated information/behavior structure. | A general routing rule for generative-AI work or other domains. |

These limitations and caveats are explicit in the packet.

## 7. **Prospective-allocation audit**

The packet provides **uneven prospective support**.

**EVD-0020 is the strongest evidence.** Researchers estimated human responses to AI assessments and experimentally validated multiple allocation policies. That establishes that allocation can be treated as a testable system-design variable rather than merely described after the fact. But the chosen policy depends on setting-specific information and error structure, so it does not yield a portable allocation rule.

**EVD-0021 provides weaker prospective support.** Its estimated environment implies that many cases should be routed to either the radiologist or AI alone. That demonstrates the conceptual usefulness of conditional routing, but the result is explicitly conditional on estimated behavior and information structure and comes from a retrospective diagnostic setting.

**EVD-0001/0002 show prospective relevance without a general allocation method.** Researchers deliberately selected inside- and outside-frontier tasks, so task fit can in principle inform assignment. But EVD-0002 specifically warns that the frontier's location may not be obvious, undermining any inference that ordinary users can reliably perform that classification.

**EVD-0003 and EVD-0004 are principally post-outcome heterogeneity evidence.** They tell us that realized effects can differ by population or setting, but they do not validate prospective rules for deciding which individual worker should receive AI.

So the packet supports: **“allocation should be explicitly designed, tested, and measured.”** It does not support: **“we generally know in advance who or what should receive AI.”**

## 8. **Operationality audit**

As written, **“treat allocation as part of competent AI use” is only partly operational**.

Read weakly, it can collapse into the unfalsifiable slogan “use AI where it helps.” The phrase does not itself specify what decision rule must be stated, what alternatives should be compared, or what outcome would falsify an allocation choice.

Read more strongly, however, the packet supports a useful discipline:

- specify candidate assignment or routing criteria before evaluating outcomes where feasible;
- compare blanket assistance with relevant alternatives such as no AI, automation, delegation, or selective assistance;
- measure the outcomes that matter rather than relying on perceived productivity;
- revise the allocation policy when observed performance contradicts expectations.

That interpretation is directly consonant with the experimentally compared policies in fact-checking, the conditional routing analysis in radiology, and the measured-versus-perceived discrepancy among developers.

The candidate should therefore state the **testing/measurement discipline explicitly** rather than leave “competent AI use” as a normative label.

## 9. **Alternative interpretation**

A more conservative reading is that the packet primarily establishes a **measurement and generalization warning**:

> Average AI benefits are unreliable guides to neighboring tasks, worker groups, or workflows, so deployments should be evaluated locally rather than extrapolated from a favorable result elsewhere.

Under this interpretation, the consulting, customer-support, and developer studies demonstrate heterogeneous effects but not actionable allocation policies. Only the two structured allocation studies go beyond that warning, and their conclusions are heavily conditional on domain-specific information structures.

This alternative is somewhat too conservative because EVD-0020 genuinely validates allocation policies experimentally. But it identifies the principal limit on the candidate's broader practitioner implication.

## 10. **Best narrower replacement wording**

> **AI should not be assumed to have uniform effects across tasks, workers, or workflows. In the reviewed evidence, GPT-4 improved speed and quality on deliberately selected inside-frontier consulting tasks but reduced correctness on an outside-frontier task; customer-support productivity gains were much larger for novice/lower-skilled workers than for the most experienced workers; experienced open-source developers were slower when AI was allowed despite expecting and perceiving speedups; and, in structured fact-checking and radiology settings, selective automation or routing was competitive with routine human-with-AI assistance under the studied policies and estimated environments. Together, these findings support treating AI deployment as a task-, worker-, and workflow-specific decision that should be tested and measured rather than assuming benefits generalize automatically. They do not establish a universal allocation rule or show that the best allocation can always be identified in advance.**

This replacement changes **“productivity” to broader “effects,”** makes the allocation implication explicitly about **testing and measurement**, and preserves the packet's stated limits on universal or prospectively observable allocation rules.

## 11. **Additional evidence needed**

To justify a stronger claim about prospectively deciding **when, where, and for whom** AI should be used, the packet would need evidence such as:

- out-of-sample or prospective validation of observable task-fit criteria that successfully predict where AI assistance helps versus harms;
- prospective worker-level assignment studies testing whether experience, skill, or other pre-treatment characteristics reliably identify who benefits;
- direct comparisons of blanket assistance, selective assistance, automation, no-AI work, and routing within the same open-ended domains;
- replication showing that the observed customer-support experience gradient persists in other jobs or implementations;
- evidence that allocation policies learned in one sample remain useful on future cases rather than merely fitting observed heterogeneity;
- studies testing whether practitioners can actually implement the proposed decision discipline better than blanket deployment.

The current packet explicitly cautions against treating task fit, worker experience, and allocation policy as one common construct or deriving a generic novice-versus-expert rule.

## 12. **Audit summary**

The objections most likely to require a real claim change are:

1. **Outcome-scope mismatch:** replace “uniform productivity intervention” with language covering performance/effectiveness, because important supporting evidence concerns accuracy and diagnostic quality.
2. **Prospective-allocation overreach:** make clear that the packet supports *testing and designing* allocation rather than reliably knowing the correct allocation beforehand.
3. The worker-experience evidence is comparatively narrow, but the candidate's explicit caveat already prevents this from becoming a major defect.

Overall, the packet supports **more than a measurement/generalization warning but less than a general prospective allocation rule**. It supports a **limited allocation principle**: task, worker, and workflow assignment should be treated as empirically testable design choices rather than assuming blanket AI assistance or cross-setting generalization. The strongest direct allocation evidence comes from the structured fact-checking and radiology settings; the other studies mainly establish why such testing is necessary.
