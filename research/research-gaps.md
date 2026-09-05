# Research Gaps

This file tracks questions the current corpus does **not** answer well enough yet.

The point is not to collect more PDFs for sport. Each gap should correspond to a decision, framework element, or manuscript claim that would otherwise rest on vibes.

A gap can become **narrower** without becoming closed. That is what DR-0001 has mostly done so far.

## Priority A — Verification at scale

### GAP-001 — Does independent AI review actually improve reliability?

**Status: OPEN, now substantially narrower.**

We like the workflow idea of having a second model/session critique a first model's work, especially when one human cannot realistically inspect every generated artifact in depth.

**What we now have:**
- evaluation burden and confidence/overreliance evidence (`EVD-0007`, `EVD-0008`)
- multi-agent debate often failing to beat strong simple baselines (`EVD-0022`)
- self-refinement amplifying self-bias (`EVD-0027`)
- critique/correction as separable, pairing-dependent capabilities (`EVD-0028`)
- positive debate evidence under controlled information asymmetry (`EVD-0029`)
- failure-specific cross-model auditor performance (`EVD-0031`)
- repeated-judge stochastic instability (`EVD-0033`)

**What we still do not have:**
- a convincing factorial comparison of self-review vs blind fresh-session review vs full-context review vs cross-model/cross-family review vs human review
- real-world correlated-error rates by reviewer configuration
- evidence that a different provider/family is a reliable proxy for independent errors
- direct evidence on whether giving the critic the full prior conversation helps diagnose framing or contaminates it

**Need next:** this gap now justifies a narrow reviewer-independence/context-contamination research mission or our own controlled experiment, not another generic literature sweep.

---

### GAP-002 — What is the best way to combine deterministic checks, AI review, and human judgment?

**Status: PARTIALLY ANSWERED; the fixed hierarchy has been rejected.**

The original proposed hierarchy was:

`deterministic checks -> primary evidence -> independent AI review -> adversarial reasoning -> human judgment`

That is no longer canonical. `DEC-0003` is accepted and `workflow/VERIFICATION.md` now treats verification as a routing architecture based on validity, error coverage, uncertainty, and cost of escape.

**What we now have:**
- production-to-evaluation burden (`EVD-0008`)
- critical thinking shifting to verification/stewardship (`EVD-0007`)
- objective/perceived productivity divergence (`EVD-0003`)
- deterministic-oracle incompleteness (`EVD-0019`)
- calibrated selective judge escalation (`EVD-0030`)
- failure-specific cross-model auditing (`EVD-0031`)
- AI code-review accuracy limitations (`EVD-0032`)
- stochastic LLM-judge reliability limits (`EVD-0033`)

**What we still do not have:**
- an end-to-end cost/recall comparison across deterministic checks, AI review, selective human escalation, and full human review
- a general risk-tiering rule for different error classes
- evidence that any one verification architecture dominates across domains

**Need next:** verification economics and error-class-specific routing remain research holes, but we no longer need more evidence merely to reject a universal ladder.

---

### GAP-003 — Can AI effectively challenge the user's bad premise?

**Status: OPEN. Persuasion evidence is arriving faster than truth-tracking evidence.**

"Question yourself as hard as you question the AI" remains a likely major theme.

**What we have:**
- metacognitive framing (`EVD-0006`, `EVD-0009`)
- Tools for Thought research agenda
- primary sources now available on cognitive forcing, hallucination/reliance behavior, conspiracy-belief counterargument, and personalized AI persuasion

**What we still do not have:**
- strong evidence that a devil's-advocate AI improves objectively scored professional decisions
- whether counterargument helps when the user's starting belief is already correct
- whether critics create false balance or merely move beliefs because they are persuasive
- blind-critic versus full-conversation/context-contaminated critic experiments

**Need next:** ingest Batch D carefully without converting "persuasion" into "epistemic improvement."

## Priority A — Workflow and productivity

### GAP-004 — How should end-to-end AI productivity actually be measured?

**Status: OPEN, evidence base expanding.**

`EVD-0003` is a warning that perceived speedup can be badly wrong. `EVD-0008` shows why review and workflow costs can eat gains.

**New source availability:**
- large developer field experiments (Cui et al.) have a free SSRN manuscript despite the paywalled final article
- *Shifting Work Patterns* is uploaded
- maintenance-burden/technical-debt preprint is uploaded
- practical automated code-review study is uploaded
- METR's 2026 design update remains an important methodological source

**What we still do not have:**
- a defensible cross-domain measurement framework jointly covering generation, review, rework, quality, defects, maintenance, interruption, learning, and delayed costs
- months-long agentic field experiments with downstream defect/maintenance outcomes
- a clean modern average effect that survives task selection and concurrent-agent parallelism

**Need next:** Batch C EVD extraction, especially throughput vs time-use vs maintenance/reviewer burden.

---

### GAP-005 — Can people reliably decide what to ask, explore, collaborate on, or delegate?

**Status: PARTIALLY ANSWERED; the original framework has already changed.**

The jagged frontier (`EVD-0001`, `EVD-0002`) makes task selection central. Microsoft's four-mode framework (`EVD-0012`) is useful but descriptive and vendor-authored.

**What we now have:**
- selective automation/direct-assistance experiment (`EVD-0020`)
- professional radiology allocation experiment (`EVD-0021`)
- existing P&G collaboration evidence (`EVD-0011`)
- primary papers uploaded on user calibration and cross-domain belief spillover

