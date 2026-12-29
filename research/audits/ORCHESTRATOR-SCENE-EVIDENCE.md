# Orchestrator Scene Evidence

## Purpose

Turn the candidate manuscript scenes into an evidence table: exact private-chat trigger where safely useful, durable Git/run anchor, actor attribution, and the bounded claim the scene is allowed to carry.

The source chat exports remain private reconstruction material. Quoting a short line here does **not** automatically authorize publication of the surrounding conversation.

## Scene A — The human notices the reviewer-context problem

### Private chat trigger — ADAM 1

Human:

> `wehave been copy and pasting into chatgpt which is great, but with informed runs we dont really have control over the memory context or system message and stuff it is given, if we want to better control the system should we just write python scripts to call these responses via the api ... but before we should probably like not just trust it but use our system, no?`

### ADAM response/action

ADAM agrees that API execution is a better instrument **for control**, not because API reviewers are automatically more independent or truthful. It formalizes the concern rather than immediately replacing the workflow.

### Durable consequence

EXP-0008 / DEC-0010 develops into the controlled reviewer harness and is later merged in PR #16.

Final merge anchor:

- `b9a3be0c479b42ab0ca18c9800fb449d536dd91c` — merge controlled API reviewer harness — 2026-09-05 22:47 ET

### Attribution

- concern / experimental-confound detection: **human**
- decomposition / protocol / harness design: **ADAM**
- local implementation/testing where explicitly assigned: **Astra/Codex + human bridge**
- interpretation/adjudication: **ADAM + human challenge**

### Allowed manuscript lesson

A short human observation can change the experimental design even when the human does not implement the resulting instrument.

Do not turn this into `the human designed EXP-0008` or `the AI independently discovered the confound`.

---

## Scene B — The API-key failure

### Private chat trigger — ADAM 1

After an expanding diagnostic chain, the human reports:

> `so embarrassingly, it was me that fucked the pooch, i couldnt paste my api key with ctrl+v so i tried right click instead lol`

### ADAM response/action

ADAM revises the causal diagnosis, distinguishes the actual operator error from useful-but-noncausal hardening discovered during debugging, and preserves the failed diagnostic trail.

### Durable consequence

The harness work continues and eventually lands. The failed probes remain part of project history rather than being rewritten as though the correct cause had been known from the beginning.

### Attribution

- execution error: **human**
- over-elaborate diagnostic hypotheses: **ADAM + local tooling**
- causal correction: **human report + ADAM update**

### Allowed manuscript lesson

The system did not succeed by preventing mundane mistakes. It succeeded when the mistake could be discovered, classified, recovered from, and separated from unrelated useful changes.

This is comedy and failure/recovery evidence. It is not evidence that the methodology has positive net ROI.

---

## Scene C — Public repo as part of the product

### Private chat trigger — ADAM 1

Human:

> `i want to eventually make this repo public after the book is out there, it will work as a way to show the user exactly how the sauce is made ... i want the commits and everything to be like info the user can sift though ... the exact playbook, i think this will be the thing that makes it stand out way more`

### ADAM response/action

ADAM turns that publication goal into architectural constraints: assume committed bytes may become public; distinguish public/public-after-redaction/reference-only/never-commit material; treat Git history and failures as part of the exhibit; preserve research process as a first-class deliverable.

### Durable consequence

Publication-safe source handling, provenance preservation, explicit failures, and commit-history discipline become recurring project concerns.

### Attribution

- end-product/product-positioning insight: **human**
- policy decomposition and repo implications: **ADAM**

### Allowed manuscript lesson

Publication goals can alter research infrastructure before publication. The repository was not merely storage; it became both workshop and prospective exhibit because the human explicitly wanted readers to inspect how the conclusions changed.

---

## Scene D — Brain Swap

### Private chat trigger — ADAM 2

ADAM 2 opens:

> `Brain swapped. I checked Git before trusting the handoff, and the handoff was already slightly stale.`

It identifies `c9cb894...` as newer than the inherited handoff, then during the same visible work interval reports creating:

- `076c90c...` — REV-0012 adjudication;
- `3d805f6...` — revised/accepted DEC-0011.

### Durable anchors

- `c9cb894` — preserved controlled review results — 2026-09-06 11:21 ET
- `076c90c` — adjudication — 11:33 ET
- `3d805f6` — revised/accepted DEC-0011 — 11:37 ET

### Human follow-up

The human says the successor still lacks part of the practical operating context: the division between ChatGPT orchestration, Astra/local work, and the many remaining project branches.

### Attribution

- durable state recovery: **ADAM 2 reading Git**
- practical role/context recovery: **human correction**
- new Git writes during response interval: **ADAM 2**

