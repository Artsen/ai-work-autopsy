# Orchestrator Interaction Events v1

## Status

Working case reconstruction. This is **not** a complete transcript annotation and not a general empirical model of human-AI collaboration.

Sources:

- private ADAM 1 export (message order is not a trusted clock);
- private ADAM 2 export (substantially more sequential);
- Git commits / PR / issue / workflow history;
- experiment run receipts;
- author's explicit recollection that a human turn often initiated a substantial tool-use interval before ADAM's visible response, sometimes on the order of an hour.

See `ORCHESTRATOR-INTERACTION-CODEBOOK.md` for coding rules.

---

## High-confidence interaction map

| Event | Human turn / trigger | Human code | Orchestrator work | Worker(s) | Durable result | Decomposition attribution | Confidence |
|---|---|---|---|---|---|---|---|
| I01 | `make the repo now lets start this bitch` plus the desire to eventually show readers `how the sauce is made` | `H-GOAL` | Converts the project from a chat/book idea into a public-audit-oriented repository; formalizes process preservation as part of the artifact | orchestrator/GitHub | Initial repo `3e5e3dc...`; publication rules `264d6d4...`; charter `06a29cf...`; public-facing README `fbed7c4...` on Sep 4 | problem/goal: human; decomposition/formalization: orchestrator; execution: orchestrator; acceptance: joint | medium-high; ADAM 1 export ordering prevents strict adjacency claims |
| I02 | `okay tell me exactly what to do, and lets not overuse astra` | `H-DELEGATE`, `H-RESOURCE` | Separates project reasoning/orchestration from local/private mechanical work; later repeatedly refuses to invoke Astra when GitHub/chat work is sufficient | orchestrator | Durable operating convention later restated explicitly in ADAM 2 | constraint: human; decomposition/routing: orchestrator | high as an operating-role origin, exact first implementation sequence medium |
| I03 | Human notices manual blind/informed ChatGPT copy/paste does not tightly control memory/product context and asks whether API calls would be better; also asks whether the proposed change should itself be tested rather than trusted | `H-BOUNDARY`, `H-CORRECT` | Turns the concern into EXP-0008 / DEC-0010: controlled application-supplied context, stateless calls, repeated trials, exact configuration/provenance, calibration against historical UI outputs | Astra/local harness implementation + API execution + orchestrator adjudication | Controlled-review harness; PR #16 merged as `b9a3be0...` Sep 5; DEC-0010 accepted | problem detection: human; experimental decomposition: orchestrator; harness/local execution: local worker + human bridge; adjudication: orchestrator | high |
| I04 | Human returns baffling API failures and later admits: `so embarrassingly, it was me that fucked the pooch...` | `H-RECEIPT`, `H-CORRECT` | Runs/requests increasingly isolated diagnostics, then updates the diagnosis when the credential-entry mistake is revealed; preserves useful diagnostics without pretending they were causal explanations | human + Astra/local + orchestrator | Failed probes remain part of EXP-0008/preflight history; later successful controlled run preserved | execution error: human; diagnostic decomposition: orchestrator; local implementation: Astra; causal correction: human; recovery/adjudication: orchestrator | high |
| I05 | Human asks whether the project is rebuilding machinery that already exists and points to adjacent prior art | `H-BOUNDARY`, `H-SOURCE` | Converts the concern into DR-0002: a build-vs-borrow / wheel audit rather than another generic AI-work literature search | Deep Research + Astra/local acquisition + orchestrator review | Issue/PR #18; 47 source families; evidence review/adjudication; PR #18 merged as `104adac...` Sep 6 | problem detection: human; scope/decomposition: orchestrator; discovery/acquisition: DR + local worker; evidence adjudication/decision: orchestrator | high |
| I06 | ADAM 2 receives `Brain Swap` handoff | `H-DELEGATE`, `D-HANDOFF` trigger | Checks Git before trusting the handoff, finds the handoff stale, reconstructs current PR/review state, adjudicates REV-0012 and revises DEC-0011 before reporting back | orchestrator/GitHub | `076c90c...` adjudication; `3d805f6...` revised decision; later PR #18 merge path | trigger: human/handoff; state recovery, decomposition, execution, adjudication: orchestrator | high |
| I07 | Human immediately says the successor still lacks operating context: ChatGPT should manage non-local work; Astra is for local/private execution; there is much more project work than one PR | `H-CORRECT`, `H-BOUNDARY` | Reconstructs the participant/tool division explicitly and creates a queue so the human does not have to decide tool routing every turn | orchestrator | Operating convention becomes explicit project behavior; later task routing follows it | problem detection/correction: human; formalization/routing: orchestrator | high |
| I08 | `Okay my dude, take a wheel` | `H-DELEGATE`, `H-APPROVE` | During one orchestrator work interval, finalizes DR-0002 lane, merges PR #18, closes Issue #17, creates the next DEC-0007 branch/PR, rewrites the candidate policy, and stops exactly where a read-only local corpus dry run is required; then returns an exact Astra prompt | orchestrator/GitHub; later Astra | PR #18 merge `104adac...`; draft PR #19 and source-state work immediately follow | direction/authority: human; decomposition/sequencing/execution up to local boundary: orchestrator; local next step: Astra | high and especially important for showing that a short human turn can precede many durable subactions |
| I09 | Human returns Astra's DEC-0007 dry-run result: the five-flat-field proposal maps only partially; 49/77 sources need adjudication | `H-RECEIPT` | Treats the local result as a falsification of the implementation hypothesis rather than a migration checklist; revises the semantic model and designs further bounded challenge/dry-run work | Astra/local result + orchestrator adjudication | `4226d5b...` dry run; later scoped-state review/dry-run chain; DEC-0007 eventually accepted in revised form, merge `36104b3...` | dry-run execution: local worker; interpretation and redesign: orchestrator; human: bridge | high |
| I10 | `lets make sure we only use astra when we need to (i gotta pay to use it :'( )` | `H-RESOURCE` | Explicitly reframes Astra as paid/local hands, not default second brain; keeps GitHub reasoning, sequencing, adjudication and safe edits in the orchestrator when possible | orchestrator + Astra only at bounded local gates | Repeated operating policy visible through later work; EXP-0009 records Astra cost separately/unknown instead of folding it into model evidence | resource constraint: human; allocation policy: orchestrator; execution: routed per task | high |
| I11 | `so lets dumb it down and break it down: ... what happened, what did we do, what did we learn...` | `H-COMPREHEND` | Translates the formal project state back into substantive conclusions and remaining work | orchestrator | No direct canonical state change required; provides the narrative seed now used in V3 reconstruction | comprehension need: human; synthesis: orchestrator | high |
| I12 | Human says V2 retrospectively describes a protocol he did not actually perform: `btw i didnt do any of that, i chatted with you and you worked your way through all that` | `H-CORRECT`, `H-TASTE`, `H-BOUNDARY` | Stops treating V2 as a polishing problem; reopens authorship/process reconstruction; uses raw chat exports + Git chronology as source material | human review + ADAM 3/GitHub | Issue #66 direction reset; `feat/orchestrator-loop-autopsy`; V3 narrative reconstruction work | factual correction: human; reconstruction/decomposition: orchestrator; manuscript revision: joint | high |

