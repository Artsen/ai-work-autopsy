# REV-0020 adjudication — user-supplied GPT-6 Astra Max review of V2

Date: 2026-09-07

Target: PR #67, `manuscript/v2/AI-WORK-AUTOPSY-V2-DRAFT.md`, head `bbf7fc78ebc023452ffa7177d60f788347112f15`.

## Status

Usable as one external manuscript-review artifact. It is model-family-distinct from the project's GPT-5.6 review work, but it is not a controlled panel condition because the exact prompt/configuration and frozen input receipt were not captured. It is not empirical evidence for the report's substantive claims.

Overall editorial verdict: **ACCEPT — major focused revision warranted, no broad research reset.**

The review found several genuine V2 problems, one important V2 regression, and a useful new source-screening lead. Most criticisms are compatible with the current claim ledger and do not require changing canonical claim status.

## Accepted material criticisms

### A. `Then we spent months trying to prove it` is unsupported by the repository chronology

**ACCEPT.**

The repository-backed framework kill criteria, autopsy, and retirement occur on 2026-09-05, with the framework-blind follow-up on 2026-09-06. Unless the human author supplies dated pre-repository material establishing a longer framework-testing period, V2 must not say the repository-backed investigation spent months proving this framework.

Action for next draft: replace with chronology that the repository can support. If earlier exploration is narratively useful, label it explicitly as pre-repository/untracked exploration rather than laundering it into the Git-backed process.

### B. V2 lost direct reader-facing citation access

**ACCEPT — V2 regression, not a missing project capability.**

V1 already contains `manuscript/v1/REFERENCES.md`; the assembled V2 reading artifact does not yet carry that layer or statement-level navigation. The review is correct about the reader experience even though the repository itself already has conventional references.

Action for next draft: restore a conventional references layer and add unobtrusive endnote/source navigation for material empirical assertions. Add a precise draft/release commit receipt. Do not make the reader reverse-engineer unnamed studies from the repo.

### C. Representation scope needs to remain visible

**ACCEPT.**

The Cui pooled-output evidence record (`EVD-0105`) explicitly records `Published abstract; SSRN abstract` as the inspected locator, with no source fingerprint. The manuscript should not make all `reviewed evidence` sound as though every record came from a full-paper inspection when the ledger itself preserves representation differences.

Action: add a compact methods/provenance note explaining source selection, representation types, extraction/adjudication roles, and what `reviewed` means in this project. This is a practitioner report, not a systematic review; say so plainly.

### D. The Cui episode needs its substantive result and downstream consequence

**ACCEPT — material narrative improvement.**

V2 currently uses the Cui progression miss as a state/workflow anecdote but never tells the reader what the study found or what changed after the broader Issue #24 intake.

The canonical Cui evidence records preserve a pooled 26.08% increase in completed-task output among AI-tool users across three randomized-access company experiments involving 4,867 developers, with noisy/heterogeneous experiment-level results. The pre-existing source record explicitly positioned the study as counterweight to overgeneralizing the METR slowdown result.

The downstream Issue #24 intake materially changed the claim ledger: CLM-0002 gained augmentation-vs-synergy evidence from the broader intake, CLM-0005 was expanded to make assistance design/outcome/time horizon and non-universal experience moderation explicit, and CLM-0006/CLM-0007 were created as narrower non-equivalence claims. These changes cannot all be attributed to Cui alone; they came from the full omitted/progression-gap intake.

Action: show the interrupted handoff precisely:

`known relevant source -> remained candidate/unreviewed -> synthesis advanced without it -> selection/progression challenge surfaced the miss -> ordinary source/EVD intake followed -> broader omitted-evidence batch changed claim boundaries`.

Explain why this counted as a failure at that stage: not because every pending source is an error, but because synthesis had progressed past a point where a known relevant counterweight should have been either reviewed, explicitly deferred, or represented as unresolved pressure.

### E. Clarify what died with the framework

**ACCEPT.**

The canonical autopsy says this directly: retirement was an **ontology decision**, not a declaration that the underlying concerns were false or useless. What lost authority was the five peer top-level constructs and their sequential arrow-chain. Much of the subject matter survived in different relationships.

Action: state this once near the first `framework did not survive` claim. The five-question field guide is not inherently contradictory with framework retirement; it is a nonsequential checklist. Stop spending repeated prose insisting that it is `not a framework` after the distinction is made clearly once.

### F. Separate method benefit from causal attribution and net-value claims

**ACCEPT.**

EXP-0009 showed that the challenge process surfaced omitted/progression-gap evidence. It did not establish that blinding itself was necessary, or that the entire apparatus beat a simpler fresh literature search. The method-cost record also leaves major human costs unknown.

