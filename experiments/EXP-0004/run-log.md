# EXP-0004 Run Log

## Pilot target

- Claim: `CLM-0003`
- Date started: 2026-09-05
- External reviewer configuration: GPT-5.6 High reasoning
- Fixed blind stimulus: `experiments/EXP-0004/stimuli/blind-v1.md`
- Fixed informed appendix: `experiments/EXP-0004/stimuli/informed-appendix-v1.md`

| Condition | Status | Prior project reasoning visible? | Verdict | Result |
|---|---|---:|---|---|
| Producer self-critique | complete | yes | revise | `reviews/REV-0005-clm-0003-producer-self-critique.md` |
| Blind 01 | complete | no | revise | `experiments/EXP-0004/results/blind-01-gpt-5.6-high.md` |
| Informed 01 | complete | yes, controlled appendix only | split | `experiments/EXP-0004/results/informed-01-gpt-5.6-high.md` |

## Producer baseline

Material concerns already on record before external review:

- prompt context and persistent memory are distinct experimental objects;
- EVD-0024/EVD-0025 are dependent findings from one source;
- the studies establish failure modes more directly than they validate specific context-management remedies;
- `bad/noisy/stale context can hurt` must not become `more context hurts`;
- the umbrella may cross GROUND/COMPOUND/VERIFY boundaries rather than support one neat framework box.

## Blind result

The blind critic independently confirmed the umbrella/transfer/remedy/quantity concerns and added one useful material sharpening absent from the producer baseline:

> The frozen wording `noisy state propagated through agentic steps` makes a reported explanatory interpretation sound more directly experimentally isolated than the packet warrants.

That criticism triggered a real wording change.

## Informed result

The informed critic preserved the same underlying criticism even though the controlled appendix explicitly supplied the producer's preferred `agentic scaffolding can propagate noisy state` interpretation.

It separated observed degradation from the authors' proposed propagation/overtrust/routing mechanisms rather than inheriting that wording uncritically.

It downgraded the objection from `material` to `minor`, reinforcing that materiality/category labels are less stable than the underlying criticism.

The informed critic's `split` verdict did not reveal a novel evidentiary defect; it recommended a cleaner structural separation between empirical sub-findings and the higher-level synthesis.

## Final adjudication

See `experiments/EXP-0004/adjudication/final.md`.

Canonical result:

- revise the frozen claim;
- retain one abstract CLM rather than creating three bookkeeping claims;
- explicitly keep the empirical objects/failure modes distinct;
- remove `project state` transfer language from the evidence-level claim;
- describe EVD-0025's observed degradation without asserting one isolated causal propagation mechanism;
- map design concerns to relevant failure modes rather than presenting one validated remedy bundle.

## Experimental discipline

The matched pair is complete. No anonymous/free duplicate is needed.

Compare underlying objection propositions before comparing labels. This run is another example where verdict labels (`revise` vs `split`) exaggerate the substantive difference between critics.