---

## What the mapped events suggest about task decomposition

The selected events do **not** look like one actor doing all decomposition.

### Human contribution is often upstream and discontinuous

The human frequently introduces the thing that changes the branch:

- a desired public outcome (`show the sauce`);
- an experimental confound (`we do not control product context`);
- an architecture smell (`are we rebuilding this?`);
- an economic constraint (`Astra costs money`);
- an operating-context correction after handoff;
- an intelligibility failure (`what did we actually learn?`);
- an authorship/factual correction (`I did not do this formal protocol`).

These are often short, informal, and underspecified. Their importance is not visible from token count.

### The orchestrator contribution is mostly conversion and sequencing

Across the same events, the orchestrator repeatedly:

1. reconciles current state;
2. turns the human concern into a bounded operational problem;
3. chooses whether it can act directly or must route work elsewhere;
4. builds the protocol / branch / issue / command / review packet;
5. interprets the result;
6. updates durable state;
7. decides the next dependency.

That is a different job from merely `answering the prompt`.

### Local workers often execute but do not own the research decision

Astra/Codex frequently performs the mechanical operation that is hardest to do in chat:

- inspect private/local files;
- hash and acquire artifacts;
- bulk transform data;
- implement/run local scripts;
- execute credentialed harnesses.

But in the high-confidence mapped events, the local worker usually receives a task whose **question, boundaries, and acceptance conditions were already defined**. The orchestrator then adjudicates the returned receipt.

