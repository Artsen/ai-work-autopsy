# Orchestrator Loop Autopsy

## Purpose

Reconstruct how the project was actually operated from the two exported ChatGPT orchestrator sessions, rather than inferring the operating process from the formal repository artifacts that those sessions eventually produced.

This is a **case-process audit**, not empirical evidence about AI-assisted work in general.

Source material reviewed outside the repository:

- `ai-work-autopsy - [ADAM] Original Chat Session _ Orchestrator #0001.md`
- `ai-work-autopsy - [ADAM 2] Branch of Original Chat Session _ Orchestrator #0002.md`

The raw exports are not committed by default. They contain casual conversation, duplicated/branched export material, terminal output, local paths, and material whose publication value should be decided separately.

## Core correction to manuscript V2

The formal repository makes the project look as though the human producer executed a predesigned research protocol.

The chat logs show a different operating reality:

> The human mostly operated a conversation. The orchestrator progressively externalized that conversation into a research system.

The repository's briefs, evidence records, decisions, reviews, experiments, kill criteria, frozen packets, CI rules, and handoffs are therefore often **products of the conversational control loop**, not a protocol the human manually followed step by step.

That difference is narratively and methodologically important.

## Recurrent interaction loop

The dominant pattern across both exports is:

```text
human intent / question / anomaly / constraint
        ↓
orchestrator interprets the local decision problem
        ↓
orchestrator checks durable project state when needed
        ↓
orchestrator either acts directly OR emits a bounded local task
        ↓
human executes only the local/manual step and returns raw result
        ↓
orchestrator interprets the result against the frozen question
        ↓
repository / decision / experiment / next plan changes
        ↓
human challenges, redirects, asks for explanation, or says continue
        ↺
```

The useful unit is therefore not `prompt -> answer`. It is closer to:

`human steering -> orchestrator decomposition -> tool/model execution -> durable state update -> human steering`.

## Human input -> orchestrator action mapping

### 1. Open-ended continuation

Human pattern:

- `great, now what`
- `please continue`
- `take the wheel`
- `so now what?`

Observed orchestrator behavior:

- inspect current GitHub/CI/branch state rather than asking the human to restate it;
- choose the next dependency;
- merge/close completed work when earned;
- open the next issue/branch/decision;
- stop before local-only execution becomes necessary;
- return one bounded action to the human only when required.

This is not merely question answering. The model is functioning as a stateful project controller over an external durable workspace.

### 2. Human introduces a methodological concern

Examples from the exports include the human noticing that:

- copy/pasted ChatGPT reviews do not tightly control memory/system context and proposing API calls instead;
- a prior-art check might be needed before building more infrastructure;
- Astra should be used only when local/private execution actually justifies its cost;
- the public repository should eventually show readers how the work was made;
- a failing CI pattern might be one repeated defect rather than many new defects.

Observed orchestrator behavior:

- turn the concern into a formal experiment, decision, issue, or operating rule;
- narrow the concern into falsifiable or mechanically testable conditions;
- design the minimum next probe rather than immediately generalizing;
- preserve failures and invalid runs rather than silently replacing them.

This is strong evidence that task decomposition was **joint**. Several major branches of the work originate in human observations; the orchestrator formalizes and operationalizes them.

### 3. Local execution bridge

Human pattern:

- paste terminal output;
- paste Astra result;
- report `CI is failing`;
- report that a key works in one terminal but not another runtime;
- run exact commands supplied by the orchestrator.

Observed orchestrator behavior:

- validate whether the result is a valid experimental observation;
- distinguish execution failure from epistemic result;
- avoid rerunning valid inconvenient outcomes;
- diagnose whether the failure belongs to the experiment, harness, environment, schema, or methodology;
- update the project only after interpreting that boundary.

The human often does not need to understand every internal implementation detail before executing the step. The orchestrator translates project intent into bounded local instructions.

### 4. Human comprehension checkpoint

Human pattern:

