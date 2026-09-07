# 10. Inspect the body

This report began with an awkward fact: AI helped make the argument you just read about using AI competently.

The process never escaped that circularity. It made more of it inspectable.

If you want to challenge the report, start at the layer you distrust instead of arguing with the finished prose.

Repository: **https://github.com/Artsen/ai-work-autopsy**  
Manuscript line: **V1 / EDIT-0003**

## Pick the layer you distrust

If a **claim is too broad**, start in `research/claims/`. The claim records show current wording, supporting evidence, caveats, and what the project says it is not claiming.

If the **evidence does not support the claim**, move down to `research/evidence/`.

If an **evidence record misrepresents the paper**, follow its `source_id` into `research/sources/` and then the primary source.

If you think the **project selected evidence to fit its story**, inspect `research/deep-research/`, `research/research-gaps.md`, and especially `experiments/EXP-0009/`. That experiment exists because the project eventually realized that auditing interpretation after evidence entered the corpus did not audit the upstream selection process.

If you think the **five-verb framework was killed for narrative convenience**, inspect `research/framework-kill-criteria.md`, `research/framework-autopsy-v1-final.md`, and `decisions/DEC-0009-retire-five-verb-framework.md`. The old model is still there.

If you think the **reviewers were AI models agreeing with themselves**, inspect `reviews/`. The repository records which calls were blind or informed, which model/configuration produced them, what failed, and where separate calls are explicitly treated as separate observations rather than independent evidence.

If you think the **methodology is absurdly overbuilt**, start with `experiments/EXP-0001/` and Section 8. The cost records preserve unknowns and self-induced defects rather than turning every catch into a victory.

If you think the **validator proves less than the prose implies**, inspect `tools/research_integrity.py` and `workflow/VERIFICATION.md`. The validator checks specified structural invariants. It does not decide whether a paper was interpreted fairly or whether a conclusion is true.

For a short summary of the current empirical claims, use `research/claims/README.md`. For ordinary publication-style source navigation, use the V1 references file next to this manuscript.

## The repository is not homework

Most work should not have 100-plus evidence records, controlled review harnesses, source-state migration dry runs, and a graveyard for murdered frameworks.

Use as much depth as the disagreement and stakes deserve.

A practitioner can stop with the field guide. A researcher can attack the evidence boundaries. Someone convinced the whole thing is AI-assisted epistemology cosplay can follow the receipts and produce a much more specific insult.

That would be progress.

## One rule survived better than the framework

The project repeatedly watched both models and humans produce plausible reasons to keep believing ideas they already liked.

That is why the final norm is still:

> **Question yourself as hard as you question the AI.**

It does not guarantee good work. It does make the human part of the failure surface harder to hide.

The rest is in the repo.