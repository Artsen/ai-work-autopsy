# Support/navigation audit — Section 10: Inspect the body

Status: **producer support / navigation audit**

Draft audited: `manuscript/drafts/10-inspect-the-body-v0.md`

## Result

**PASS**

Section 10 introduces no new empirical conclusion. It closes the manuscript by restating already-supported distinctions at a high level and routing skeptical readers into the repository layers that can actually adjudicate different kinds of disagreement.

## Assertion classes

### Reader-facing synthesis

The opening paragraph compresses conclusions already established earlier in the manuscript:

- `human + AI` is not one intervention/configuration;
- availability of information is not equivalent to reliable use of the right state;
- verifier type does not establish verifier validity;
- favorable outcome claims require bounded population/intervention/comparator/level/horizon semantics;
- local workflow decisions should remain revisable.

These are summaries, not new claim wording. The section does not strengthen causality, universality, or certainty beyond the earlier chapters.

### Project-method statements

The section says the repository preserves enough structure to inspect how arguments changed and where errors may remain. This is a statement about repository design and contents, not proof that the conclusions are correct.

The section explicitly preserves the boundary:

> The repository is an audit surface, not a truth machine.

That is consistent with the manuscript layer's existing inspectability-versus-correctness rule.

### Closing norm

`Question yourself as hard as you question the AI.` is a project norm / practitioner maxim. It is not presented as an empirical law or measured intervention effect.

## Navigation verification

The reader routes point to repository locations whose stated jobs match the prose:

| Reader objection | Route | Intended layer |
| --- | --- | --- |
| claim too broad | `research/claims/` | current canonical claim wording, support, caveats |
| evidence does not support claim | `research/evidence/` | atomic evidence units and scope |
| EVD misrepresents source | `research/sources/` | source identity/provenance/version/locator records |
| evidence selection fit the story | `research/deep-research/`, `research/research-gaps.md`, `experiments/EXP-0009/` | discovery history, explicit gaps, framework-blind selection stress test |
| framework retirement was rigged | `research/framework-kill-criteria.md`, `research/framework-autopsy-v1-final.md`, `decisions/DEC-0009-retire-five-verb-framework.md` | preregistered exit criteria, autopsy, retirement decision |
| reviewers were a fake independent committee | `reviews/` and controlled review experiments | run conditions, blind/informed provenance, failed runs, independence limits |
| methodology cost/complexity was absurd | `experiments/EXP-0001/` | prospective method-cost protocol and run records |
| integrity tool proves too much | `tools/research_integrity.py`, `workflow/VERIFICATION.md` | deterministic structural checks and their explicit limits |
| reader wants shortest current belief state | `research/claims/README.md` | compact claim index |

All named paths are repository-facing navigation rather than substitutes for argument.

## Scope / wording checks

### No new empirical claim

PASS. The exit does not introduce new study findings, effect sizes, causal mechanisms, or source-derived conclusions.

### Receipts are not proof

PASS. The prose says inspectability makes disagreement more specific; it does not claim repository complexity validates the substantive conclusions.

### No framework resurrection

PASS. The conclusion describes the current synthesis without turning it into stages, a mandatory sequence, an exhaustive taxonomy, or a sufficient recipe.

### Model-review independence

PASS. The navigation section explicitly says separate blind/informed calls are not automatically independent evidence.

### Method-cost boundary

PASS. The section routes readers to EXP-0001 and repeats the project-specific conclusion that heavyweight controls should be proportional rather than universal.

### Humanizer / voice check

PASS with one deliberate maxim retained. The section is short, uses ordinary connective prose for most of its length, and reserves the strongest slogan for the final project norm rather than stacking multiple quotable closers.

## Minor producer note

The phrase `100-plus evidence records` is intentionally approximate and non-argumentative. It is used only to illustrate that this repository's machinery is unusually heavy. It should not be converted into a rigor metric or cited as evidence of quality.

## Final boundary

Section 10 may invite readers to inspect the receipts. It may not imply that inspection will vindicate the report.

The intended closing contract is:

> Here is what the project currently believes, here is where that belief came from, and here is where to attack it if you think it is wrong.