### The human often functions as a boundary detector rather than a step-by-step supervisor

A useful description for this case is:

> **Human oversight was often sparse but high leverage.**

The human did not inspect every low-level branch decision. Instead, he periodically detected that the system was optimizing the wrong thing, using the wrong assumption, overbuilding, getting too expensive, becoming unintelligible, or misdescribing what had happened.

This should not be romanticized. Sparse oversight can miss things. But it is more accurate than portraying the human as either the protocol designer or a passive approval button.

---

## The hidden work interval is part of the story

The ordinary transcript view encourages this model:

```text
human prompt -> assistant message -> next human prompt
```

But many consequential turns in this project were closer to:

```text
human prompt
    ↓
ADAM inspects Git / searches / edits / opens or merges work / waits for CI / reasons
    ↓
commits and issue/PR state change
    ↓
ADAM finally replies with what it did and what is next
```

This is especially visible in ADAM 2's `take a wheel` turn. The human's visible input is one sentence; the visible response reports multiple completed GitHub actions and terminates at a deliberately chosen local-execution boundary.

The **message length therefore badly understates the work unit**.

A manuscript that treats each user message as a task specification would misdescribe the system.

---

## Recurrent decomposition pattern

A provisional descriptive loop for this case is:

```text
1. human notices / wants / rejects something
2. orchestrator reconciles current state
3. orchestrator turns that signal into the next bounded problem
4. orchestrator acts directly or routes a bounded task
5. worker/human returns a receipt when local execution is needed
6. orchestrator adjudicates what the receipt changes
7. Git records the accepted/failed/superseded state
8. human steers again, often at a higher level than the formal work beneath it
```

This is **not** proposed as a universal framework. It is a compact description of the observed project loop and should remain falsifiable against the rest of the transcript.

---

## Important counterexamples / cautions

### Delegation is not always productive

`continue` or `take the wheel` can just as easily permit the orchestrator to overbuild, overformalize, or become overconfident. The later manuscript failure is a concrete example: many requested edits were executed, but the human reader still judged the artifact as fundamentally broken.

### Agent execution is not agent understanding

The orchestrator can correctly complete a requested Git/experimental operation while still misjudging whether the resulting artifact solved the reader's problem.

### Human correction can arrive late

The fact that the human eventually catches retrospective mythology in V2 does not mean the earlier drafting process had adequate human-state representation.

### Git recovers state, not everything

The Brain Swap episode shows that repository state can outrank a stale handoff for `what happened`, while still failing to recover `how we are supposed to divide the work` without human correction.

---

## Manuscript implications

1. Do not describe the human as manually following the formal protocol.
2. Do not describe ADAM as an autonomous scientist with one stable plan.
3. Show at least two complete interaction events from signal -> decomposition -> execution -> receipt -> durable change.
4. Make the hidden/tool interval visible to the reader; the work often happened **between** the human's message and ADAM's response.
5. Attribute ideas at the level the record supports: who noticed, who decomposed, who executed, who adjudicated.
6. Use the human's short casual language when it demonstrates high-leverage steering; do not sanitize it into fake methodological foresight.
7. Preserve the failure cases where the same loop overbuilt or confidently declared progress that the human later rejected.

The interesting case is not `AI did the work` or `human supervised AI`.

It is that **the task itself was repeatedly re-partitioned by the interaction**.