Action: change phrases such as `clearly earned their cost` and `heavyweight challenge earned its keep` to explicitly identified practitioner judgments, or narrower observations such as `caught a material upstream failure`. Do not imply measured positive net value where the denominator is unknown.

Keep the ~$1.48 API-call estimate if useful; move the 4.5-second bridge timing to a note or repository receipt because it is not the economically meaningful cost.

### G. Source-level wording corrections

**ACCEPT pending ordinary source check during edit.**

- Nielsen: say **206 law students**, not shorthand that reads as professional lawyers.
- Vaccaro et al.: preserve the January 2020–June 2023 literature window and heterogeneous AI-system scope when using the 106-experiment meta-analysis as a current design lesson.
- Bastani: prefer `the study did not detect an improvement over control` to `did not produce a positive effect`.
- NoisyBench: identify the ~80% figure in a note as the benchmark-specific relative decline statistic rather than leaving it as a floating headline.

These are manuscript precision fixes, not claim-ledger reversals.

### H. Editorial repetition / roadmap overexposure

**ACCEPT IN DIRECTION; DO NOT APPLY A MECHANICAL 25% QUOTA.**

The V2 opening roadmap currently reveals almost the complete narrative before the narrative unfolds, and Sections 7–11 repeat method/field-guide/navigation material. The review's diagnosis — repetition more than conceptual difficulty — is persuasive.

Action: compress the opening journey to fewer beats, keep Sections 3–6 as the empirical spine, expand only the Cui consequence that currently lacks payoff, and move the full 13-step recreation procedure into a companion/appendix or compress it substantially in the main manuscript. Preserve a short actionable recipe in-body.

Remove draft-process debris (`V1 of this manuscript...`) and the unexplained autonomous-engine aside from the reader-facing report unless the engine becomes directly relevant to the published method.

### I. Position the contribution against adjacent human-AI-work literature

**ACCEPT as a bounded positioning task.**

The manuscript should acknowledge that production-to-evaluation shifts, allocation, metacognitive demands, and workflow incorporation are not novel discoveries of this project. The project's distinctive contribution is the repository-backed application, revision, failure history, and operationalization of those concerns in one inspectable case.

Action: add one compact positioning paragraph after primary-source inspection of the cited adjacent works. Do not manufacture novelty by renaming established ideas.

## Xu et al. (`2510.10165v3`) screening

**ACCEPT FOR TARGETED SCREENING; DO NOT AUTO-INGEST.**

The uploaded v3 preprint is directly relevant to the manuscript's local-vs-higher-level and downstream-burden questions.

The paper studies Microsoft-owned OSS repositories around GitHub Copilot's 2021 technical preview using a difference-in-differences design. Treatment/control are defined by whether a repository/contributor's programming language was endorsed by Copilot during the preview. The reported project-level estimates include increased development activity and 2.4% more PR rework conditional on PR volume. At the contributor level, the top-quartile pre-treatment contributors show about 19% fewer commits and 6.5% more PR reviews, while the most peripheral group increases commits and PR submissions.

Important boundaries:

- this is a quasi-experimental exposure design, not individual random assignment to Copilot use;
- programming-language endorsement is the treatment proxy;
- `core` is operationalized using pre-treatment contribution volume;
- `technical debt` is operationalized primarily through PR rework / remediation effort rather than direct long-run architectural debt;
- the maintenance-burden interpretation is stronger than a generic claim that AI reduces expert productivity everywhere.

Provisional use: strong candidate counterpressure/example for Section 6/10 and potential additional support pressure for CLM-0007, but only after ordinary source/EVD intake and claim-boundary adjudication. No broad DR run is warranted.

## Not accepted as written / calibration

### `The manuscript has no references`

The reader-facing V2 artifact currently lacks them, which is a real defect. The project does not: V1 already has a conventional reference file. Treat this as a publication-layer regression caused by the fast V2 single-artifact rewrite.

### `Cui changed the synthesis`

The broader omitted-evidence intake changed the synthesis. Cui was one important progression miss and a useful counterweight, but the later claim changes were driven by multiple newly reviewed source families. The next manuscript should not give Cui sole causal credit for CLM-0002/5/6/7 changes.

## Next edit gate

Do not mutate PR #67 while the human author is actively reading that frozen draft.

After human feedback arrives, create the next manuscript pass with these required changes:

1. accurate chronology;
2. restored citations/references + exact commit receipt;
3. short methods/provenance note;
4. Cui result + interrupted-handoff + actual downstream claim-boundary consequences;
5. precise framework-retirement language;
6. method-benefit language separated from causal/net-value claims;
7. source-level population/null/statistic corrections;
8. tighter roadmap and less repeated self-defense;
9. compact literature-positioning paragraph;
10. targeted Xu screening decision recorded separately from manuscript prose.

A controlled heterogeneous panel should evaluate the next frozen draft, not spend money reviewing a version already known to require these corrections.
