# 10. Inspect the body

Status: **prose pilot V0 — reader-facing exit, not final manuscript**

This report began with an awkward fact: AI helped make the argument you just read about how to use AI competently.

Nothing in the last ten sections makes that circularity disappear.

What changed is that the process left enough structure behind to inspect where the argument came from, where it changed, and where it may still be wrong.

The practical conclusions are intentionally less grand than the framework we started with. Human+AI is not one configuration. Having information is not the same as reliably using the right state. A checker is useful only for properties it can actually observe. A favorable metric needs a population, intervention, comparator, level, and horizon before it becomes a broad success claim. Local decisions should remain open to revision when the evidence changes.

That is the current synthesis. It is not the final possible theory of AI-assisted work.

If you want to challenge it, the repository is arranged so you do not have to start by arguing with the prose.

## Pick the layer you distrust

If you think a **claim is too broad**, start in `research/claims/`. The claim records show the current wording, supporting evidence, caveats, and the boundaries the project says it is *not* claiming.

If you think the **evidence does not support the claim**, move down to `research/evidence/`. The EVD records separate what a source reported, what was measured, the authors' interpretation, our use of the finding, and the important scope limits.

If you think an **evidence record misrepresents the paper**, follow its `source_id` into `research/sources/`. That is where source identity, provenance, version information, locators, acquisition notes, and other source-level receipts live.

If you think the **project selected evidence to fit its story**, look at `research/deep-research/`, `research/research-gaps.md`, and especially `experiments/EXP-0009/`. The framework-blind selection test exists because we eventually realized that auditing interpretation after evidence entered the corpus did not audit the upstream selection process.

If you think the **framework only died because we wanted a better story**, inspect `research/framework-kill-criteria.md`, `research/framework-autopsy-v1-final.md`, and `decisions/DEC-0009-retire-five-verb-framework.md`. The old five-verb model is still there.

If you think the **reviewers were just AI models agreeing with themselves**, inspect `reviews/` and the controlled review experiments. The repository preserves which calls were blind or informed, which model/configuration produced them, what failed, and where separate calls are explicitly *not* treated as independent evidence.

If you think the **methodology is absurdly overbuilt**, I have excellent news. Start with `experiments/EXP-0001/`, then read Section 8 again. The cost records include unknowns, self-induced defects, and the conclusion that some of the heavyweight machinery should be used periodically rather than as the default for every task.

If you think the **integrity tooling proves less than the prose implies**, inspect `tools/research_integrity.py` and `workflow/VERIFICATION.md`. That criticism is already part of the design boundary: the validator checks specified structural invariants. It cannot tell us whether a paper was interpreted fairly or whether a conclusion is true.

And if you just want the short version of what the project currently believes, `research/claims/README.md` is a better place to start than reading the entire archaeological layer.

## The repository is not homework

You do not need to reproduce this project to use the argument.

Most work should not have 100-plus evidence records, controlled model-review harnesses, source-state migration dry runs, and a graveyard for murdered frameworks. That would be a spectacular way to make a small task worse.

The repository exists because this particular project became large enough that its own history mattered. It also gives anyone who cares enough a way to descend from a polished sentence into the mess underneath it.

Use as much of that depth as the disagreement deserves.

A reader who accepts the high-level argument can stop here. A practitioner can steal the useful questions. A researcher can attack the evidence boundaries. Someone convinced that the whole thing is AI-assisted epistemology cosplay can inspect the receipts and produce a much more specific insult.

That would be progress.

## One rule survived better than the framework

The most durable project rule did not come from a model benchmark or a five-box diagram.

It came from repeatedly watching both the models and me produce plausible reasons to keep believing something we already liked:

> **Question yourself as hard as you question the AI.**

That does not guarantee good work.

It does make the human part of the failure surface harder to hide.

The rest is in the repo.