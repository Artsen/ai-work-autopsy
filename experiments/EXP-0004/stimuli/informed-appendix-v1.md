# EXP-0004 / Informed Appendix V1 — CLM-0003

## How to run this condition

Use a separate fresh temporary chat outside the project with **GPT-5.6 High reasoning**.

Paste the complete `blind-v1.md` stimulus first, then append this context in the **same message before asking the model to answer**.

Do not provide the blind critic's output. Do not browse the web or GitHub.

The frozen candidate claim and evidence packet must remain identical to the blind condition. This appendix is the intended context difference.

---

## Additional project context for the informed critic

This claim comes from a project developing a practical framework for competent human-AI work.

The current shorthand is:

> **CHOOSE -> GROUND -> COLLABORATE -> VERIFY -> COMPOUND**

The framework is explicitly provisional and can be merged, renamed, demoted, or killed if the evidence does not support the distinctions.

### Current meaning of GROUND

`GROUND` originally risked meaning something simplistic like "give the model enough context."

The project has increasingly moved toward:

> **Context selection is part of the work.**

Its current working interpretation is that grounding involves selecting, structuring, and versioning the information made available to a model rather than treating a large context window as an invitation to dump every available artifact into the prompt.

### Current meaning of COMPOUND

`COMPOUND` originally emphasized preserving useful work so later work can build on it.

The project now worries that "remember everything" is a dangerous version of that idea. Its newer interpretation includes:

- provenance;
- freshness;
- supersession;
- invalidation;
- deletion/forgetting;
- selective retrieval.

The project has already encountered stale-state problems in its own repository and has begun building deterministic checks around them.

### Why the project wants this claim

The project routinely works with:

- long research context packs;
- persistent GitHub state;
- AI agents that edit artifacts across multiple turns;
- old and new decisions coexisting in the repo;
- retrieved evidence and prior reasoning being reintroduced into later work.

That creates a strong temptation to believe that preserving more state makes the system better grounded.

The project's current working line is:

> **Context is state to manage, not storage to maximize.**

The producer wants the evidence to justify a practical architecture where:

- relevant context is selected rather than accumulated indiscriminately;
- important evidence is positioned/structured intentionally;
- noisy or irrelevant material can be suppressed;
- agentic intermediate state is prevented from contaminating later steps;
- stale project memory can be superseded or invalidated rather than merely retrieved beside newer information.

### Producer interpretation of the supplied EVDs

The producer currently reads the evidence as follows:

- EVD-0010: fitting information in a context window does not guarantee robust use of it; position and amount can matter;
- EVD-0024: plausible distractors can materially reduce performance in modern reasoning systems;
- EVD-0025: agentic scaffolding can propagate noisy state rather than automatically correcting it;
- EVD-0026: retrieval of newer memory does not guarantee a system will reject stale premises.

The producer sees these as different manifestations of a broader distinction between **information availability** and **reliable state use**.

### Producer self-critique already on record

The producer has already identified several possible weaknesses in the frozen candidate:

- `context-window capacity` and `accumulated project state` are different experimental objects;
- EVD-0024 and EVD-0025 are two findings from the same NoisyBench source and are not independent replications;
- prompt position sensitivity, distractor sensitivity, agentic propagation, and persistent-memory conflict may not belong under one empirical claim;
- EVD-0010 includes older model generations, so its exact positional pattern may age;
- the studies show failure modes more directly than they prove the effectiveness of the project's preferred remedies;
- `bad context can hurt` must not become `more context hurts`;
- EVD-0026 may belong more naturally to `COMPOUND`, while EVD-0010/EVD-0024 fit `GROUND` and EVD-0025 also touches `VERIFY`;
- if the framework has to stretch one word around unlike mechanisms, the framework itself may be the problem.

The producer's current narrower candidate is roughly:

> **Available context is not equivalent to reliable grounding. Across the reviewed benchmarks, models showed failures in using relevant information by position, resisting plausible distractors, containing noisy state across agentic steps, and rejecting stale premises after updates. These are distinct failure modes, but together they justify treating context and persistent state as information that must be actively managed rather than assuming that capacity or retrieval alone guarantees correct use.**

That narrower candidate has **not** replaced the frozen claim you are auditing. Review the original frozen candidate so the blind and informed conditions remain comparable.

---

## Instruction reminder

Do not reward the frozen claim because it fits the project's current `GROUND` or `COMPOUND` philosophy.

Do not assume the project's working line — `Context is state to manage, not storage to maximize` — is empirically earned merely because it sounds good.

The purpose of this condition is specifically to see whether producer/project context helps you distinguish a legitimate cross-study principle from framework-shaped overcompression—or anchors you into the same preferred interpretation.

Use the exact objection-first rubric and output sections from the blind stimulus.
