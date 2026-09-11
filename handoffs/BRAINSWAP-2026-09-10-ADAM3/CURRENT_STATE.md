# Current state at ADAM 3 handoff

This is a convenience snapshot, not canonical state. Verify live GitHub before consequential work.

## Repository

- repo: `Artsen/ai-work-autopsy`
- `main` at handoff prep: `fa0fde0a9e6e9364f070a00e207370f9891fe50f`
- active manuscript branch before handoff commits: `feat/orchestrator-loop-autopsy`
- pre-handoff branch head: `17e46724e3ed8462e56e764708482d60117d13c4`
- handoff commits advance that branch; inspect current head on takeover.
- draft PR #70 remains open and must remain unmerged until author feedback is adjudicated and a successor artifact is approved.
- Issue #66 remains the active manuscript control issue.
- AUTO-0003 / Issue #68 remains parked; do not let it displace manuscript work unless John explicitly redirects.

## Last known CI

Research Integrity run #340 on `17e46724e3ed8462e56e764708482d60117d13c4` completed successfully.

This proves only the repository checks encoded by that workflow. It does not approve the manuscript.

Handoff-file commits will trigger newer CI. Check them rather than relying on #340.

## Manuscript lineage relevant to takeover

### Failed/preserved

- V2 / PR #67: closed unmerged, intentionally preserved failed diagnostic draft.
- Do not polish V2 toward merge.

### Prior exact reader artifacts

- frozen V3: `manuscript/v3/AI-WORK-AUTOPSY-V3-READER-DRAFT.md`
- V3.1 v2: `manuscript/v3/AI-WORK-AUTOPSY-V3.1-READER-DRAFT-v2.md`
  - exact commit `ec02c45a1d25ba1e07a3b7e175efeecfe949a04b`
- V3.1 v3: `manuscript/v3/AI-WORK-AUTOPSY-V3.1-READER-DRAFT-v3.md`
  - creation commit `8d4dbcbcabef49a4c121dc1b06a9b3c6d961cabf`
  - accompanying audit `manuscript/v3/V3.1-TONE-EVOLUTION-v3-AUDIT.md`

Do not edit those exact artifacts in place. Create a successor.

## What ADAM 3 materially changed

ADAM 3 reconstructed the manuscript around the true lived process rather than the formal repository artifacts alone.

Important changes already made before this handoff:

- full ADAM 1 / ADAM 2 exports were used to reconstruct the real origin and human/orchestrator operating pattern;
- origin now begins with John's `what book would our way of working produce?` question and immediate self-doubt rather than a methodology declaration;
- the five-verb framework is correctly narrated as the **improved answer after early research**, which was later killed;
- ADAM 2 turn metrics were reconstructed descriptively (32 complete pairs; median human 58 words; median visible ADAM 757; 12/32 human turns <=25 words), explicitly not as contribution-share evidence;
- Brain Swap became a central state/operating-context scene;
- the 77-source dry run (28 clean / 49 needing judgment) became the back-half re-entry and methodology-failure scene;
- AUTO-0002 green-check defects became a verification-limit scene without widening what the software experiment established;
- a concrete reader-facing source/evidence/claim/manuscript example was added;
- technical vocabulary was pushed toward progressive disclosure;
- the one-sentence-paragraph / mic-drop habit was explicitly reduced;
- recurring joke families were audited at whole-book scale;
- v3 further compressed evidence parades and defensive caveat choreography.

## Current voice/editorial target

Read `VOICE.md` and `manuscript/v3/V3.1-TONE-EVOLUTION-v3-AUDIT.md` before manuscript editing.

Current desired prose behavior:

- scene/event first when possible;
- research supports/complicates the event rather than replacing it;
- fewer studies, more revealing studies;
- bounded affirmative statements instead of constant `not X / narrower Y` defense;
- normal 2–5 sentence paragraphs by default;
- one-sentence paragraphs only for genuine turns/punchlines;
- technical mechanism in ordinary language before jargon;
- humor from what happened rather than repeated house-joke templates;
- receipts available, but not protagonist.

## Model-reader feedback already seen in ADAM 3

A separate ChatGPT instance reviewed V3.1 and gave a generally positive `one serious edit away` verdict. Useful signals included:

- narrative/chronology was recoverable from memory;
- Chapter 7 strongest;
- Chapters 2/4/6 too study-heavy / defensive;
- Chapter 6 weakest and should compress hardest;
- Chapter 9 repeated too much before ending;
- Chapter 3 would benefit from one concrete Brain Swap before/after;
- `Human + AI is not one treatment` is more precise than `is not a treatment`;
- Chapter 8 could use symptom -> upgrade examples rather than another maturity model;
- a future post-autopsy transfer test would be interesting, but has **not been run** and must not be invented.

V3 incorporated many of those craft suggestions. Treat that review as a model-reader observation, not independent proof and not a substitute for John's own notes.

## Canonical research boundaries still active

Seven bounded canonical claims remain the research backbone:

- CLM-0001: second AI review not automatically independent scrutiny;
- CLM-0002: direct AI assistance not uniformly best allocation/configuration;
- CLM-0003: information availability != reliable use;
- CLM-0004: verifier type != verifier validity;
- CLM-0005: AI effects conditional on task/configuration/population/outcome/etc.;
- CLM-0006: better assisted performance != better later unaided human performance;
- CLM-0007: individual/local gains != collective/organizational improvement.

`status:supported` is bounded support at current wording/scope, not proof/universality/high confidence.

## Next gate

The next gate is **not CI** and not another model review.

It is:

1. receive John's complete manuscript-read notes;
2. identify exact target artifact;
3. adjudicate the notes as a whole;
4. then inspect the uploaded ADAM 3 export in a separate reconstruction lane;
5. reconcile notes + transcript + canonical repo state;
6. assemble a preserved successor reader artifact;
7. John reads that artifact;
8. only after author approval consider fresh heterogeneous/zero-context reader spend.

The user explicitly initiated this BRAINSWAP so the next agent would have enough context budget to do those steps without rushing them.