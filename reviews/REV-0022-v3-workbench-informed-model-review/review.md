# REV-0022 — User-supplied informed model review of V3 workbench

## Provenance

- supplied by: human author in chat on 2026-09-07
- reviewer: external AI agent; exact provider/model/system prompt/configuration were not captured in this repository at intake
- context condition: informed/repo-aware according to the author; the reviewer read the repository and current V3 workbench
- status: review artifact only; **not independent evidence**, not a controlled REV-0020 panel condition, and not a PASS/FAIL oracle
- manuscript target: current `feat/orchestrator-loop-autopsy` V3 workbench before a frozen assembled V3 reader artifact exists

## Review

The reviewer explicitly revised an earlier favorable assessment after the human author's cold read of V2. Its central correction was that it had substituted process-quality signals for artifact quality: green CI, semantic-drift passes, preserved failures, implemented review comments, compression, and strong provenance were treated as indirect evidence that the manuscript itself was improving. The human cold read showed that those propositions were not equivalent.

The reviewer identified four failures in its own earlier evaluation:

1. **Audit substitution:** `review criticism implemented` and `semantic checks passed` were allowed to stand in for `the repaired manuscript works as a manuscript`.
2. **Process-quality leakage:** the repository's unusually strong provenance and methodological self-criticism created a halo around a still-weak reader artifact.
3. **Informed-model/style overlap:** a model reviewer operating near the same stylistic ecosystem that generated much of the prose can normalize AI cadence that the human author finds obviously synthetic.
4. **Coherence-after-explanation vs reader recoverability:** once the reviewer understood the intended project story, it could see the pieces fitting together; that did not mean a cold reader could recover the story from the manuscript itself.

The reviewer treated the ADAM 1 / ADAM 2 chat exports as a major change to the case description. It agreed that the lived workflow was conversational and that much of the formal methodology emerged from the human-orchestrator interaction rather than being a complete protocol the human consciously executed from the start. It endorsed the reconstructed work unit:

```text
human steering turn
→ ADAM reasoning/tool/Git work interval
→ durable project changes
→ visible ADAM response
→ next human turn
```

with Astra/Codex/local execution treated separately when local/private/credentialed work was required. It also accepted the current caution that human token share is not a valid proxy for intellectual contribution; short human corrections or constraints could redirect entire branches.

The reviewer described V3 as the first version with the **right subject**, while explicitly refusing to call it good or publication-ready. It found the opening, Chapter 1, the Brain Swap/state chapter, the more accurate treatment of Cui, the empirical outcome sections, and the ending materially better than V1/V2.

### Remaining manuscript concerns

The reviewer identified six main risks in the V3 workbench:

1. **Length and duplication.** The opening previews much of the entire book, then those ideas recur in Chapter 1, topical chapters, and the ending. A whole-book compression pass is still required.
2. **A hidden chapter template.** The recurring pattern `funny/concrete setup → distinction → empirical examples → anti-overclaim caveat → punchy formulation → what changed → transition` remains detectable across chapters even after the prose became less robotic.
3. **Aphorism density.** Individually strong lines such as `The pile is not the property`, `A test only checks what the test actually checks`, `The plus sign hides the system`, `We fired the org chart. The employees stayed`, `The file existed; the workflow had not made it matter yet`, and `A decision that cannot lose is not a test` can collectively reproduce the same synthetic pull-quote cadence.
4. **Field-guide framework smell.** Five questions plus Light/Medium/Heavy can be experienced by readers as Framework 2.0 or a maturity model even when the text explicitly denies that interpretation. The later zero-context panel should test this instead of trusting the disclaimer.
5. **Repeated caveat maneuver.** Evidence chapters still sometimes use the repeated rhetorical move `this does not mean X; it means the narrower Y`, allowing evidence-discipline machinery to leak back into the prose rhythm.
6. **Repo archaeology in reader flow.** Internal CLM/EVD/repo links still need to be converted into conventional reader citations/endnotes before publication experience can be judged.

Its current manuscript classification was:

| Version | Assessment |
|---|---|
| V0 | Evidence-rich first complete draft; not a good finished manuscript |
| V1 | Better compressed and bounded, but previously overrated |
| V2 | Failed structural experiment; preserve it as such |
| V3 workbench | Corrected subject + genuinely promising material; still unproven as a whole manuscript |

### Software-side correction

The reviewer also re-read the AUTO work and emphasized that the same verification distinction applies there. AUTO-0002's first green implementation later yielded two material defects under fresh audit: terminal cause could be laundered from `budget_exhausted` into `complete`, and the transaction abstraction could partially commit because inner mutators committed themselves. Those defects were fixed and regression-tested.

The reviewer accepted the current narrow AUTO-0002 conclusion: the small project-owned SQLite semantic authority layer can represent the frozen benchmark semantics without yet requiring a heavier orchestration substrate. It explicitly rejected widening that into `the research-engine architecture is validated` or `the product is good`.

Open software questions remain whether an autonomous researcher finds good evidence, whether resulting claims improve, whether humans can use/trust the system, whether it outperforms adjacent systems, whether semantic overhead earns its cost, and whether the ontology transfers beyond AWA. It considered AUTO-0003's move toward real crash/restart/idempotency/recovery tests the right next operational question.

### Reviewer-role correction

The reviewer explicitly downgraded its own authority. Its recommendation is to treat statements such as `this is mostly good` as an informed model-reader observation, not as a PASS. It argues that manuscript quality still requires different failure surfaces: the author for lived factual representation/voice, a zero-context human for recoverability, methods readers for methodological weaknesses, and other model/provider conditions where useful. No one becomes `The Reviewer`.

Its recursive case-level conclusion is that its own earlier miss is a concrete example of the project's reviewer claim: another sophisticated model review can still be the wrong verifier for the property that matters. It correctly notes that this does not establish human reviewer superiority; it establishes a verifier-task mismatch in this case.
