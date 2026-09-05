# Research Gaps

This file tracks questions the current corpus does **not** answer well enough yet.

The point is not to collect more PDFs for sport. Each gap should correspond to a decision, framework element, or manuscript claim that would otherwise rest on vibes.

## Priority A — Verification at scale

### GAP-001 — Does independent AI review actually improve reliability?

We like the workflow idea of having a second model/session critique a first model's work, especially when one human cannot realistically inspect every generated artifact in depth.

**What we have:**
- evidence that evaluation burden is real (`EVD-0007`, `EVD-0008`)
- evidence that overconfidence and overreliance matter (`EVD-0002`, `EVD-0006`)
- conceptual work suggesting antagonistic/provocative AI may support thinking

**What we do not have:**
- strong empirical evidence on independent-model critique versus self-critique
- error-correlation rates when reviewer and producer use the same model family
- whether model diversity improves review quality
- when multi-agent review merely creates confident consensus around the same mistake

**Need:** RCTs, benchmark studies, field studies, or strong HCI experiments on LLM-as-critic, debate, devil's advocate, independent review, ensemble review, and correlated failure.

---

### GAP-002 — What is the best way to combine deterministic checks, AI review, and human judgment?

Our proposed verification hierarchy is intuitively strong:

`deterministic checks -> primary evidence -> independent AI review -> adversarial reasoning -> human judgment`

But that hierarchy is currently **our design**, not a validated universal ordering.

**What we have:**
- production-to-evaluation burden (`EVD-0008`)
- critical thinking shifting to verification and stewardship (`EVD-0007`)
- real software workflows where fixed outcome measures matter (`EVD-0003`)

**What we do not have:**
- empirical work comparing verification architectures
- evidence on risk-tiering: which work should be tested, sampled, double-reviewed, or fully human-reviewed
- error-detection rates and costs across unit tests, schemas, static checks, model critics, and humans

**Need:** software-engineering studies, human factors, quality assurance, AI-assisted verification, test-generation research, and high-stakes human-AI oversight literature.

---

### GAP-003 — Can AI effectively challenge the user's bad premise?

"Question yourself as hard as you question the AI" is likely a major theme.

**What we have:**
- metacognitive framing around self-awareness and confidence (`EVD-0006`, `EVD-0009`)
- Tools for Thought points toward antagonistic/provocative AI

**What we do not have:**
- strong evidence on asking AI to falsify the user's theory
- evidence on devil's-advocate agents, constructive disagreement, or adversarial prompting reducing confirmation bias
- conditions where a critic helps versus merely adding noise or motivated counter-argument

**Need:** HCI/decision-making studies on antagonistic AI, devil's advocates, cognitive forcing functions, structured disagreement, calibration, and confirmation bias.

## Priority A — Workflow and productivity

### GAP-004 — How should end-to-end AI productivity actually be measured?

`EVD-0003` is a warning that perceived speedup can be badly wrong. `EVD-0008` shows why review and workflow costs can eat gains.

**What we do not have:**
- a defensible cross-domain measurement framework that includes generation time, review time, rework, errors, quality, learning, interruption cost, and delayed maintenance cost
- evidence on whether common measures such as output volume, commits, words, or self-reported time savings are systematically misleading
- more recent 2026 field evidence using frontier agentic tools

**Need:** recent field experiments and measurement papers, especially studies that fix task outcomes before treatment and measure total cycle time plus quality.

---

### GAP-005 — Can people reliably decide what to ask, explore, collaborate on, or delegate?

The jagged frontier (`EVD-0001`, `EVD-0002`) makes task selection central. Microsoft's four-mode framework (`EVD-0012`) is useful but descriptive and vendor-authored.

**What we do not have:**
- validated decision rules for task allocation between human and AI
- evidence that users can accurately predict whether a task lies inside a model's frontier
- interventions that improve task/model fit decisions
- evidence for when delegation versus augmentation produces better outcomes