- `dumb it down`
- ask what happened, what changed, what remains, and what comes next;
- challenge whether a process branch is becoming a side track;
- question whether an incident is really as profound as the formal writeup makes it sound.

Observed orchestrator behavior:

- restate the project in ordinary language;
- collapse implementation detail into conceptual changes;
- sometimes revise the project's own interpretation after the human pushes back.

These turns are not decorative summaries. They act as **governance checks** on whether the formal machinery still corresponds to the producer's actual understanding and intent.

## What the orchestrator appears to be doing

Across the sessions the orchestrator repeatedly performs six functions.

### A. State reconciliation

The clearest example is the second-session `Brain Swap`: the new orchestrator explicitly checks Git before trusting the inherited handoff and discovers that the handoff is already stale.

This suggests an emergent hierarchy:

1. durable Git/project state;
2. handoff summary;
3. conversational memory.

The chat is not treated as the canonical project database.

### B. Decision decomposition

The orchestrator routinely turns vague human intent into a smaller next decision, for example:

- do not decide architecture yet; run a read-only mapping dry run;
- do not rerun the scientific experiment; isolate API capability with a diagnostic probe;
- do not migrate 77 source records; test whether the schema fits first;
- do not add a new claim because discovery found a paper; ingest and review evidence first.

The repeated pattern is `question -> bounded test -> result -> adjudication -> next question`.

### C. Tool routing

The orchestrator develops an explicit division of labor:

- GitHub-side reasoning, adjudication, issue/PR management: orchestrator;
- local filesystem/private corpus/hashes/bulk deterministic work: Astra/Codex;
- controlled API observations: local harness when required;
- Deep Research: discovery at selected research boundaries;
- human: local execution bridge, strategic steering, comprehension, editorial judgment.

This routing itself changes over time. The human's complaint about Astra cost produces a stricter rule: Astra becomes `expensive local hands`, not a default second brain.

### D. Epistemic boundary enforcement

The orchestrator repeatedly refuses equivalences such as:

- second model call = independent evidence;
- failed/incomplete run = valid review;
- availability = use;
- source statement = truth;
- CI pass = semantic correctness;
- historical audit = live-state regeneration requirement;
- local improvement = higher-level improvement.

Importantly, several of these rules are learned because the project itself violates them.

### E. Durable externalization

As the conversation grows, decisions are moved into GitHub artifacts:

- issues;
- PRs;
- decision records;
- review records;
- experiments;
- evidence records;
- manifests and frozen packets;
- CI/test rules.

This lets a later model instance recover the project without possessing the entire original conversational context.

### F. Self-correction after human pushback

The human is not just an executor. Repeated examples show the human challenging:

- unnecessary Astra use;
- overcomplicated research branches;
- lack of prior-art checking;
- uncontrolled review context;
- whether the project is still moving toward a book;
- whether the formal explanation actually matches what happened.

Those challenges materially alter the process.

## Candidate task-decomposition model

A useful descriptive model for this project is not `human delegates task to AI`.

It is closer to a layered decomposition:

| Layer | Typical owner | Function |
|---|---|---|
| Direction / taste / stakes | Human | What are we trying to accomplish? What feels wrong? What is worth paying for? What story matters? |
| Operational decomposition | Orchestrator | What is the next bounded decision/test? What depends on what? |
| Durable project state | GitHub / ledger | What has actually been accepted, failed, superseded, merged, or left open? |
| Local mechanical execution | Human + Astra/Codex / CLI | What requires filesystem, credentials, hashes, local scripts, bulk edits, or exact commands? |
| External observation | API reviewer / Deep Research / other model | What new result or critique does the frozen condition produce? |
| Adjudication | Orchestrator + human pressure | What does the observation actually change? |
| Publication judgment | Human + editor/orchestrator | What is meaningful enough to tell readers, and how should it sound? |

This is not a normative framework. It is a reconstruction of the observed project workflow.

## The human is doing more decomposition than the formal record makes visible

