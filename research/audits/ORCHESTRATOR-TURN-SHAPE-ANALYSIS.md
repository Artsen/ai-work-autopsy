# Orchestrator Turn-Shape Analysis

## Purpose

A small descriptive analysis of the **ADAM 2** export to test one observation from the qualitative reconstruction:

> the amount of text the human supplied was often a poor proxy for the amount of work/decomposition represented by the conversational turn.

This is not a productivity benchmark and not a general claim about agentic systems. It is a case description of one orchestrator session.

ADAM 1 is excluded from turn-pair statistics because its export order is branch-scrambled. ADAM 2 contains 32 sequential human -> ChatGPT pairs and is suitable for basic turn-shape description.

Word counts use a simple local tokenizer over the private exported Markdown. Raw chats are not committed.

---

## Basic turn sizes

Across the 32 sequential ADAM 2 pairs:

| Measure | Human turn | ADAM visible response |
|---|---:|---:|
| median words | 58 | 757 |
| mean words | 183 | 794 |
| 25th percentile | 21 | 551 |
| 75th percentile | 241 | 978 |

The median response-to-human word-count ratio was approximately **11.9x**.

That number should **not** be interpreted as `ADAM did 11.9x the work`. Long prose is not work, short prose is not insight, and many human turns contain pasted machine receipts rather than authored reasoning.

The useful point is narrower: the transcript interface is highly asymmetric, and a short visible human turn can front a much larger hidden/tool work interval.

### Short-turn frequency

Of the 32 human turns:

- 5 were 10 words or fewer;
- 12 were 25 words or fewer;
- 15 were 50 words or fewer.

Several of the shortest turns were immediately associated with responses reporting substantial completed project work.

| Human turn | Human words | ADAM response words | What the response reports |
|---|---:|---:|---|
| `Great! Now what?` | 3 | 1,045 | closes the previous evidence lane and moves the project into writing |
| `Sounds good, please continue` | 4 | 929 | tightens EXP-0009's blind corpus/protocol before model execution |
| `nice lets keep going!` | 4 | 722 | finishes Section 10 work and stops at the next local/API boundary |
| `Okay my dude, take a wheel` | 6 | 888 | merges PR #18, closes Issue #17, opens the next source-state work, and returns a bounded Astra prompt |
| `okay you can keep going and working on what you were` | 11 | 956 | finishes AUTO-0001 and moves into the semantic-ledger baseline |

Again, visible response length is not the result. The Git/issue/PR receipts are what establish that multiple durable actions occurred during those turns.

---

## Preliminary human-turn function coding

Each of the 32 ADAM 2 human turns was assigned one **primary** function for a rough descriptive pass. This coding is subjective and intentionally coarse; several turns could reasonably receive multiple labels under the richer interaction codebook.

| Primary function | Count | Share |
|---|---:|---:|
| local execution / returned receipt | 13 | 40.6% |
| continue / delegate / approve next work | 7 | 21.9% |
| boundary / correction / resource constraint | 4 | 12.5% |
| new source / outside review input | 3 | 9.4% |
| comprehension / `what now?` request | 3 | 9.4% |
| handoff trigger | 1 | 3.1% |
| new project goal | 1 | 3.1% |

Two categories therefore account for **20 of 32 turns (62.5%)**:

1. the human returning an execution/result receipt; or
2. the human authorizing the orchestrator to continue.

That is consistent with the qualitative impression that the human did **not** spend most turns supplying detailed work breakdowns.

But frequency is not importance.

The comparatively rare boundary/correction turns include some of the highest-leverage interventions in the session: restoring the ChatGPT/Astra operating split after Brain Swap, constraining paid Astra use, challenging the manuscript's representation of the lived process, and redirecting architecture/research assumptions.

So a naive turn-count analysis would understate the human contribution for the same reason a naive token-count analysis would overstate the model contribution.

---

## Two different kinds of human work appear in the transcript

### 1. Bridge / execution work

A large share of turns are the human carrying information across environments:

```text
ADAM instruction
    ↓
human executes command / starts Astra / waits
    ↓
human pastes receipt
    ↓
ADAM interprets result
```

This is operationally necessary in the observed setup, but it is not the same as research-design authorship.

### 2. Boundary / steering work

Less frequent turns change the branch itself:

```text
this reviewer context isn't controlled
are we rebuilding existing tools?
Astra costs money
this explanation doesn't make sense
I did not actually perform the protocol you just described
```

These turns tend to be small in volume and large in downstream consequence.

The distinction suggests that **human effort should not be measured only as active execution time**. The 4.5 seconds of prospectively measured EXP-0009 command-bridge time, for example, captures a real cost component but obviously does not measure the human's conceptual steering, reading, judgment, or later correction.

---

## What the orchestrator appears to compress

From the human-facing side, ADAM 2 frequently compresses several project-management/research operations into one turn:

1. state reconciliation;
2. queue selection;
3. task decomposition;
4. direct GitHub execution;
5. validity/CI gating;
6. local-tool routing;
7. interpretation of the result;
8. explanation of the next decision.

The human sees one answer after the interval.

That means a transcript-only reader can miss the fact that **some assistant turns are summaries of already-completed actions, not plans for future actions**.

This timing point is essential for the manuscript reconstruction.

---

## Why this matters for the AI-work question

This case gives us a concrete reason to distinguish:

- **instruction granularity** — how detailed the human message is;
- **task decomposition** — who creates the executable subproblems;
- **execution** — who/tool actually performs them;
- **decision authority** — who determines what the result changes;
- **state authority** — what durable representation controls the next turn.

Those properties did not reliably live in the same actor.

A six-word delegation could leave task decomposition almost entirely to the orchestrator. A one-sentence human objection could nevertheless change the entire research design. A local worker could make dozens of file changes without deciding whether the result was accepted. Git could be authoritative about current project state while the human remained authoritative about missing operating context or whether the manuscript felt false.

This is stronger and more precise than calling the setup simply `human in the loop`.

---

## Limits

- N = 32 sequential pairs from one orchestrator session.
- ADAM 1 is excluded from pair statistics because its export order is unreliable.
- Word counts measure visible text only, not reasoning, tool work, reading time, or focused human time.
- The primary-function coding was performed for exploratory case analysis and is not independently coded.
- The session evolved over time; early and late turns are not exchangeable trials.
- The user and orchestrator shared accumulated project context, so short turns often depend on extensive prior state.
- None of these descriptive statistics establish that this interaction pattern is efficient, optimal, or transferable.

The safe conclusion is simply:

> **In ADAM 2, the visible human message was often a compressed steering or transport interface to a much larger orchestrated work unit.**

The qualitative event ledger is required to understand who actually contributed what.