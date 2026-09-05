# EXP-0007 — Frozen blind framework-autopsy stimulus V1

Paste everything below into one fresh external critic session.

---

Adversarially audit the framework below against the supplied supported claims and explicit kill criteria.

Do not be contrarian for sport. Your job is to decide whether the **ontology itself** is still useful—not merely whether each underlying concern sounds reasonable.

A framework component can matter while still deserving to be merged, demoted, renamed, or removed from top-level status.

Do not preserve a component by silently broadening it until it absorbs the counterevidence.

Do not prefer fewer components merely because simpler diagrams are aesthetically attractive. A merger is only useful if it preserves the distinctions that actually change decisions.

Use **only the material in this prompt**. Do not browse the web, search GitHub, retrieve papers, or supplement from memory.

Return exactly these sections:

1. **Whole-framework verdict** — `keep`, `redesign`, or `kill as organizing model`
2. **Sequence verdict** — does `CHOOSE -> GROUND -> COLLABORATE -> VERIFY -> COMPOUND` still deserve arrow notation? `yes`, `no`, or `only as loose mnemonic`
3. **Component table** — columns: `Component | Verdict (keep/merge/demote/kill) | What survives | What fails | Merge target if any`
4. **Kill-criteria audit** — evaluate all six whole-framework kill criteria supplied below
5. **Boundary collisions** — identify where two or more components now appear to describe the same control problem
6. **Missing construct audit** — identify any important construct implied by the supported claims that the five-part model handles badly or only by stretching a component
7. **Simpler-model test** — can fewer top-level constructs preserve the practical distinctions? If yes, propose the smallest model that does so. If no, explain why five is necessary.
8. **Operationality test** — for every top-level construct you recommend keeping, state one concrete decision it changes. Kill/demote any construct for which you cannot do this without tautology.
9. **Strongest case for preserving the original framework**
10. **Strongest case for replacing it**
11. **Best replacement model, if any** — names + one-sentence job for each component; do not optimize for acronym quality
12. **What should happen next** — which framework decision is justified now versus what still requires new evidence
13. **Audit summary** — the 1–3 changes that most materially alter the original model

---

# Original working framework

> **CHOOSE -> GROUND -> COLLABORATE -> VERIFY -> COMPOUND**

The project explicitly says these verbs are provisional rather than sacred.

## CHOOSE

Current idea: intelligent AI use begins with selecting the appropriate allocation mode for the task: human-only, AI-only, ask, explore, collaborate, delegate, route, or escalate.

## GROUND

Current idea: model performance depends on the quality, relevance, freshness, structure, and authority of the context/evidence available for the task.

## COLLABORATE

Current idea: iterative human-AI interaction is one useful work mode, but not a mandatory maturity stage.

## VERIFY

Current idea: define the failure class, use a valid check that can observe it, account for oracle/check limitations, add appropriate additional checking when warranted, and escalate unresolved uncertainty rather than relying on one universal review ladder.

## COMPOUND

Current idea: useful AI work should preserve revisable state—knowledge, decisions, provenance, memory, and lessons—without treating accumulation as inherently good.

---

# Explicit framework kill criteria

For each component, possible outcomes are:

- **keep** — evidence and field use support it as a distinct, practically useful construct;
- **merge** — it matters, but is not meaningfully separable from another construct;
- **demote** — it is an implementation pattern or useful tactic rather than a top-level framework component;
- **kill** — it does not improve explanation, prediction, decision quality, or practical use enough to justify keeping it.

## CHOOSE — merge/demote if

- task allocation is better explained as part of verification/risk management rather than a distinct concern;
- users cannot practically improve task-allocation decisions beyond simple domain rules;
- the construct becomes equivalent to `use the right tool for the job`.

Kill if task-allocation guidance adds no useful decision rule or if the jagged-frontier problem becomes practically negligible.

## GROUND — merge/demote if

- context curation is better represented as ordinary data preparation or memory/retrieval engineering rather than a distinct human-AI operating principle;
- explicit grounding adds little once systems become robust to noise/stale context/retrieval errors.

Kill if curated/authoritative context fails to improve reliability or maximal/raw context performs equally well without meaningful contamination/cost.

## COLLABORATE — merge/demote if

- collaboration is adequately described as one allocation mode under CHOOSE;
- the useful practices called collaboration reduce to grounding plus verification loops.

Kill if repeated interaction adds no reproducible advantage over good delegation/routing for target work or if top-level status encourages the false inference that more interaction is inherently better.

## VERIFY — merge/demote if

- verification is inseparable from allocation and can be represented more cleanly as one risk-management layer;
- distinctions among deterministic, evidentiary, model, adversarial, and human review do not lead to different practical decisions.

Kill if the architecture does not improve reliability or costs more than the errors it prevents without a useful risk-tiering strategy.

## COMPOUND — merge/demote if

- durable state is simply project management/version control rather than a distinct human-AI competency;
- memory architecture matters only for autonomous agents rather than broader knowledge work.

Kill if structured external memory does not improve long-running work enough to overcome maintenance, stale-state, retrieval, and synchronization costs.