A superficial reading of the logs could say the human mostly writes `continue` and pastes outputs while the model does the thinking.

That misses where several high-leverage branches originate.

The human repeatedly supplies:

- **goal constraints**: make the repo public later; preserve the sauce; write a book, not only a research database;
- **resource constraints**: Astra costs money; do not use it casually;
- **method concerns**: uncontrolled ChatGPT memory/context undermines blind/informed review; API control may be better;
- **novelty concerns**: check prior art before rebuilding existing systems;
- **sensemaking pressure**: explain what happened in plain English;
- **editorial skepticism**: do not mythologize ordinary mistakes or pretend formal protocol steps were manually performed;
- **stop pressure**: ask whether a branch is becoming a side track and how much work remains.

The orchestrator then translates those inputs into formal mechanisms.

So the work is not well described as either `human planned everything` or `AI autonomously did everything`.

A better description is:

> The human supplied direction, constraints, anomalies, taste, and periodic challenges. The orchestrator supplied decomposition, sequencing, formalization, state management, and a large share of execution. Specialized tools/models performed bounded work. The repository made the loop resumable.

## Failure modes visible in the interaction itself

The logs also expose weaknesses.

### 1. Orchestrator verbosity can hide the actual next action

Many responses contain a substantial explanation before the one thing the human must do. This increases cognitive burden and encourages `okay, what exactly do I paste?` follow-ups.

### 2. Formalization can outrun lived reality

The repository eventually contains clean protocols that make the process look more intentional than it was. This directly contributed to manuscript V2 inaccurately describing the human as performing formal steps that the orchestrator actually generated/executed.

### 3. Conversation context can become a false state store

The second orchestrator's decision to check Git before trusting the handoff is evidence that conversational handoffs can already be stale at creation/use time.

### 4. Human execution errors are ordinary

Commands get partially pasted, the wrong preflight is rerun, keys are configured in the wrong process, and local environment behavior differs from expectation. The useful system property is not preventing every mistake; it is detecting, classifying, preserving, and recovering from them without corrupting accepted state.

### 5. The orchestrator can overvalue its own machinery

The project repeatedly has to ask whether methodology is creating the defects it later congratulates itself for catching. Cost instrumentation and later manuscript criticism are direct responses to this risk.

## Narrative consequence

The strongest case story is not simply `framework -> test -> framework dies`.

A more faithful spine is:

1. A human starts an ordinary conversation about competent AI-assisted work.
2. The conversation becomes too large and consequential to remain only a conversation.
3. The orchestrator begins externalizing state into GitHub and routing specialized work through tools/models.
4. The resulting machinery becomes inspectable enough to attack the ideas and workflow that created it.
5. The project catches errors in its framework, evidence selection, source state, reviewer assumptions, execution protocol, and methodology itself.
6. New orchestrator instances can resume from durable state even when chat context is incomplete.
7. The final object of study becomes partly the research system that emerged from the human-orchestrator loop.

The original framework's retirement remains important, but it is a **plot event**, not the protagonist.

## Publication boundary

Do not publish raw chats by default.

Potentially useful excerpts should satisfy at least one of these:

- expose a real decision transition;
- show how little human ceremony was required for a complex formal action;
- reveal a failure/recovery boundary;
- demonstrate the orchestrator checking durable state rather than pretending to remember;
- clarify human versus model responsibility;
- materially improve the narrative.

Casual profanity, typos, jokes, and shorthand are not intrinsically publication-worthy; nor should they be sanitized merely to make the process look more prestigious.

## What this audit does not establish

- that this interaction pattern generalizes to other users;
- that the orchestrator was optimal;
- that the human could not have performed the formal work manually;
- that AI autonomously created the project without human steering;
- that the observed workflow improved outcomes relative to a simpler process;
- that chat logs alone provide perfect chronology.

For chronology, repository timestamps/commits/PRs/experiment receipts should remain the durable clock; the chat exports explain intent, delegation, confusion, and interpretation around those events.
