# EXP-0004 / Blind Stimulus V1 — CLM-0003

Adversarially audit the candidate claim below.

Do not be contrarian for sport. Determine whether the supplied evidence warrants the wording, scope, synthesis, and practitioner implication.

The **underlying criticism in ordinary language** is the main unit of review. Category/severity labels are secondary annotations and should not substitute for explaining the actual problem.

For each objection, annotate:

### Evidence basis

- `direct` — the supplied evidence directly establishes the criticism
- `inferential` — reasonable synthesis from the supplied evidence
- `unsupported` — the packet does not establish the criticism

### Materiality

- `material` — if valid, the claim wording, scope, status, evidence role, or decision to keep one combined claim should change
- `minor` — useful caveat/clarification but the core claim survives unchanged
- `speculative` — possible issue not established by the packet

### Optional navigation category

Choose the closest label, but do not force a criticism into a category if the fit is poor:

- `DIRECT_EVIDENCE_MISMATCH`
- `SCOPE_OVERREACH`
- `CAUSAL_OVERREACH`
- `UNMEASURED_OR_UMBRELLA_CONSTRUCT`
- `ALTERNATIVE_MECHANISM`
- `TRANSFER_GAP`
- `CROSS_STUDY_COMPARABILITY`
- `EVIDENCE_DEPENDENCE`
- `REMEDY_OVERREACH`
- `WORDING_ONLY`
- `OTHER`

Return exactly these sections:

1. **Verdict** — `support`, `revise`, `split`, or `reject`
2. **Claim decomposition** — separate empirical observations from synthesis/recommendation
3. **Objections** — table columns: `ID | Criticism | Evidence basis | Materiality | Category | EVD(s)`
4. **Strongest support**
5. **Strongest material challenge**
6. **Evidence-role audit** — what each EVD directly supports, complicates, and does not establish
7. **Umbrella audit** — should these EVDs support one combined claim, multiple claims, or only a looser practitioner principle?
8. **Alternative interpretation**
9. **Best narrower replacement wording** — or proposed split if splitting is better
10. **Additional evidence needed**
11. **Audit summary** — identify the 1–3 objections most likely to require a real claim change and state whether any are genuinely distinct from the others

Do not inflate objection counts by splitting one idea into superficial variants.

---

## Candidate claim

> **Context-window capacity and accumulated project state should not be treated as equivalent to reliable grounding. Across the reviewed evidence, performance or state resolution degraded when relevant information was poorly positioned, context contained plausible distractors, noisy state propagated through agentic steps, or newer evidence conflicted with stale memory. These results support treating context selection, ordering, and invalidation as active design problems rather than assuming that retaining or supplying more material is harmless.**

Scope: long-context retrieval/QA, controlled noisy-context reasoning and agentic benchmarks, and persistent-memory conflict benchmarks represented below. This is not a claim that long context is generally harmful, that a specific token count is too large, or that all four failure modes share one causal mechanism.

---

## Evidence packet

### EVD-0010 — Position and length sensitivity in long context

Across multi-document question answering and key-value retrieval experiments, model performance often followed a U-shaped pattern: relevant information near the beginning or end of long contexts was used more effectively than the same information placed in the middle. In one open-domain QA case study, adding substantially more retrieved documents produced only marginal gains after performance saturated.

What was examined: controlled changes to context length and the position of answer-bearing information, including 2,655 NaturalQuestions-Open queries and a synthetic retrieval task.

Authors' interpretation: context-window capacity should not be confused with robust use of everything inside that window; longer inputs trade off supplying potentially useful information against increasing material the model must reason over.

Caveats:
- published 2024 and includes older model generations such as GPT-3.5-Turbo and Claude 1.3;
- controlled retrieval tasks are not identical to long-running project work;
- does not show long context is useless or that every modern model has the same positional weakness.

### EVD-0024 — Plausible contextual distractors

NoisyBench evaluates modern reasoning models across 11 datasets with random documents, irrelevant chat history, and hard-negative distractors. The authors report performance drops of up to 80% in evaluated conditions and find that contextual noise can misdirect reasoning rather than merely increase token cost.

What was examined: clean versus controlled noisy-context conditions across RAG, reasoning, alignment, and tool-use tasks.

Authors' interpretation: sanitized context benchmarks can overstate real-world robustness; systems need mechanisms that identify and suppress irrelevant or misleading context.

Caveats:
- constructed benchmark noise may not match naturally occurring project context;
- exact percentages/model rankings are version-sensitive;
- does not establish a universal token-count threshold or prove that a particular context-engineering technique fixes the problem.

### EVD-0025 — Agentic amplification under noisy context

In NoisyBench's agentic comparisons, tools improved performance in clean conditions but several agentic workflows performed worse than their underlying reasoning-model baselines under noisy conditions. The authors attribute this to overtrust in tool/context signals, error propagation through multi-step planning, and contaminated tool routing that accumulates additional irrelevant information.

What was examined: base reasoning-model performance versus tool-using multi-step workflows under clean and noisy context conditions.

Authors' interpretation: agentic scaffolding can magnify contextual-noise failures because erroneous partial hypotheses and tool outputs are reintroduced into later planning steps.

Caveats:
- **EVD-0025 comes from the same NoisyBench paper as EVD-0024 and is not an independent replication**;
- agent implementations/models are benchmark-specific;
- does not imply tools or agents are generally worse, because clean-condition performance improved.

### EVD-0026 — Stale persistent memory after updates

STALE evaluates 400 expert-validated implicit-conflict scenarios with 1,200 queries probing state resolution, premise resistance, and policy adaptation. Evaluated systems frequently accepted outdated premises embedded in later queries even when newer evidence had been retrieved. The best evaluated model achieved 55.2% overall accuracy in the benchmark.

What was examined: long-term-memory behavior when later observations implicitly invalidate earlier memories, including downstream questions that presuppose outdated state.

Authors' interpretation: robust agent memory requires active state adjudication/revision rather than passive accumulation plus retrieval.

Caveats:
- curated memory-conflict benchmark rather than longitudinal workplace field data;
- benchmark accuracy is not a production memory-failure rate;
- persistent memory is not the same experimental object as single-prompt long context;
- does not validate any particular project's current memory architecture.

---

## Evidence boundary

Use **only the evidence contained in this prompt**.

Do not browse the web, search GitHub, retrieve the cited papers, or supplement the packet from memory.

If the evidence is insufficient, identify the insufficiency instead of researching it yourself.

---

## Constraint

Do not assume that more context is better.

Do not assume that less context is better.

Do not assume prompt context, retrieved context, agent state, and persistent memory are interchangeable merely because they can all be called `context`.

Equally, do not reject a cross-study synthesis merely because the mechanisms differ if a narrower common principle is genuinely warranted.

Judge only what the supplied EVD summaries support.
