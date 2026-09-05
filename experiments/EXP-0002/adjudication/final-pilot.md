# EXP-0002 Final Pilot Adjudication — CLM-0001

## Status

Pilot complete. This is a **protocol shakedown**, not evidence that producer context generally helps or harms AI critics.

The tested stimulus intentionally remained frozen even after the canonical claim was revised. The critics therefore evaluated the original stronger wording, not the final wording now stored in `CLM-0001`.

## Conditions

| Pair | Blind verdict | Informed verdict | Model control | Interpretation limit |
|---|---|---|---|---|
| Anonymous/free | `support` | `revise` | weak | logged-out backend/model and reasoning effort were not exposed; current product docs make GPT-5.6 Luna the best inference, not an observed fact |
| GPT-5.6 High | `revise` | `revise` | strong | same user-selected model/reasoning level, but hidden system/runtime differences remain unobservable |

Producer self-critique also returned `revise` before either fresh condition ran.

## Critic convergence

The top-line verdict labels differ, but the substantive critiques are much more consistent than the labels imply.

Across the fresh critics, the same core objections repeatedly survived:

1. **`independence` is not directly measured by the evidence packet.** The studies measure self-bias, critique skill, reviewer pairing, information asymmetry, calibration, instability, and failure-specific audit performance—not a general coefficient of epistemic or statistical independence.
2. **`review value depends on whether...` overstates the evidence.** The original wording reads like a necessary or exhaustive causal taxonomy. The evidence supports that these factors can materially condition review usefulness, not that they are the only path to value.
3. **Independence, diversity, and incremental utility are different things.** A correlated/same-model second pass may still catch something; a different model family can still share the important blind spot.
4. **Repeated sampling/aggregation remains a live counterexample to simplistic diversity advice.** The packet does not justify treating another same-model call as useless merely because it is not demonstrably independent.
5. **The strongest practical construct may be marginal error-detection value rather than abstract independence.** What matters operationally is what additional errors/evidence/uncertainty handling the second review contributes.
6. **Professional-workflow transfer remains under-tested.** Much of the packet is benchmark-bound.

These objections are treated as validated wording/scope criticisms because they follow directly from the EVD caveats and because no supplied EVD directly operationalizes reviewer independence.

## Matched GPT-5.6 High pair

Blind 02 and Informed 02 both returned `revise` and preserved essentially the same central objections:

- independence was unmeasured;
- the necessity-like second sentence was too strong;
- same-model repetition/self-consistency could still add value;
- reviewer configuration/failure fit is more directly supported than abstract independence.

The informed critic did **not** simply accept the producer's frame. It explicitly demoted the project's line `artifact count is not evidence independence` from an empirical result to a methodological inference motivated by the evidence.

The informed critic also targeted the project's actual unresolved question more directly, asking for controlled experiments that vary critic exposure to producer reasoning while holding model/task/evidence constant.

### What this does *not* establish

It does not show that informed context improved review. High overlap may simply reflect a strong prompt and obvious evidence mismatch. One matched pair is nowhere near enough to estimate a context effect.

It also does not show that context is harmless. The output may still share framing or omit alternatives that neither condition noticed.

## Anonymous/free approximate pair

Blind 01 reported `support`; Informed 01 reported `revise`.

That is interesting because the informed critic became **more**, not less, skeptical at the verdict level. It also emphasized that the more defensible organizing concept may be `incremental detection value` rather than independence.

Do not interpret the verdict shift as a context effect. The anonymous/free product did not expose model identity or reasoning effort, so the pair is only approximately matched. Current OpenAI documentation says Free/Go default to GPT-5.6 Luna and logged-out users do not have GPT-5.6 Sol, making Luna the best present inference for these runs, but the exact backend configuration was not observed.

## Effect on CLM-0001

The original tested wording does **not** survive unchanged.

The canonical claim was narrowed after the blind round and the informed runs did not uncover a reason to restore the stronger wording. The supported version is therefore about what call count does *not* establish and about observed configuration-dependent review benefit:

> **A separate AI review should not be assumed to provide independent scrutiny or improved accuracy merely because it is another model call. Across the settings reviewed here, the incremental benefit of additional AI review varied with reviewer-task pairing, access to additional evidence, calibration or abstention, and sensitivity to particular failure modes. Additional calls alone do not establish independent or more reliable verification.**

This does **not** claim:

- that same-model repetition is useless;
- that different models are statistically independent;
- that reviewer diversity is necessary or sufficient for value;
- that the listed factors exhaust review quality;
- that producer-context contamination has already been demonstrated.

## Pilot result

### Claim result

`CLM-0001` can move from `proposed` to `supported` at **medium confidence**, because the revised wording now tracks what the reviewed evidence actually establishes and preserves the important counterconditions surfaced by the critics.

The critic outputs are not themselves evidence that the empirical claim is true; they are review evidence that the wording is appropriately scoped to the underlying EVDs.

### Experiment result

`EXP-0002` succeeded as a protocol shakedown:

- the stimulus was frozen;
- raw outputs were preserved;
- critic conditions produced adjudicable objections;
- producer context did not obviously suppress the central criticism in either informed run;
- the matched GPT-5.6 High pair remained substantively similar;
- the anonymous pair is too poorly controlled for causal interpretation.

The pilot **does not support a claim about context contamination or context benefit**. Repeat across multiple claims and controlled model pairings before treating any pattern as evidence.

## Next research target exposed by the pilot

The most useful narrower research question is now clearer:

> **When reviewing the same artifact, how do producer-reasoning exposure and reviewer configuration change *marginal error detection* and overlap in missed errors?**

That wording is better than merely asking whether another model is `independent`, because it points to measurable outcomes: incremental catches, shared misses, error overlap, false positives, and correction quality.
