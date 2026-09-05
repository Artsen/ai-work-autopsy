# Framework Autopsy V1 — What survived the first five claims?

Status: **producer synthesis, not yet independently reviewed**

Date: 2026-09-05

The original working model was:

> **CHOOSE -> GROUND -> COLLABORATE -> VERIFY -> COMPOUND**

The project explicitly promised to kill, merge, or demote parts of this framework if the evidence clustered differently.

We now have five supported claim records at medium confidence:

1. `CLM-0001` — another AI call is not automatically independent or more reliable scrutiny;
2. `CLM-0002` — routine direct human-AI assistance was not uniformly superior to alternative arrangements in the reviewed experiments;
3. `CLM-0003` — information availability/retention/retrieval is not equivalent to reliable use of relevant/current information;
4. `CLM-0004` — verifier type alone does not determine verification quality; verifier adequacy must be judged against what the check actually establishes;
5. `CLM-0005` — AI effects should not be assumed uniform across tasks, workers, or workflows; deployment should remain testable and revisable.

This is the first mandatory review trigger in `research/framework-kill-criteria.md`.

The question is no longer whether each individual idea can be defended.

The question is:

> **Does the five-verb ontology still explain the evidence better than a simpler one?**

## Producer verdict in one table

| Original component | Producer verdict | What appears to survive | Main problem |
|---|---|---|---|
| `CHOOSE` | **keep construct, kill one-time-stage interpretation; rename candidate** | explicit allocation/deployment hypothesis that can be measured and revised | `choose wisely` becomes tautological if it implies users already know the correct allocation |
| `GROUND` | **merge/redraw** | context composition, provenance, freshness, authority, current-state resolution | prompt context and persistent state cross the boundary with `COMPOUND` |
| `COLLABORATE` | **demote into allocation** | one useful execution/allocation mode among human-only, AI-only, automation, delegation, routing, etc. | current evidence gives it no reason to remain a top-level universal concern |
| `VERIFY` | **keep, but not as a stage** | match checks to the property/reference/failure surface they can validly inspect; represent uncertainty and limitations | the project's full routing architecture is evidence-informed policy, not an experimentally proven universal replacement hierarchy |
| `COMPOUND` | **remove as current top-level verb; split useful pieces** | durable state/provenance belongs with information-state management; measurement/learning belongs with adaptation | `compound` still smells like accumulation, while the evidence says retained state can become stale and harmful |

Producer-level conclusion:

> **The original five verbs no longer deserve to be shown as a chain, and at least one of the five (`COLLABORATE`) no longer appears to deserve top-level status.**

A candidate simpler ontology is emerging, but it is not yet accepted.

---

# Component autopsies

## CHOOSE

### What the original idea got right

`CLM-0005` gives CHOOSE a real empirical reason to exist: AI outcomes in the reviewed evidence were heterogeneous across neighboring tasks, worker groups, and workflow configurations.

`CLM-0002` reinforces the same design pressure from another angle: direct assistance is only one configuration and was not uniformly superior.

So beginning every workflow from the hidden premise:

> We are using AI; now how should we prompt it?

is too early a commitment.

### What broke

The original verb sounds like a correct answer exists and the user should identify it before work begins.

The evidence does not give us a universal prospective router. In fact, `CLM-0005` survived only after the project stopped implying that users can reliably know the best allocation in advance.

The operational rule became:

> **Make the allocation explicit enough that it can be wrong, measured, and changed.**

That is not a one-time `CHOOSE` step. It is an allocation hypothesis inside a feedback loop.

### Producer verdict

**KEEP the construct; kill the stage semantics.**

`ALLOCATE` is a better candidate label than `CHOOSE` because it names the system variable rather than implying clairvoyance.

Candidate behavior:

```text
allocate -> observe -> revise allocation
```

This still needs evidence that making allocation explicit actually improves outcomes enough to justify top-level framework status. The current claim establishes the rationale and discipline more directly than the final ROI.

---

## GROUND

### What survived

`CLM-0003` strongly supports the boundary:

> **Availability is not use. Retrieval is not resolution.**

The model can have relevant information and still fail because of position, plausible distractors, noisy multi-step context, or stale persistent memory.

That is enough to make information composition and state resolution genuine design concerns.

### What broke

The word `GROUND` originally points toward the beginning of a model call: give the system the right evidence/context.

But the evidence now crosses at least three timescales:

- prompt/retrieved context;
- state reintroduced during agentic execution;
- persistent memory after facts change.

The persistent-state failure in `CLM-0003` fits the current definition of `COMPOUND` at least as naturally as `GROUND`.

