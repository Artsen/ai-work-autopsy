# Orchestrator Interaction Codebook

## Purpose

This codebook is for reconstructing **how the work was actually decomposed across the human, the ChatGPT orchestrator sessions, local Astra/Codex execution, external reviewers, and GitHub**.

It is a case-analysis instrument for this project. It is **not** a validated general taxonomy of human-AI collaboration.

The motivating problem is that the repository can make the project look more intentional and sequential than the lived interaction was. The finished records say things such as `freeze`, `review`, `adjudicate`, `accept`, and `supersede`. The human-facing interaction was usually much less formal: a question, a complaint, a pasted result, a `what now?`, or a `take the wheel`.

The reconstruction therefore treats the interaction itself as an object of analysis.

---

## Unit of analysis: one interaction event

The preferred unit is not `prompt -> answer`.

It is:

```text
human turn
    ↓
problem / constraint / receipt introduced
    ↓
agent work interval
    ├── inspect state
    ├── use tools
    ├── edit GitHub
    ├── design or adjudicate work
    └── possibly request or consume local execution
    ↓
visible orchestrator response
    ↓
next human steering turn
    ↓
durable consequence, if any
```

This matters because the orchestrator frequently used tools **before** producing its visible response. A commit or PR update may therefore belong to the work interval caused by a human turn even though its timestamp precedes the assistant message the human eventually saw.

The author's recollection is that some of these work intervals were substantial, occasionally on the order of an hour. The exported chats do not provide a trustworthy wall-clock measure for those intervals, so **do not reconstruct duration from commit spacing or message adjacency**.

---

## Clock / ordering rules

### 1. Git is the durable event clock

Use commit, PR, issue, workflow, and experiment timestamps to establish that a durable event happened by a particular time.

Git time does **not** prove when the human became aware of the event.

### 2. The chat exports are the interaction record, not a trusted clock

The ADAM 1 export is branch/order-scrambled. Neighboring blocks are not sufficient evidence that one message immediately followed another.

The ADAM 2 export is much more sequential, but repository receipts still outrank transcript adjacency when reconstructing project state.

### 3. Agent-side commits can occur inside one visible turn

When an orchestrator response says it inspected state, changed GitHub, merged/opened work, and then reports the result, those actions are treated as occurring inside the response's hidden/tool interval unless contrary evidence exists.

### 4. Astra/Codex/local work is a separate interval

When ADAM gives the human an exact local command or Astra prompt, the local worker's resulting commits are attributed to that bounded execution interval, not silently to the orchestrator.

### 5. Never manufacture elapsed human time

If no prospective stopwatch exists, mark time as unknown. Conversation elapsed time, commit gaps, and wall-clock model latency are different quantities.

---

## Human-turn codes

A human turn can carry more than one code.

| Code | Human function | Typical form in this project |
|---|---|---|
| `H-GOAL` | Introduces or changes the desired outcome | `make the repo`, `I want this public`, `I want a book people can use` |
| `H-DELEGATE` | Hands sequencing authority to the orchestrator | `take the wheel`, `continue`, `now what?` |
| `H-BOUNDARY` | Detects that the current framing/control is wrong | `we don't control memory/context`, `are we rebuilding this?` |
| `H-RESOURCE` | Adds cost/tool/access constraints | `don't overuse Astra; I gotta pay for it` |
| `H-CORRECT` | Rejects or narrows an agent interpretation | `I didn't do any of that`, `that's just because it didn't know the paper was there` |
| `H-COMPREHEND` | Requests translation/recovery of project meaning | `what happened, what did we learn, what changed?` |
| `H-RECEIPT` | Returns local/Astra/API/terminal results | pasted PowerShell, commit SHA, test output, review result |
| `H-SOURCE` | Injects a paper, tool, prior art, or outside review | paper URL, uploaded PDF, outside critic output |
| `H-TASTE` | Applies voice, usefulness, or reader-quality judgment | `too AI-written`, `boring`, `needs a stronger ending` |
| `H-APPROVE` | Accepts a proposed direction without supplying the decomposition | `sounds good`, `let's do it` |
| `H-STOP` | Blocks a path or requests less machinery | `don't do another run`, `we're getting sidetracked` |

