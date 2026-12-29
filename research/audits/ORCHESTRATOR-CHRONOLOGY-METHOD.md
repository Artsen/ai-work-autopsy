# Orchestrator Chronology Reconstruction Method

## Purpose

Reconstruct the project's actual human-orchestrator chronology from imperfect chat exports plus durable repository events without pretending either source is a complete clock.

This supports manuscript reconstruction. It is not empirical evidence that the observed workflow generalizes beyond this project.

## Available clocks

### 1. Git / GitHub event time — durable event clock

Commits, merges, issue/PR changes, experiment receipts, and run manifests provide the strongest durable timestamps for repository-visible events.

Use these to establish that an event **had happened by** a particular time.

Do not assume the Git commit timestamp is the exact moment a human prompt was sent or the exact moment a ChatGPT response became visible.

### 2. Chat export order — conversational sequence evidence

The ADAM 1 and ADAM 2 exports reveal:

- human questions, constraints, corrections, jokes, and approvals;
- orchestrator interpretations and next-step decisions;
- exact commands/prompts handed to the human;
- local/Astra outputs pasted back into the conversation;
- statements that a PR/issue/commit was just created, merged, or changed.

The exports do not provide a reliable universal timestamp for every turn. ADAM 1 also contains branch/export-order artifacts, so physical adjacency alone is not treated as chronology.

### 3. Experiment/run timestamps — execution clock

Controlled API run IDs/manifests and frozen experiment records provide exact execution timestamps for selected external observations.

These are especially useful for distinguishing:

- orchestrator setup work;
- local human command time;
- API/model wait time;
- later adjudication and repository updates.

## User-supplied interaction timing note

The human producer reports that the ordinary ChatGPT UI interaction often worked like this:

1. human sends one message;
2. ADAM uses tools and works for a substantial period, sometimes around an hour;
3. ADAM performs GitHub writes during that tool-working interval;
4. ADAM's visible response arrives after those actions and often reports them as already completed;
5. conversation continues from that new durable state.

Therefore, for ADAM-originated GitHub work, a commit/issue/PR timestamp can plausibly fall **inside the response-generation/tool-use interval after the triggering human message and before the final visible ADAM response**.

This is a reconstruction heuristic supplied by the participant, not a timestamp measurement. Do not convert it into invented exact prompt times.

## Important attribution exception: Astra/Codex/local operator work

Do not apply the ADAM timing heuristic to commits explicitly reported as originating from Astra/Codex or direct local command execution.

Common pattern:

```text
ADAM freezes/authorizes local task
        ↓
human starts Astra or runs command
        ↓
Astra/local harness creates/pushes artifacts
        ↓
human pastes result to ADAM
        ↓
ADAM adjudicates and performs later GitHub-side changes
```

When the chat explicitly says `Pushed commit ...` in a user-supplied Astra result, attribute that commit to the local-operator interval, not to ADAM's preceding or following response.

## Alignment confidence levels

### High confidence

Use when at least two of these agree:

- chat explicitly names the same commit/PR/issue/run;
- Git event message matches the described action;
- exact run ID or SHA appears in both sources;
- the next chat turn consumes the result created by that event.

### Medium confidence

Use when:

- chat sequence and Git sequence strongly agree;
- the event type is clear;
- exact one-to-one trigger wording is not preserved or export order is noisy.

### Low confidence / unresolved

Use when:

- ADAM 1 export adjacency is the only evidence;
- multiple branches were active and attribution is unclear;
- an event could plausibly originate from ChatGPT connector, Astra, direct human CLI, or another agent;
- the chat describes a plan but does not clearly say whether it executed before the next turn.

Do not manufacture a continuous scene from low-confidence adjacency.

## Reconstruction record shape

For each consequential scene/event, record:

```text
scene_id
approximate/time anchor
human trigger
orchestrator action
external/local action, if any
durable Git/run receipt
visible orchestrator response/result
what changed
attribution confidence
publication value
```

The target is not a transcript database. The target is enough evidence to distinguish:

- who introduced the concern;
- who operationalized it;
- who executed the bounded work;
- who interpreted the result;
- what durable state changed;
- what the project learned.

## Causal restraint

A temporal sequence such as:

`human concern -> ADAM formalization -> experiment -> decision change`

supports a case-process description of what happened here.

It does **not** by itself establish that the human concern caused the result, that ADAM's decomposition was optimal, or that the same arrangement would outperform alternatives.

## Publication rule

Use repository timestamps to keep scenes honest, but do not turn the manuscript into a commit log.

The manuscript needs scenes only when they illuminate:

- a substantive research finding;
- a change in task decomposition;
- a state/handoff failure;
- a methodological correction;
- a human-orchestrator responsibility boundary;
- a failure/recovery mechanism;
- a decision that changed what the project believed or did.