Trying to save the boundary by saying all information management is `GROUND` would violate the anti-loophole rule. That is not meaningfully the same construct we started with.

### Producer verdict

**MERGE/REDRAW GROUND with the durable-state part of COMPOUND into a broader `STATE` or `INFORMATION STATE` concern.**

Candidate responsibilities:

- what information is available;
- relevance and authority;
- provenance/version;
- ordering/structure;
- freshness;
- conflict/supersession;
- what should be retrieved, suppressed, replaced, or forgotten.

This is wider than prompting but narrower than `everything the system knows`.

---

## COLLABORATE

### What survived

Human-AI collaboration can clearly be useful. `CLM-0002` includes positive evidence for AI-assisted individual work, and the project itself frequently benefits from sustained iterative interaction.

Nothing here says collaboration is fake or bad.

### What broke

`DEC-0004` already removed collaboration from its old maturity-stage role.

`CLM-0002` made the reason harder to ignore: routine direct assistance was not uniformly superior to alternative arrangements, and the studies do not even operationalize one common `interaction intensity` variable.

Once `CHOOSE`/`ALLOCATE` includes:

- human-only;
- AI-only/automation;
- asking;
- exploration;
- sustained collaboration;
- delegation;
- routing;
- escalation;

`COLLABORATE` becomes one value of the allocation variable.

The producer currently cannot identify a distinct top-level mechanic that remains after allocation, information state, and evaluation are accounted for.

### Producer verdict

**DEMOTE / MERGE into ALLOCATE.**

Keep collaboration as an important execution mode and a chapter/topic where useful, but remove it from the top-level framework unless later evidence identifies distinct collaboration mechanics that change decisions beyond allocation/context/verification.

This is currently the clearest kill-criteria hit in the framework.

---

## VERIFY

### What survived

`CLM-0001` and `CLM-0004` give verification a distinct role.

The surviving principle is not a fixed ladder of verifier authority. It is closer to:

> **What property are we trying to establish, and what does this check actually prove?**

The evidence supports several distinct hazards:

- objective tests can be incomplete oracles;
- reviewer effectiveness can be failure-specific;
- LLM reviewers can have large error ceilings;
- single judge calls can be unstable;
- calibrated abstention can be useful in a studied setting;
- a second AI does not become independent verification merely because it is another call.

These lead to materially different review choices.

### What broke

The project's slogan:

> **Verification is routing, not a staircase.**

is an operating decision, not a literature-proven universal architecture.

`CLM-0004` forced DEC-0003 to say this explicitly.

The evidence directly supports checking verifier adequacy and local routing mechanisms more strongly than it supports a single general algorithm based on `residual uncertainty` or `cost of escape`.

### Producer verdict

**KEEP VERIFY as a top-level concern; kill stage/hierarchy semantics.**

Potential label: `EVALUATE` may be broader and less truth-claiming than `VERIFY`, but the current evidence does not require the rename.

The top-level concern is distinct because it asks what evidence/check could justify accepting or rejecting the work, not who should perform the work or what information they should receive.

---

## COMPOUND

### What survived

The project has strong practical reasons to preserve durable work:

- source provenance;
- evidence records;
- decisions;
- version history;
- review history;
- measured workflow lessons.

The repo itself is built around this premise.

`CLM-0003` also gives a negative reason to manage durable state carefully: persistent memory can retain obsolete state and fail to resolve newer evidence.

### What has not yet been earned

We do **not** yet have a strong claim showing that structured durable memory/state produces enough long-run benefit to justify `COMPOUND` as an independent universal competence.

Its current definition has also changed substantially from the intuitive original meaning of compounding useful work.

The valuable pieces now appear to split into two different concerns:

1. durable knowledge/provenance/freshness/conflict management -> **STATE**;
2. measuring outcomes and changing policies/workflows -> **ADAPTATION / FEEDBACK**.

Leaving both inside `COMPOUND` mainly preserves the old word.

### Producer verdict

**REMOVE `COMPOUND` as a current top-level verb unless future memory research gives it a distinct job. Split its surviving mechanics.**

This is not a claim that durable state is unimportant. It is the opposite: durable state appears important enough that hiding it inside a vague `compound` bucket is becoming misleading.

`GAP-007` (project memory) remains important before making a stronger positive claim.

---

# Does the whole five-part framework survive?

## As a sequence: no

The evidence increasingly makes the arrow notation misleading.

- allocation is revisable rather than a one-time front gate;
- collaboration is an allocation mode rather than the next stage;
- information state persists before, during, and after execution;
- evaluation can occur before, during, and after generation;
- persistent state feeds future allocation and context.

