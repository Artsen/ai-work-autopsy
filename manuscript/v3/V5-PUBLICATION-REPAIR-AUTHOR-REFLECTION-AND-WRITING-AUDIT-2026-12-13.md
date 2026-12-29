# V5 publication repair — author reflection and writing-library audit

Date: 2026-12-13. Target: author-accepted V5, blob `20229099900f2677a158ef51224eac9707593bdc` at `771495fe7f9203c338719ce8a8f2eb540c8c6383`. Companion to [REV-0026](../../reviews/REV-0026-v5-heterogeneous-manuscript-readers/intake-and-adjudication.md). No manuscript text changed by this record.

## Author's supplied reflection (verbatim, first part of current turn)

> damn that is a good question, well i think you can kind of deduce some things, look at the projects i worked on after this, all about elaborate structures around AI to ensure output quality that i desire. Some to help with automation, some to combat ai pitfalls, another repo to try to catch and identify pitfalls, now adjusting rag systems to see how best to provide that to an AI to act on it
>
> basically, this has opened my eyes in that while AI is great at helping speed up work, and hell, im not perfect, i caused this to go off the rails somewhat, but for automation to be trusted you need to build exhaustive structures, or accept errors, and sometimes misrepresentations of truth
>
> attention, taste, discernment, judgement; those are all things that are a commodity when the work itself can be dome somewhat reliably for extremely cheap and quickly, and your ability to judge something is directly related to your experience and taste
>
> ai is great at doing a thing, but that is also the issue; it does exactly what you tell it to for the most part, regardless if what you are asking for is of poor taste and judgement

The author also asks to review the content-writing portion of his AI antipattern library to help polish the manuscript. Keep the direct author reflection separate from the proposed edit. It is personal testimony after V5, not an empirical result or an event in the September weekend.

## Follow-on work checked

Read the pinned project descriptions below. They document design intentions and bounded reported capabilities, not independent validation, and do not establish causal effects of the weekend or a completed transfer test.