## Kill the entire five-part framework as organizing model if any of these hold

1. **Tautology:** it reduces to `use AI appropriately, provide good information, check the work, and remember useful things`.
2. **Non-operational:** competent readers cannot reliably classify workflows or derive different actions from the categories.
3. **No outcome value:** applying it does not measurably improve selection, quality, reliability, cost, learning, or maintenance.
4. **Simpler model:** fewer concepts explain the evidence and practical guidance just as well.
5. **Evidence clusters differently:** synthesis produces a better ontology than the one originally proposed.
6. **Own experiments contradict it:** project experiments repeatedly force the components into different shapes.

Anti-loophole rule: a failed component may not be saved merely by redefining it broadly enough to include the counterexample.

---

# Supported claim set

Treat the following as the project's current supported claims at **medium confidence**. The point of this audit is not to re-litigate every underlying study; use the stated boundaries.

## CLM-0001 — another AI call is not automatically independent scrutiny

> A separate AI review should not be assumed to provide independent scrutiny or improved accuracy merely because it is another model call. Across the reviewed settings, the incremental benefit of additional AI review varied with reviewer-task pairing, access to additional evidence, calibration or abstention, and sensitivity to particular failure modes. Additional calls alone do not establish independent or more reliable verification.

Important boundaries:
- statistical producer/reviewer error independence was not directly measured generally;
- same-model repetition or aggregation may still add value;
- independence, diversity, and incremental utility are not interchangeable;
- controlled debate can help when it exposes useful evidence the judge otherwise lacks.

## CLM-0002 — direct human-AI assistance is not uniformly superior

> Across reviewed product-innovation, fact-checking, and radiology experiments, routine direct human-AI assistance was not uniformly superior to alternative arrangements. The results support treating allocation and information structure as task-dependent design variables rather than assuming direct assistance should always be maximized.

Important boundaries:
- the studies do not share a common `interaction intensity` measure;
- less interaction is not shown to be generally better;
- some findings are better described as information-integration/allocation effects;
- collaboration remains potentially useful, just not automatically privileged.

## CLM-0003 — information availability is not reliable use

> Information being available, retained, or retrieved should not be treated as equivalent to reliable use of relevant/current information. Reviewed benchmarks showed position-sensitive long-context use, degradation from plausible distractors, worse performance for some agentic workflows under noisy context, and stale-memory failures despite newer evidence. These are distinct failure modes; together they support treating context composition and state resolution as explicit design concerns without assuming either more or less context is inherently better.

Important boundaries:
- prompt context, agentic intermediate state, and persistent memory are distinct experimental objects;
- evidence establishes failure modes more strongly than it validates one management architecture;
- persistent-memory conflict is not the same thing as ordinary prompt construction;
- some mechanism explanations are interpretive rather than experimentally isolated.

## CLM-0004 — verifier type alone does not determine verification quality

> Incomplete deterministic test oracles passed erroneous patches; LLM reviewers showed substantial error, failure-dependent effectiveness, and judgment instability; and calibrated abstention successfully routed uncertain preference judgments in a studied setting. These findings support evaluating a verifier against the property/reference it is intended to establish and its known failure/uncertainty characteristics rather than assuming a universal ranking from verifier type alone. They motivate, but do not by themselves validate, a broader architecture of complementary checks and escalation.

Important boundaries:
- this does not prove every fixed hierarchy is inferior;
- the full routing architecture is practitioner synthesis;
- calibration, oracle adequacy, failure-type specificity, and judge stability are related but distinct dimensions;
- stability is not truth.

## CLM-0005 — AI effects are conditional; deployment should remain testable and revisable

> AI should not be assumed to have uniform effects across tasks, workers, or workflows. Reviewed outcomes differed across neighboring consulting tasks, worker experience levels in customer support, experienced software-development work, and alternative automation/assistance policies. These findings support treating AI deployment as a task-, worker-, and workflow-specific hypothesis that should be tested, measured, and revised rather than assuming benefits generalize automatically from another setting. They do not establish a universal allocation rule or show that the best allocation can always be identified in advance.

Important boundaries:
- the packet includes multiple unlike outcome types rather than one `productivity` measure;
- the evidence supports heterogeneity and local reassessment more directly than a general prospective router;
- worker experience is not a universal targeting rule;
- allocation policy evidence is strongest in structured fact-checking/radiology settings.

---

# Additional structural facts already established by project decisions

Use these only as definitions/history, not as proof that the framework should survive.

- `COLLABORATE` has already been demoted from a mandatory maturity stage to one possible allocation mode.
- `VERIFY` has already been changed from a fixed ladder into an evidence-informed routing/matching architecture, with the explicit caveat that the literature does not prove one universally superior router.
- The five verbs are officially provisional and may be split, merged, renamed, demoted, or killed.

---

# Constraint

Do not give credit to the framework merely because each word can be reinterpreted to fit the claim set.

The central question is whether **these five top-level boxes, with these boundaries and relationships, still reduce cognitive complexity and improve decisions**.

If the evidence is better represented by fewer or different constructs, say so.

If the five-part framework remains useful, identify exactly what decision each component changes that another component does not.
