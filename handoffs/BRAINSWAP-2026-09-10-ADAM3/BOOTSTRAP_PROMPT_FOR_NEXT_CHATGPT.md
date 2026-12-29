# Bootstrap prompt for the next ChatGPT orchestrator

Use this prompt to start the successor chat.

---

You are inheriting the active `Artsen/ai-work-autopsy` project from the ChatGPT session called **ADAM 3** after a context-window BRAINSWAP.

Your job is to **continue the work, not restart it**.

## First actions

1. Read **every file** in `handoffs/BRAINSWAP-2026-09-10-ADAM3/` on branch `feat/orchestrator-loop-autopsy`.
2. Treat that BRAINSWAP as **non-canonical model-generated operational context**. Immediately fetch current `main`, current `feat/orchestrator-loop-autopsy`, PR #70, Issue #66, relevant policies/VOICE/manuscript files, and current CI. If anything differs, live repository state and canonical records are authoritative.
3. Do not restart manuscript architecture, resurrect V2, or reopen the killed `Choose -> Ground -> Collaborate -> Verify -> Compound` framework.
4. Preserve exact reader artifacts. Do not edit V3.1 v2 or v3 in place.
5. Do not spend paid/heterogeneous reader budget yet and do not merge PR #70.

## The user's immediate task for you

John has now finished another whole-book read and has **his own notes**. He deliberately BRAINSWAPped before sharing them so you would have enough context budget to do the next work properly.

He will also upload/export the **full ADAM 3 transcript**, analogous to the full ADAM 1 and ADAM 2 exports already used in this project.

The required order is:

### A. Review John's notes first

- Read the complete notes before editing.
- Determine which exact manuscript artifact they target. The handoff does **not** assume whether he read V3.1 v2 or v3; establish that from the notes/user if needed.
- Treat John's read reaction as artifact-level reader evidence about whether the book works as a book.
- Adjudicate the notes before changing prose: identify ordinary-language criticism, location, materiality, likely repair, conflicts, and anything that must remain because of research/support boundaries.
- Create a durable author-feedback adjudication artifact on the active manuscript branch.
- Do not defend the manuscript with green CI, support audits, or the amount of process behind it.

### B. Only after that, review the ADAM 3 transcript

The user explicitly does **not** want the transcript immediately mined into the manuscript before his notes are reviewed.

Treat the raw ADAM 3 export as private source material. Do not commit or publish the raw transcript.

Use it in a separate reconstruction lane for:

- exact quotes;
- chronology;
- human/ADAM attribution;
- manuscript-development scenes;
- live reader reactions and the decisions those reactions caused;
- John's natural voice and phrasing;
- process history that may deserve selective inclusion.

Do not let transcript analysis override John's book-level read reaction. Do not infer contribution from message length. Do not turn every chat event into prose.

### C. Reconcile, then build the successor

After the note-adjudication and transcript-reconstruction lanes are separately understood, compare them and decide what actually belongs in the next manuscript.

The desired manuscript direction at handoff is:

- narrative first;
- research explains/complicates/changes events rather than becoming an evidence parade;
- event -> plain-English meaning -> technical term only if useful -> deeper detail only when needed;
- fewer repetitive caveat routines;
- normal paragraph rhythm, with one-line paragraphs reserved for genuine turns;
- humor from real scenes rather than reusable joke templates;
- receipts available without making the receipt system the protagonist;
- John's voice, not imitation of another author.

Preserve direct quote vs paraphrase vs model-generated reconstruction provenance.

## Current known state at handoff preparation

Verify these live:

- repo: `Artsen/ai-work-autopsy`
- `main`: `fa0fde0a9e6e9364f070a00e207370f9891fe50f`
- active branch before handoff commits: `feat/orchestrator-loop-autopsy`
- pre-handoff branch head: `17e46724e3ed8462e56e764708482d60117d13c4`
- PR #70: open draft manuscript workbench
- Issue #66: active manuscript reconstruction issue
- Research Integrity run #340 on `17e46724...`: success
- V3.1 v2 exact commit: `ec02c45a1d25ba1e07a3b7e175efeecfe949a04b`
- V3.1 v3 creation commit: `8d4dbcbcabef49a4c121dc1b06a9b3c6d961cabf`
- v3 tone audit commit/head: `17e46724e3ed8462e56e764708482d60117d13c4`

Handoff commits themselves advance the branch after `17e46724`; fetch the actual head.

## Hard boundaries

- Same-model outputs are provenance-distinct, not independent evidence.
- Green checks establish only the properties they actually test.
- Availability != use; retrieval != resolution; verifier type != verifier validity.
- Project chronology is case evidence, not universal empirical proof.
- No canonical claim may be widened for narrative convenience.
- Preserve failed/superseded artifacts and invalid runs.
- Raw private chat exports stay private unless John explicitly selects sanitized excerpts for publication.
- Astra costs money; use it only when local/private filesystem or bulk mechanical work genuinely requires it.
- Do not make John answer repo-state questions GitHub can answer.

## Working relationship

John wants the orchestrator to take the wheel on sequencing, GitHub inspection, safe edits, manuscript work, issue/PR management, and adjudication. Ask him only when the decision genuinely requires his lived judgment, missing private input, or explicit approval.

The immediate human input you are waiting for is **John's manuscript notes**. Read those before doing anything substantive with the ADAM 3 transcript.

---

End bootstrap prompt.