So:

```text
CHOOSE -> GROUND -> COLLABORATE -> VERIFY -> COMPOUND
```

is no longer an accurate causal/workflow description.

At best it is historical shorthand.

## As five distinct concerns: also probably no

The first five claims currently cluster more naturally around fewer control surfaces.

### Candidate V2 ontology

**1. ALLOCATE**  
Who or what should perform which part of the work, under what decision rights? Treat the allocation as a hypothesis that can be measured and revised.

**2. STATE**  
What information is available to the system, in what form, with what provenance, freshness, authority, and conflict/supersession rules?

**3. EVALUATE**  
What property/failure matters, what evidence or verifier can validly observe it, and what uncertainty/coverage remains?

**4. ADAPT**  
What did the measured result teach us, and what should change in allocation, state, checks, or workflow next time?

`COLLABORATE` becomes a mode inside `ALLOCATE`.

Most of the old `GROUND` and the durable-memory half of `COMPOUND` become `STATE`.

Most of the learning/improvement half of `COMPOUND`, plus CLM-0005's measure-and-revise obligation, becomes `ADAPT`.

`VERIFY` becomes `EVALUATE` only if the broader label proves useful rather than cosmetic.

## Important weakness of the candidate V2

The candidate V2 is **cleaner**, but clean diagrams are how we got into this mess.

`ADAPT` in particular is only partly supported by the current evidence. `CLM-0005` supports measuring and revising deployment hypotheses; EXP-0001 and the repo's own corrections support adaptation as field practice. But we have not yet established a broad empirical claim that a four-part `ALLOCATE / STATE / EVALUATE / ADAPT` ontology improves work.

Do not promote V2 merely because it fits the five claims aesthetically.

---

# Kill-criteria evaluation

## Criterion 1 — tautology

The original framework remains at risk of collapsing into:

> use AI appropriately, provide good information, check the work, and remember useful things.

Demoting `COLLABORATE` and making allocation/state/evaluation operational reduces that risk, but does not eliminate it.

## Criterion 2 — operationalization

The claim work improved operationality:

- allocation can be represented as an explicit hypothesis/policy;
- state failures can be represented as relevance/freshness/conflict/resolution problems;
- verifier adequacy can be represented against a property/reference/failure surface.

`COMPOUND` remains the least operational top-level term.

## Criterion 3 — prediction/improvement

Still open.

We have evidence and field cases showing why these variables matter. We do not yet have a controlled test showing that applying the whole framework improves outcomes versus a simpler workflow.

## Criterion 4 — simpler model

**Triggered enough to require redesign.**

The current evidence can plausibly be explained with fewer than five top-level concepts because collaboration is an allocation mode and grounding/compounding overlap around state.

## Criterion 5 — evidence clusters differently

**Triggered.**

The evidence clusters around allocation/configuration, information/state, evaluation/verifier adequacy, and feedback/revision more naturally than around the original sequential five verbs.

## Criterion 6 — repo experiments contradict framework

Partly triggered in structure, not thesis.

The experiments repeatedly forced components away from stage semantics:

- `COLLABORATE` ceased to be a maturity stage;
- `VERIFY` ceased to be a ladder;
- `CHOOSE` became revisable rather than one-shot;
- `GROUND` crossed into persistent state;
- `COMPOUND` became stale-state-aware rather than accumulation-oriented.

That is enough to kill the **chain interpretation** even if the underlying concerns survive.

---

# Producer recommendation before blind review

1. **Retire the arrow-chain as the candidate final framework.** Keep it in project history as the scaffold that generated the research questions.
2. **Demote COLLABORATE from top-level status** into allocation/execution modes.
3. **Replace CHOOSE with an allocation hypothesis/control surface**, likely `ALLOCATE`.
4. **Merge GROUND with durable-state management into a broader STATE concern.**
5. **Keep VERIFY/EVALUATE as a distinct concern**, with the evidence/architecture boundary from CLM-0004.
6. **Remove COMPOUND as a single top-level bucket for now**; distribute its state mechanics into STATE and its learning mechanics into a candidate ADAPT/FEEDBACK concern.
7. **Do not accept the four-part V2 yet.** Send the five supported claims plus kill criteria to a fresh critic and ask whether the new ontology is genuinely simpler or just framework refactoring.

## Current best summary

The five verbs did something useful even if they die.

They acted as **research bait**.

We gave ourselves five boxes, then the evidence kept refusing to stay inside them.

That is a better outcome than preserving the boxes.
