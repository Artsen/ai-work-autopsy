# Cross-ADAM reconciliation — 2026-09-11

Status: derived reconstruction from the currently supplied private exports plus live Git history. Raw transcripts are not committed.

Purpose: consolidate what ADAM 1, ADAM 2, and ADAM 3 jointly establish about how the project actually moved, while preserving uncertainty where export shape and durable Git state disagree.

## Exact private export identities currently inspected

| Session | Bytes | SHA-256 | Strict visible marker parse |
| --- | ---: | --- | --- |
| ADAM 1 fuller export | 646,644 | `078718c874a00606a2684faefb98da14929722991440715931d19069de697724` | 79 human / 79 ADAM |
| ADAM 1 alternate export | 572,104 | `ba56e29ba26871709ddfc5381174d76eaec6ca403a9e8d26fe22ed437645c1b` | structurally irregular; do not use as the simple sequential clock |
| ADAM 2 supplied export | 246,332 | `52a343477ac9935c58350c509310c5d84daabcedf5e1a812dfb09585ec505b2e` | 32 human / 32 ADAM |
| ADAM 3 export | 284,824 | `488de6e911d6271a7f26366f7e7e10133c9eca3982e68057e5596e75c036920` | 36 human / 36 ADAM |

The two supplied ADAM 2 files are exact duplicate bytes. The two supplied ADAM 1 files are not.

## Measurement boundary

These counts come from exact `**You:**` / `**ChatGPT:**` markers in the currently supplied files. They describe the exported visible conversation only.

They do not establish:

- complete provider-side message history;
- exact time spent by either participant;
- causal/intellectual contribution;
- whether session-limit tail messages disappeared before export;
- whether all tool work is represented in visible reply text.

Git commits, PR events, run manifests, and durable artifact timestamps remain the preferred clock for consequential project-state changes.

## ADAM 2 metric discrepancy to preserve, not paper over

`research/audits/ORCHESTRATOR-TURN-METRICS.md` currently says the ADAM 2 export contains 32 complete pairs plus one trailing human turn. The exact currently supplied 246,332-byte export instead contains 32 strict human markers and 32 strict ADAM markers, ending with the prior-art request and ADAM's visible response.

Do not silently rewrite history to force these to agree. The likely explanations include an earlier counting/parser artifact or a different export boundary. Until the earlier derived metric source is reconstructed exactly, manuscript prose should continue using only the already-vetted 32 complete-pair statistic and should not claim an exact unmatched trailing turn.

This is a useful example of the project's own rule: a derived report is not automatically more authoritative than the source artifact it summarizes.

## Cross-session operating pattern

The three exports reinforce the same observed unit of work:

```text
human steering / anomaly / constraint / receipt
        ↓
orchestrator checks current durable state
        ↓
orchestrator decomposes the next bounded problem
        ↓
direct Git/tool work OR bounded local/API/Deep Research task
        ↓
result / failure receipt
        ↓
orchestrator adjudicates what the result changes
        ↓
durable repository state changes or explicitly does not change
        ↓
human accepts, rejects, redirects, or asks what the hell happened
```

This is a descriptive reconstruction of this project, not a normative agent framework.

## What changes across ADAM 1 -> ADAM 2 -> ADAM 3

### ADAM 1 — invention and formalization

The project begins as an ordinary question about what a book based on the human's AI usage would be about. The human immediately attacks the flattering answer and asks whether his own usage might be bad. ADAM 1 does most of the early formalization: research intake, evidence records, claim boundaries, review methodology, experiments, framework autopsy, prior-art pressure, API review control, and the first large research-engine ideas.

The important correction is that these structures are mostly **outputs of the conversation**. The human was not manually following a prewritten research protocol.

### ADAM 2 — state recovery and architecture pressure

ADAM 2 begins from a Brain Swap and immediately demonstrates that the handoff can already be stale relative to Git. The session makes the human/orchestrator/Astra division of labor more explicit and pushes the project from research-ledger methodology into source-state policy, prior-art, autonomous-engine architecture, and durable semantic-state experiments.

