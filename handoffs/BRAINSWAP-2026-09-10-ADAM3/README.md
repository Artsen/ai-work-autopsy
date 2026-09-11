# BRAINSWAP — ADAM 3 -> next orchestrator

Date: **2026-09-10 (local)**  
Repository: `Artsen/ai-work-autopsy`

This directory is a **non-canonical operational handoff**. It exists to help a fresh ChatGPT session continue without reconstructing ADAM 3 from scratch. Current repository state, manuscript artifacts, policies, schemas, issue/PR state, and later commits outrank anything in this handoff.

## Why the handoff is happening now

John has completed another whole-book read and has substantive notes ready to give the next orchestrator. He is intentionally BRAINSWAPping **before** giving those notes because he expects the resulting work to be substantial and does not want ADAM 3 to run out of context mid-edit.

John also plans to export the **full ADAM 3 chat transcript** and upload it to the next chat, just as he previously supplied the full ADAM 1 and ADAM 2 exports.

The sequencing is deliberate:

1. **Review John's manuscript-read notes first.**
2. Establish which exact reader artifact those notes target; do not silently assume if the notes do not make it clear.
3. Adjudicate the notes as whole-book author feedback before changing the manuscript.
4. **Only after the note review is understood**, inspect the ADAM 3 export as a private source for additional chronology, direct quotes, scene reconstruction, attribution, voice, and process history.
5. Do not let the transcript overwrite or reinterpret John's reader reaction. It is a different evidence source with a different role.
6. Build a successor manuscript only after those two lanes have been kept separate and then reconciled.

John specifically does **not** want the next agent to immediately ingest the ADAM 3 transcript into the manuscript before reviewing his notes.

## Current repository control surface

- `main`: `fa0fde0a9e6e9364f070a00e207370f9891fe50f`
- active manuscript branch: `feat/orchestrator-loop-autopsy`
- branch head at handoff preparation: `17e46724e3ed8462e56e764708482d60117d13c4`
- draft PR: **#70** — `EDIT-0004: V3.1 narrative reconstruction workbench`
- manuscript issue: **#66** — `EDIT-0004: V3.1 narrative reconstruction and reader-ready manuscript`
- Research Integrity run **#340** on head `17e46724...`: **success**

Verify all of this against live GitHub before acting.

## Current manuscript artifacts

Preserve exact-reader-artifact identity.

- `manuscript/v3/AI-WORK-AUTOPSY-V3.1-READER-DRAFT-v2.md`
  - exact v2 commit: `ec02c45a1d25ba1e07a3b7e175efeecfe949a04b`
- `manuscript/v3/AI-WORK-AUTOPSY-V3.1-READER-DRAFT-v3.md`
  - creation commit: `8d4dbcbcabef49a4c121dc1b06a9b3c6d961cabf`
- `manuscript/v3/V3.1-TONE-EVOLUTION-v3-AUDIT.md`
  - branch-head audit commit: `17e46724e3ed8462e56e764708482d60117d13c4`

John said at the handoff boundary that he has **read the book** and has feedback. The final ADAM 3 message did not explicitly name whether that read was v2 or v3. Do not manufacture that attribution. The next user notes may make the target obvious; if not, resolve the artifact identity before applying feedback.

## Important manuscript trajectory

V2 was a failed structural experiment: too formalized, too AI-written, weak narrative, wrong lived-process framing.

Frozen V3 corrected the subject dramatically: narrative central, data as elaboration, real human/orchestrator division of labor, Brain Swap, framework death, source-state failures, methodology failure, and a practical ending.

V3.1 work then addressed John's audio-read feedback:

- the opening now uses the real origin (`what book would our way of working produce?` -> `maybe my own AI usage is fucked` -> outside evidence -> five-verb improved answer -> repository -> framework death);
- technical terms use progressive disclosure;
- Chapter 7's methodology burden is carried by the 77-source dry run and safeguards failing themselves;
- near the end, the reader sees a shortened real `source -> evidence -> claim -> manuscript` example;
- one-sentence mic-drop paragraphs are rationed;
- recurring joke families are audited across the whole manuscript;
- defensive caveat choreography is reduced;
- v3 further shifts from `careful research report with story inside it` toward `technical narrative whose research explains why the events matter`.

Read `manuscript/v3/V3.1-TONE-EVOLUTION-v3-AUDIT.md` for the exact v3 editorial delta.

## Hard project/editorial invariants

- Narrative carries the reader; research explains, complicates, or changes what happens.
- Scene/event -> plain-English meaning -> technical term only if useful -> deeper implementation only if needed.
- Preserve authorship/agency distinctions: who noticed/introduced the problem, who decomposed, who executed, who decided what changed.
- Same-model outputs are provenance-distinct, not independent evidence.
- Green CI/support audits do **not** establish manuscript quality.
- Artifact/reviewer/model/session count is not evidence independence.
- Availability is not use; retrieval is not resolution; verifier type is not verifier validity.
- The original `Choose -> Ground -> Collaborate -> Verify -> Compound` framework is dead. Do not resurrect it.
- The five practical questions are not a stage model or complete ontology.
- Preserve failed/superseded artifacts; do not clean history into a fake smooth success story.
- Do not publish/commit raw private chat exports. Selected short consequential excerpts can be proposed later.
- The ADAM 3 transcript is private source material, not automatically manuscript material.
- Do not widen empirical claims for narrative convenience.
- Do not use Astra unless a task genuinely requires local/private filesystem or mechanical local work. GitHub-side reasoning/editing belongs in chat/GitHub.

## Tone target

The manuscript should sound like John's zine, not a generic `zine voice` and not an imitation of another author.

Keep:

- profanity when natural;
- self-implication and visible mistakes;
- hacker-zine `show the mechanism` instinct;
- skepticism toward AI hype and anti-AI simplifications;
- technical specificity and receipts;
- weirdness, curiosity, and willingness to kill a favored idea.

Reduce:

- repeated `result -> maximal interpretation -> narrower claim` choreography;
- evidence parades after the reader already understands the distinction;
- terminology as an entrance exam;
- isolated one-sentence connective prose;
- repeated chapter architecture;
- jokes that are cousins of earlier jokes;
- explaining every implication after the scene has already demonstrated it.

Current useful shorthand: **trust the story more**.

## What not to do on takeover

Do not restart the project architecture. Do not reopen V2. Do not spend a paid reader panel yet. Do not merge PR #70. Do not immediately mine ADAM 3 for scenes before hearing John's notes. Do not conflate transcript length with contribution. Do not infer that inspectability caused global correctness; at most it created more opportunities to locate, preserve, reopen, and correct particular failures.

The next meaningful work is author-feedback adjudication, followed by a separate ADAM 3 transcript reconstruction lane, followed by a reconciled successor artifact.