- [Agent Memory Landscape](https://github.com/Artsen/agent-memory-landscape/blob/f44883865b5bbecc8364e91c5d2c01a72f09ab95/README.md) — separates discovery, exact capture, atomic evidence, synthesis and comparison; CI structure is not scientific validation. Repository creation Sep 8, 2026.
- [AI Antipattern Library](https://github.com/Artsen/ai-antipattern-library/blob/b06a8f6b6858346149c3fb3d3918a4add604f7b1/collections/writing-language/README.md) — writing patterns as contextual quality questions, not authorship detectors.
- [Organizational Knowledge Engine](https://github.com/Artsen/operational-knowledge-engine/blob/88347b72c4d8dc10ede78e271d1905e0c5d65e2b/README.md) — local-first compiler for reviewed organizational knowledge; explicitly distinguishes evidence, approved claims, and compiled outputs; fictional-data prototype, not production validation. Repository creation Dec 10.
- [Market Atlas](https://github.com/Artsen/market-atlas/blob/e7979fefecbe30863d541c2c3887f3796b604c4b/README.md) — source-backed business profiles, website evidence, proposals, preservation of manual corrections, bounded stage; not proof of end-to-end reliable automation. Repository creation Dec 5.

The author explicitly connects his subsequent focus to the work autopsy. These records corroborate the themes of that work, not its efficacy or universal transfer. A short dated retrospective in Ch9 can answer the opening's personal question without claiming the follow-on projects prove the method.

## Interpretation and limits

- Judgment of the goal/request differs from judgment of an executed output. A correct implementation of a bad proposal is a concrete existing scene (28/77 migration).
- Attention, taste, discernment, experience, judgment and acceptance become valuable in the author's experienced workflow when generating drafts is cheap. Do not promote this to a universal economic law or assertion of human-exclusive capability.
- The author's "exhaustive structures, or accept errors" is a useful expression of risk/acceptance, not a defensible promise that exhaustive checks guarantee truth. Preserve proportional rigor; explicitly acknowledge residual errors, cost and human error. Do not turn "does exactly what you tell it" into a universal compliance claim.
- The author acknowledges his own role in overbuilding/misdirection. Do not turn the ending into a flattering profile or retroactively claim he deliberately designed the formal method.
- No estimates of human effort, no claim of tested net productivity, no fabricated private experiences.

## Candidate insertion for Chapter 9 (NOT accepted manuscript text)

Place under "What changed in how I work?" Replace rather than append to the repeated discussion of arrangement and starting small. Author to confirm first-person wording. Keep the September historical narrative and separately dated retrospective clear.

> Looking at the projects I have worked on since that weekend, I apparently did not come away from it with an aversion to building elaborate shit around AI. I have been working on systems to make information more useful to agents, to identify recurring AI failures, and to catch problems before the output becomes somebody else's input. I still want the automation. I am much more interested now in what it takes to trust it. None of those projects establishes that I have found the best way to do that.
>
> I caused some of this project to go off the rails myself. I could ask ADAM for something unnecessarily complicated and it would quite happily build it. The source migration is a good example: the machinery could execute our proposal correctly, and the proposal was still bad. If I ask AI to write something in poor taste, the fact that it can produce it quickly does not make my taste any better.
>
> When I can get another draft for almost nothing, my attention matters more. I still have to know what I am asking for, recognize what is wrong with the result, and decide whether it is worth keeping. How good I am at that depends in part on what I know about the work. I want to automate more of it, but I have to decide which failures I can live with and which ones justify a check. The checks can fail too. I still cannot tell you that my particular habits are the most efficient way to work; we never made that comparison.

This is an editorial candidate grounded in the author's current statement; "another draft for almost nothing" means experienced marginal generation, not total workflow cost; refine if needed. Keep production/acceptance in Ch7 as the specific original episode; this passage answers personal implications, not a second full thesis recap. Retain the original transfer-test boundary. No claim that subsequent research has formally validated it.

## Writing-library source inspection and limits

Pinned library main at `b06a8f6b6858346149c3fb3d3918a4add604f7b1`. Inspected the [writing collection](https://github.com/Artsen/ai-antipattern-library/tree/b06a8f6b6858346149c3fb3d3918a4add604f7b1/collections/writing-language), full structured catalog (250 entries, Git blob `303b89cf18e258d549e8de8b35359ac3c68a772e`), category indexes and selected exact records, [RP10 reconciliation](https://github.com/Artsen/ai-antipattern-library/blob/b06a8f6b6858346149c3fb3d3918a4add604f7b1/editorial/rp10/README.md), exact form/rhythm-voice/substance-nonfiction/dialogue-integrity proposed predicates and controls, delivery gate and [issue #47](https://github.com/Artsen/ai-antipattern-library/issues/47). This is a focused editorial crosswalk, not full library evaluation, source entailment audit or evidence of skill efficacy. RP10 remains author-side proposed guidance, with 33 holds and pending independent acceptance; issue #47 records unresolved source provenance (L01 local drafting aid cited in 80 records). Do not treat individual AW records or RP10 as empirically validated detectors. AW-068 is held for AI relevance; it may describe a reader-facing rhythm issue but its hold remains. No library files modified.

## Targeted crosswalk against the frozen manuscript

| V5 location | Pattern(s) | Finding and smallest warranted action |
|---|---|---|
| Ch1 lines 93–97, Ch2 147–151 | AW-072 repetitive proof; AW-105 overexplaining; AW-068 repeated verdict (hold) | Chapter 2 re-explains application-state separation and repeats the different-brain line. Replace with the observed EXP-0008 result already checked in REV-0026. Preserve caveat that correlated reviewers may catch additional instances. |
| Ch1 131, Ch2 167, Ch7 379, Ch9 585 | AW-075 compressed key scene; AW-072 | Four summaries of V2's defect without specimen. Quote actual V2 line 24 and accurately compare its formal recap with attributable process receipts; acknowledge V2's mixed-work pronoun note. Do not dramatize invented scene or dialogue (AW-114/244/245). Consolidate callbacks. |
| Ch4 231–245 | AW-118 false causal transition; AW-163 citations-as-synthesis risk | Later-intake Vaccaro and later-revision Randazzo need temporal framing. Separate quality and time outcomes instead of "went the other way." Keep the distinct evidence roles; do not cut counterevidence just to reduce citations. |
| Ch6 295–325 | AW-072 / AW-163 / AW-119 | Not a citation-list defect outright: material distinct measurements and comparisons are present. Reader fatigue suggests tighten commentary, remove repeated verbal framing, connect to the project's own outcome selection. Preserve Bastani/Doshi/Otis boundaries and citations pending audit. |
| Ch7 355, 361–367, 379 onward | AW-010 / AW-019 legitimate control; AW-104 material caveats; AW-250 | Protect "The software had passed. The proposal had lost." Earned contrast has actual evidence, not manufactured significance. Specify pre-live EXP-0009 fixes and what checks establish, no unsupported completion claim. |
| Ch8 427–431, 457, 565–575 | AW-159 terminology drift by analogy; AW-105 / AW-072 | Keep five-question joke. Remove redundant closing list or use identical headings, particularly prospective success not assumed improvement. Keep useful worked example; complete one evidence-to-claim link rather than simply adding or deleting YAML. |
| Ch9 581–589, 595–599, 621–625 | AW-012 canned kicker / AW-072 / AW-105 / AW-108 voice laundering | Replace summary with real V2 specimen, personal retrospective and precise publication-access note. Retain book-shaped README, revisability principle, and final diagram line. No quota on short punchlines or contrasts. |
| Throughout | AW-112 vague attribution; AW-122 false precision; AW-243 citation laundering; AW-244/245; AW-249 bulk rewriting; AW-250 | Verify actor names, coding provenance, dates, quote fidelity, original research sources and cost receipts. Calendar span is not human effort. Keep case/empirical/synthesis boundaries. Avoid semantic drift under "humanizer" edits. |

## Concrete editorial examples, not committed prose

- Chapter 4: replace "Then METR's experienced open-source developer study went the other way" with a direct description of its distinct question, e.g. "METR measured something different: completion time on real issues in familiar repositories." Retain verified conditions and effect after source audit.
- Chapter 8: if closing question list is retained, use "What outcome are we calling success?" exactly rather than "What outcome actually got better?" Avoid the false presupposition of improvement.
- Ch2: replace duplicate explanation with the EXP-0008 observed criticism distribution (same task, five blind/five informed calls, all revise, eight shared coded propositions, project-principle/evidence criticism 0/5 vs 5/5); describe single-coder status and no independence inference.
- Protect earned contrast: "The software had passed. The proposal had lost." Contrast is the factual result of the dry run. Do not replace with generic prose.

## Stopping rule

Use this as one bounded editorial repair lens for the already-adjudicated REV-0026 targets, not a 250-rule manuscript scan or source of new research claims. Edit for reader consequence and preserve the author's voice; factual/attribution repairs outrank stylistic preferences. Keep V5 immutable, no merge/publication, new reader calls or model experiments. The proposed passage requires author review as first-person writing. Remaining publication audits (primary sources, case receipts, rights/privacy/access) are separate. No proof of transfer, no new draft, no full library audit claimed.