**Need:** research on automation strategy, task allocation, delegation, calibrated reliance, human-AI complementarity, and adaptive autonomy.

## Priority A — Context and project memory

### GAP-006 — What does modern evidence say about context curation with 2025-2026 long-context models?

`EVD-0010` is important, but its model generation is old enough that we should not build a 2026 operating model on it alone.

**What we do not have:**
- modern long-context evaluations for current GPT/Claude/Gemini-class models
- evidence comparing curated context packs versus maximal context dumps
- context rot, distractor sensitivity, stale/contradictory context, and retrieval precision
- practical findings for long-running agent/project work rather than QA benchmarks alone

**Need:** 2025-2026 long-context evaluations, RAG/context-engineering experiments, distractor studies, context compression, memory systems, and agent state management.

---

### GAP-007 — Does externalized project memory actually improve long-running AI work?

The repo itself is betting on versioned source records, evidence units, decisions, context packs, and provenance.

**What we have:**
- long-context limitations (`EVD-0010`)
- organizational arguments for capturing and diffusing learning in the Work Trend Index

**What we do not have:**
- empirical comparisons of raw conversation history versus structured memory
- evidence on decision logs, provenance graphs, retrieval systems, or version-controlled "second brains" for LLM collaboration
- failure modes from stale memory, incorrect summaries, and memory poisoning

**Need:** research on agent memory, external memory, RAG, knowledge graphs, episodic/semantic memory, provenance, and long-horizon task performance.

## Priority B — Human cognition and skill

### GAP-008 — When does AI teach the human versus deskill the human?

The corpus points in both directions. `EVD-0005` is consistent with learning in customer support. Tools for Thought and the critical-thinking literature raise concerns about overreliance and cognitive offloading.

**What we do not have:**
- strong longitudinal evidence in professional knowledge work
- which interaction modes produce learning versus skill atrophy
- whether making the human attempt a task before seeing AI output changes retention
- how expertise level changes these effects

**Need:** longitudinal workplace studies, tutoring/learning transfer studies with relevance to adults, cognitive offloading, skill retention, and "AI removed" follow-up tests.

## Priority B — Agentic work

### GAP-009 — What happens when generated work exceeds human review capacity?

This is increasingly our actual use case: one person can orchestrate multiple agents that collectively produce more code/research/prose than the person can read line-by-line.

**What we do not have:**
- empirical work on supervision of multiple AI agents by one human
- review-capacity saturation and alert fatigue
- optimal sampling/escalation strategies
- correlated agent errors and handoff failures
- when extra agents improve outcomes versus multiplying bullshit

**Need:** multi-agent systems, supervisory control, human factors, exception-based review, agent orchestration, and empirical agentic coding/research studies.

## Priority C — Writing pipeline

### GAP-010 — How risky is a separate "humanizer" or voice-rewrite pass?

We intend to separate factual/canonical text from voice rewriting and then semantically diff the result.

**What we do not have:**
- evidence on factual drift during style transfer/rewrite by LLMs
- methods for semantic equivalence checking after rewriting
- whether independent fact-checking catches strengthened causality, changed scope, or lost caveats

**Need:** text style transfer fidelity, semantic preservation, factual consistency after rewriting, entailment/NLI-based checking, and LLM editing studies.

## Lower-priority landscape gaps

- The full AI Fluency framework source should be obtained; the current Project Source is only the summary slide.
- We should identify which "prompt engineering" recommendations are now generic baseline advice so the report does not accidentally rediscover Persona + Task + Context + Format and declare victory.
- We need newer evidence on agentic productivity than the early-2025 developer RCT, while preserving METR as an important historical/perception result.

## Research ordering

1. GAP-001 through GAP-006 first: these affect the core operating model.
2. GAP-007 through GAP-009 next: these affect the second-brain/agent architecture and our own case study.
3. GAP-010 when the manuscript pipeline begins.

A gap closes only when evidence is ingested into source/EVD records. A Deep Research answer by itself does not close anything.