### Allowed manuscript lesson

Durable project state and operating context are different state problems. Git repaired a stale project-state handoff; the human still had to repair how the participants were supposed to work together.

---

## Scene E — `take the wheel`

### Private chat trigger — ADAM 2

Human:

> `Okay my dude, take a wheel`

### ADAM visible response

The next visible response reports that it:

- merged PR #18;
- closed Issue #17;
- created/opened the next DEC-0007 work;
- stopped at the boundary where a corpus-scale local dry run required Astra.

### Durable anchors

ADAM interval:

- `104adac` — merge PR #18 — 2026-09-06 12:31 ET
- `ef51b48` — revise DEC-0007 after DR-0002 pressure — 12:32 ET

Local/Astra interval after ADAM emits bounded task:

- `4226d5b` — read-only DEC-0007 migration dry run — 12:57 ET

ADAM follow-up after human pastes the Astra receipt:

- `3ed4ca5` — revise DEC-0007 after dry run — 13:05 ET
- REV-0013 setup commits — 13:06–13:07 ET

### Attribution

This is the clearest current example of distributed decomposition:

```text
human delegates sequencing
ADAM selects/decomposes next dependency
Astra performs local corpus-scale mechanics
human returns raw receipt
ADAM interprets failure and redesigns policy
```

### Allowed manuscript lesson

`take the wheel` did not mean `make every decision without me`. It transferred local sequencing/decomposition while the human retained resource constraints, correction rights, and stop/continue authority.

---

## Scene F — Cost changes tool routing

### Private chat trigger — ADAM 2

Human:

> `lets make sure we only use astra when we need to (i gotta pay to use it :'( )`

### ADAM response/action

ADAM explicitly reframes Astra as:

> `the expensive local hands, not a second brain`

and keeps GitHub-side reasoning, adjudication, sequencing, and safe edits in the orchestrator unless local/private capabilities are actually required.

### Durable consequence

Later tasks repeatedly say `No Astra` when GitHub/API work can be handled more cheaply, and Astra calls are bounded to local/private/mechanical jobs.

### Attribution

- resource/cost boundary: **human**
- routing policy: **ADAM**

### Allowed manuscript lesson

Allocation is not a prestige ranking. Cost, locality, credentials, data access, and task mechanics all change who/what should do a step.

---

## Scene G — `What did we actually learn?`

### Private chat trigger — ADAM 2

Human:

> `so lets dumb it down and break it down:`
>
> `in the last little while what has happened, what did we do, what did we learn, what did we change, what is left, and what is next`

### Project state by then

The question comes after the major EXP-0009 cycle and around the transition into reader-facing synthesis. By the evening of September 6, the project has:

- retired the five-verb framework;
- run the framework-blind selection stress test;
- completed the omitted-evidence intake;
- reached seven canonical claim boundaries;
- accumulated more than one hundred evidence records;
- built substantial provenance/review/integrity machinery.

### ADAM response/action

ADAM translates the formal state into plain English: what happened, what research actually established, which ideas died, which conclusions survived, and what work remained.

### Allowed manuscript lesson

Inspectability is not intelligibility. The repository could preserve the work and still fail to make its meaning obvious to the human steering it.

### Manuscript use

**Strong cold-open candidate.** It gives the revised manuscript a concrete job: answer the question that the project's own producer had to ask after the machinery became too large to summarize casually.

---

## Scene H — The manuscript becomes another failed repair

### Trigger

Earlier reader/editing passes identify repeated structural prose defects. Later drafts contain many requested edits, and ADAM reports strong progress. The human's V2 read then says the narrative still does not reflect the lived process, the method is not reproducible from a human perspective, the ending does not resolve, and the prose retains AI-written habits.

### Durable consequence

V2 is preserved as a failed narrative experiment; the raw orchestrator exports become reconstruction material; V3 is rebuilt around the actual human-orchestrator loop.

### Allowed manuscript lesson

> Detecting a defect and verifying that the repair worked are separate jobs.

A review can be correct; an edit can respond to it; and the next artifact can still fail the same reader-facing test.

---

# Cross-scene pattern

The scenes repeatedly instantiate a similar **case pattern**, without proving it is a universal framework:

```text
human notices / wants / constrains something
        ↓
ADAM operationalizes it
        ↓
Git/tool/local worker produces an observable state change
        ↓
human or external result returns pressure
        ↓
ADAM adjudicates and updates durable state
        ↓
human decides whether the result still makes sense / matters
```

The key asymmetry is that short human turns can produce very large downstream work packages. Word count is therefore a poor proxy for contribution to task decomposition.
