# Support audit — Section 5: Verification is not a magic second opinion

Status: **producer semantic-drift / support audit**

Draft audited: `manuscript/drafts/05-verification-is-not-a-magic-second-opinion-v0.md`

Primary support:

- `research/claims/CLM-0001-second-ai-review-is-not-independence.md`
- `research/claims/CLM-0004-verification-is-routing.md`
- `workflow/VERIFICATION.md`
- EVD-0019 incomplete software-test oracle evidence;
- EVD-0022 multi-agent/debate baseline evidence;
- EVD-0027 / EVD-0028 self-review and critique/generation distinctions;
- EVD-0029 adversarial/debate positive counter-pressure;
- EVD-0030 calibrated abstention/escalation;
- EVD-0031 failure-dependent cross-model auditing;
- EVD-0032 LLM code-review error;
- EVD-0033 judge instability.

Project-method examples also include the project's own blind/informed review receipts and REV-0016 zero-context reader result. Those examples are evidence about **this project's process**, not external proof of a universal review architecture.

## Central thesis

The chapter's warranted core is:

> More review is not automatically more independent or more valid verification. A verifier should be evaluated against the property/failure it is meant to observe and its known limitations; reviewer count, model/provider/session labels, and verifier category do not establish that by themselves.

This combines CLM-0001 and CLM-0004 without collapsing them:

- CLM-0001: procedural separation / extra calls do not establish independent scrutiny or improved accuracy;
- CLM-0004: verifier type does not determine verifier validity.

## Section-by-section audit

### Another call ≠ another line of defense

Supported by CLM-0001.

The prose correctly preserves both directions:

- same-model/fresh-session/multi-agent review can share failures or add little;
- extra review can still add value through different evidence, failure sensitivity, stochastic repetition, calibration, or adversarial setup.

No claim of measured statistical independence is introduced.

### Different logo / model family

The safe claim is structural:

> model/provider/session difference is provenance, not proof of error independence.

The V0 draft includes possible reasons two systems may still fail similarly. Those examples should remain illustrative rather than asserted mechanisms. In V1, remove the unnecessary training-data-overlap example and keep the directly relevant shared-premise/shared-evidence/shared-framing possibilities.

The converse — same-model repetition may still add value — is explicitly preserved in CLM-0001's caveats.

### Deterministic checks

Directly supported by EVD-0019 / CLM-0004.

The prose does **not** argue deterministic checks are bad. It says objective execution can be bounded by an incomplete oracle.

`Passing a test proves that you passed that test` is reader-facing shorthand for the narrower evidence-supported point that passing the benchmark's original tests did not establish semantic correctness of erroneous patches when test coverage was insufficient.

### Human review

The chapter deliberately does not make `human` the universal final verifier.

The current ledger does not establish human review as a cross-domain gold standard. The examples of human misunderstanding, skimming, anchoring, and checking the wrong property are presented as plausible workflow risks / project experience, not quantified external results.

The warranted practitioner conclusion is allocation-oriented: spend human attention where judgment still matters and cheaper valid checks cannot settle the property.

### Property/failure-first checking

This is primarily the project's operating architecture (`workflow/VERIFICATION.md`), motivated by CLM-0004.

Examples are illustrative mappings:

- schema -> parser/schema validation;
- executable behavior -> tests;
- evidentiary support -> primary-source comparison;
- architecture ambiguity -> targeted judgment.

Do **not** present this as a taxonomy proven by one study.

### Failure-dependent reviewer effectiveness

Directly supported by EVD-0031 / CLM-0004.

The prose accurately says reviewer effectiveness varied by the tested failure category and that a selector calibrated to known bias types beat the strongest fixed auditor in that setting.

The examples of code/citation/premise reviewer specialization are explanatory hypotheticals; they should not be mistaken for measured comparisons in EVD-0031.

### Stability versus correctness

Supported by EVD-0033's evidence role.

The draft correctly distinguishes:

- repeated agreement / stability;
- factual correctness / verifier validity.

It does not claim aggregation is useless; it says aggregation can address variance without proving semantic truth.

### Abstention/escalation

Directly supported in one evaluation regime by EVD-0030.

The draft preserves the scope boundary:

- calibrated judges could abstain/escalate uncertain preference judgments under the studied risk target;
- this does not establish one universal escalation mechanism or destination.

`I don't know can be a routing signal` is practitioner synthesis, not a claim that every domain has a calibrated uncertainty score.

### Verification is routing, not a staircase

Critical architecture boundary preserved.

The draft explicitly states:

- the evidence supports the narrower verifier-adequacy principle;
- the broader complementary-check / escalation / residual-risk architecture is **project engineering policy informed by evidence**;
- the studies do not prove the exact architecture universally optimal.

The six-item list is explicitly labeled implementation policy, not a universal stage model.

### Marginal value of an extra reviewer

Supported as a measurement direction from CLM-0001 / EXP-0002:

- additional errors caught;
- shared misses;
- added false positives;
- adjudication burden / cost.

The text does not pretend the current literature already supplies one general reviewer-selection function.

### Project self-example

The chapter says adversarial reviews found real wording/scope/method issues and REV-0016 found reader-calibration problems.

Supported as project-method history.

This is not used as external evidence that AI review improves accuracy generally.

## Risks checked

### Independence overclaim

Controlled.

The prose repeatedly distinguishes procedural separation from epistemic/statistical independence and explicitly avoids treating separate project runs as independent confirmations.

### Deterministic-check straw man

Controlled.

The text praises deterministic checks and limits the criticism to oracle completeness / property coverage.

### Human-as-gold-standard substitution

Controlled.

The text does not replace `AI reviewer` with `human reviewer` as universal authority.

### Architecture overclaim

Controlled.

`Verification is routing` remains project policy rather than literature theorem.

### Failure-specialization overgeneralization

Controlled if explanatory examples remain visibly hypothetical. EVD-0031 concerns known tested bias/failure categories, not a complete real-world latent-failure router.

### Training-overlap speculation

Needs revision.

The V0 line suggesting cross-provider systems may share failure because they are trained on overlapping data is plausible but unnecessary to the claim and not established by the bounded evidence packet. Remove it from the reader-facing proof chain.

### Framework smuggling

Controlled.

The six-item verification policy is explicitly called an implementation policy and given a falsification/overhead condition (`if it adds review theater rather than error detection, change it`).

## Audit result

**PASS WITH ONE REVISION REQUIRED.**

Required before merge:

- remove unsupported training-data-overlap speculation from the `different logo` section.

After that revision, the chapter remains inside CLM-0001 / CLM-0004 and clearly separates empirical claim boundaries from the project's broader verification architecture.

No new empirical claim is required.

After this section lands, there will be enough substantive reader-facing prose to justify one **bundled** zero-context reader test spanning Sections 2, 3, 5, and 6. That review should evaluate continuity, redundancy, perceived thesis, ideological balance, and whether the four evidence-heavy chapters accidentally create a new hidden framework.