These are sufficient to accept `DEC-0004`: COLLABORATE is an allocation choice, not a mandatory maturity stage.

**What remains open:**
- whether users can accurately predict task/model fit across a jagged frontier
- interventions that improve those predictions over repeated heterogeneous work
- generalization from structured classification/diagnostic tasks to open-ended generative work
- how to surface uncertainty and handoffs without creating review fatigue

**Need next:** ingest calibration/belief-spillover sources and investigate repeated task-fit forecasting.

## Priority A — Context and project memory

### GAP-006 — What does modern evidence say about context curation with 2025-2026 long-context models?

**Status: PARTIALLY ANSWERED on noise; OPEN on practical curation architecture.**

`EVD-0010` established older-model position sensitivity. DR-0001 added modern evidence:

- plausible distractors can sharply degrade modern reasoning models (`EVD-0024`)
- agentic workflows can amplify contaminated context (`EVD-0025`)
- long delegated artifact editing can degrade with document size, interaction length, and distractors (`EVD-0023`)

**What we still do not have:**
- strong direct comparisons of curated chapter/project context packs versus maximal history
- production evidence on contradictory project artifacts and retrieval precision
- a stable recipe for current GPT/Claude/Gemini-class systems across task types
- enough evidence to say a specific compression/RAG/context-pack strategy is generally best

**Need next:** ingest ParetoRAG and related context/memory sources; likely a narrower curation/memory research run later.

---

### GAP-007 — Does externalized project memory actually improve long-running AI work?

**Status: OPEN, with much stronger failure-mode evidence.**

The repo itself is betting on versioned source records, evidence units, decisions, context packs, and provenance.

**What we now have:**
- long-context limitations (`EVD-0010`)
- modern contextual-noise evidence (`EVD-0024`, `EVD-0025`)
- stale-memory invalidation failure (`EVD-0026`)
- repeated artifact corruption during long delegation (`EVD-0023`)
- uploaded sources on bounded typed memory and negative transfer in external agent memory, awaiting EVD extraction

**What we still do not have:**
- a longitudinal professional comparison of raw chat history vs rolling summary vs RAG over authoritative artifacts vs structured editable memory
- evidence that decision logs/provenance/version control improve months-long human-AI project outcomes
- validated retrieval/supersession rules for a real second brain

**Need next:** ingest AgenticSTS, continual-memory, ParetoRAG, and STALE mitigation results; the repo itself remains a field case study, not proof.

## Priority B — Human cognition and skill

### GAP-008 — When does AI teach the human versus deskill the human?

**Status: OPEN.**

The corpus points in both directions. `EVD-0005` is consistent with learning in customer support. Tools for Thought and the critical-thinking literature raise concerns about overreliance and cognitive offloading.

**What we do not have:**
- strong longitudinal evidence in professional knowledge work
- which interaction modes produce learning versus skill atrophy
- whether making the human attempt a task before seeing AI output changes retention
- how expertise level changes these effects

**Need:** longitudinal workplace studies, tutoring/learning transfer studies with relevance to adults, cognitive offloading, skill retention, and "AI removed" follow-up tests.

## Priority B — Agentic work

### GAP-009 — What happens when generated work exceeds human review capacity?

**Status: OPEN, but "more agents = more safety" is already weakened.**

This is increasingly our actual use case: one person can orchestrate multiple agents that collectively produce more code/research/prose than the person can read line-by-line.

**What we now have:**
- multi-agent debate often failing to beat simple baselines (`EVD-0022`)
- agentic noise amplification (`EVD-0025`)
- long delegated artifact corruption (`EVD-0023`)
- reviewer instability and failure-specific auditor evidence (`EVD-0031`, `EVD-0033`)

**What we still do not have:**
- empirical human supervision-capacity curves for multiple agents
- alert/review saturation and sampling strategies
- cost/recall tradeoffs for exception-based review
- real-world correlated agent-error and handoff-failure rates

**Need:** supervisory-control literature plus empirical agentic coding/research workflows.

## Priority C — Writing pipeline

### GAP-010 — How risky is a separate "humanizer" or voice-rewrite pass?

**Status: OPEN; defer until the manuscript pipeline begins.**

We intend to separate factual/canonical text from voice rewriting and then semantically diff the result.

**What we do not have:**
- evidence on factual drift during style transfer/rewrite by LLMs
- methods for semantic equivalence checking after rewriting
- whether independent fact-checking catches strengthened causality, changed scope, or lost caveats

**Need:** text style transfer fidelity, semantic preservation, factual consistency after rewriting, entailment/NLI-based checking, and LLM editing studies.

## Lower-priority landscape gaps

- The full AI Fluency framework source should be obtained; the current Project Source is only the summary slide.
- We should identify which "prompt engineering" recommendations are now generic baseline advice so the report does not accidentally rediscover Persona + Task + Context + Format and declare victory.
- The Project Source 25-file limit means the GitHub source ledger must be treated as the canonical inventory rather than the UI upload list.

## Research ordering

1. Ingest Batch C productivity/allocation and Batch D adversarial-reasoning evidence.
2. Ingest memory/context mechanics before designing our own repo experiment.
3. Use a narrow DR-0002 only for reviewer independence/context contamination or another hole the ingested literature still cannot answer.
4. Do not launch broad research merely because more PDFs exist.
5. GAP-010 when the manuscript pipeline begins.

A gap closes only when evidence is ingested into source/EVD records. A Deep Research answer by itself does not close anything.