This session contains several especially legible sparse steering events (`take the wheel`, `continue`, `now what?`) bracketed by large operational intervals.

### ADAM 3 — manuscript reconstruction and acceptance loop

ADAM 3 begins by inheriting the operational project, but John's V2 read changes the center of gravity. The missing object is no longer another research mechanism; it is the actual story of how the human/orchestrator loop produced the project.

ADAM 3 reconstructs ADAM 1/2 against Git, builds V3/V3.1, and then enters repeated whole-artifact review cycles where rapid manuscript generation/editing is no longer the scarce step. John still has to read/listen at book scale and judge story, boredom, voice, rhythm, historical truth, and whether a change actually repaired the artifact.

## Strongest bounded case insight: production and acceptance separated

Across the manuscript-development lane, the project shows a recurring asymmetry:

- substantial prose and formal artifacts can be produced or revised quickly;
- candidate defects can be surfaced quickly by model review;
- repository checks can quickly establish structural properties;
- **whole-artifact acceptance still requires a slower judgment about whether the thing actually works as a book and matches lived history.**

A safe case-level formulation is:

> The manuscript became cheap to generate and change faster than it became cheap to judge.

This does not establish that humans uniquely possess `taste`, that AI cannot evaluate artifacts, or that this pattern generalizes. It does support a manuscript-level question about whether AI changes the bottleneck from production toward evaluation/acceptance for some artifact-heavy work.

## Human role that survives the transcript reconstruction

The exports do not support either extreme story:

- `John manually designed and executed the formal protocol`; or
- `ADAM autonomously conceived the project while John merely clicked buttons`.

The observed division is closer to:

- **direction / lived truth / stakes / taste / stop pressure:** usually human;
- **formal decomposition / sequencing / Git-state reconciliation / research-method formalization:** usually ADAM;
- **local mechanical work / private corpus / credentials:** human + Astra/Codex when needed;
- **external observation:** Deep Research / controlled model reviewers;
- **adjudication:** usually ADAM subject to human correction and acceptance;
- **publication acceptance:** human plus editorial/orchestrator support.

This is not a contribution percentage. A six-word steering turn can change the branch more than a thousand-word model response, and a long machine receipt can contain little human reasoning.

## Manuscript implications already earned

The successor to V3.1 v3 should be a surgical edit, not another architecture reset.

The transcript lane strengthens these changes already accepted in the author-note lane:

1. keep `Short prompts were not small tasks`, but present counts as interaction shape rather than contribution share;
2. explain the controlled API move in ordinary language before API mechanics;
3. use the orchestrator loop to make task decomposition/ownership concrete;
4. develop production-vs-acceptance as a bounded case observation, not a new universal claim;
5. make the Brain Swap/session-limit failure operationally concrete: preserve consequential state before the conversation cliff;
6. explain machinery by what failure it prevented or exposed, not by architecture pride;
7. correct marginal-cost language and distinguish metered API spend, fixed subscription cost, included scarce model allowance, and badly measured human attention;
8. trust the reader: fewer repeated `this does not prove...` rituals, fewer arrow jokes, fewer tail/snake callbacks;
9. let the ending say what was actually produced: a manuscript, a repository, an unusually inspectable case record, failures, decisions, and receipts — not validation of a universal method.

## What not to do next

- do not run a temperature/reasoning experiment merely because the transcript raises the question;
- do not turn turn length into attribution percentages;
- do not invent a maturity model for the orchestrator loop;
- do not ask for the historical PDF corpus again by default;
- do not overwrite V3.1 v3;
- do not merge PR #70 before the preserved successor receives John's read;
- do not spend fresh heterogeneous-reader budget until the successor incorporates the already-adjudicated author + transcript findings.

## Next durable action

Build a new preserved successor manuscript from `AI-WORK-AUTOPSY-V3.1-READER-DRAFT-v3.md` using the frozen author-note adjudication plus this transcript reconciliation. Then run semantic/support/prose checks on that exact successor and give it to John for one whole-book read before any fresh reader panel.