`H-DELEGATE` is not equivalent to lack of involvement. In several consequential events, a short delegation follows an earlier human boundary/constraint that substantially defines what the orchestrator is allowed to do.

---

## Orchestrator-action codes

| Code | Agent function | Meaning |
|---|---|---|
| `A-RECONCILE` | Reconstruct current project state | Inspect Git/PR/issues/CI before deciding what is actually pending |
| `A-DECOMPOSE` | Convert a fuzzy goal or concern into bounded next work | Turn `we don't control context` into a calibration experiment |
| `A-ROUTE` | Decide which actor/tool should do which part | Keep reasoning in chat; send local hashes/bulk work to Astra |
| `A-EXECUTE` | Perform permitted work directly | GitHub edits, searches, PR/issue operations, analysis |
| `A-FORMALIZE` | Convert interaction into durable protocol/state | DEC/REV/EXP records, acceptance criteria, handoffs |
| `A-ADJUDICATE` | Decide what an observation changes | Accept/revise/reject criticism or experiment result |
| `A-SUMMARIZE` | Translate formal state back into human-facing meaning | Plain-English recap of what happened/learned/changed |
| `A-GATE` | Stop work at a validity/CI/human/local boundary | `do not run another call`, `wait for exact-head CI` |
| `A-RECOVER` | Repair after failure/stale state/handoff | Resume from Git, preserve failed run, correct state |
| `A-PUBLISH` | Change reader-facing repo/manuscript surfaces | README/manuscript/reference changes |

---

## Worker / execution codes

| Code | Worker role |
|---|---|
| `W-ASTRA` | Local/private/bulk implementation or execution through Astra/Codex |
| `W-API` | Controlled model call through the API harness |
| `W-UI` | ChatGPT UI reviewer/product observation |
| `W-DR` | Deep Research discovery/research run |
| `W-HUMAN` | Human executes command, reads artifact, or supplies judgment |

A worker executing an instruction is not automatically the actor who **designed** the task or **adjudicated** the result.

---

## Durable-consequence codes

| Code | Durable consequence |
|---|---|
| `D-NONE` | Conversational understanding only |
| `D-REPO` | Repo/README/structure change |
| `D-CLAIM` | Canonical claim wording/evidence/status change |
| `D-DECISION` | Decision/policy change |
| `D-EXPERIMENT` | Experimental protocol/result/adjudication change |
| `D-TOOLING` | Script/test/CI/harness change |
| `D-RESEARCH` | Source/evidence intake or research agenda change |
| `D-MANUSCRIPT` | Manuscript structure/prose/review change |
| `D-HANDOFF` | Operating context or successor-session state change |

---

## Task-decomposition attribution

For each consequential event, record four separate questions instead of assigning one vague `owner`:

1. **Who detected or introduced the problem?**
2. **Who decomposed it into executable subproblems?**
3. **Who executed each bounded subproblem?**
4. **Who decided what the result meant / whether to continue?**

Candidate values are `human`, `orchestrator`, `local worker`, `external reviewer`, or `joint`.

This is the core analysis needed to avoid both false stories:

> `the human designed everything and AI merely executed it`

and

> `the AI autonomously did the project while the human merely clicked buttons`.

---

## Causal-attribution confidence

### `high`

The human concern/directive, orchestrator response/action, and durable receipt all identify the same work, and Git/experiment history supports the sequence.

### `medium`

The interaction and repository event align strongly, but the ADAM 1 export ordering or missing timestamps prevent a clean one-to-one sequence.

### `low`

The relationship is plausible from theme or timing but not sufficiently grounded to narrate as a causal scene.

Only `high` and carefully qualified `medium` events should become manuscript scenes.

---

## What this coding can and cannot show

It **can** show, for this project:

- where a research/method/tooling branch originated;
- how high-level human concerns were converted into formal work;
- when the orchestrator did substantial decomposition before the human saw a response;
- when local workers executed an orchestrator-designed task;
- when human correction materially changed the interpretation or manuscript;
- how Git made work resumable across chat instances.

It **cannot** establish:

- that this division of labor is optimal;
- that a short human prompt caused all downstream work in a strong causal sense;
- exact focused human/model work time without prospective measurement;
- general human-AI task-allocation effects beyond this case;
- epistemic independence merely because different tools/models participated.

The useful target is a defensible reconstruction of **what happened here**.