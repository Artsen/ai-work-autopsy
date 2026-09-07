# EDIT-0001 — cross-chapter reader/Humanizer semantic-drift audit

Status: **PASS — style/structure changed; substantive claim boundaries preserved**

Scope:

- Section 2 — `02-framework-we-wanted-to-be-true-v0.md`
- Section 3 — `03-configuration-is-a-hypothesis-v0.md`
- Section 5 — `05-verification-is-not-a-magic-second-opinion-v0.md`
- Section 6 — `06-success-can-answer-wrong-question-v0.md`
- `VOICE.md`

Inputs:

- REV-0017 zero-context bundle-reader adjudication;
- each section's existing support audit;
- canonical CLM / EVD / DEC records referenced by those audits;
- `blader/humanizer` v3.0.0 patterns as a style-lint/selective-rewrite lens;
- project voice rules.

No live Humanizer model/agent run was used. The pattern set was applied editorially. No new empirical evidence was introduced.

## Global changes

The revision deliberately reduced several repeated model-default shapes:

- `not X, but Y` / negation-then-correction chains;
- defensive strings of `this does not prove...` caveats when one scoped sentence could carry the same boundary;
- one-line dramatic closers that repeated the previous paragraph;
- staged objections and repeated `there is an obvious temptation...` setups;
- repeated jokes about frameworks, consultants, LinkedIn, diagrams, and numbered lists;
- multiple bold slogans competing for the same chapter conclusion;
- repeated exposition of the same study in Sections 3 and 6.

The edit **did not** apply Humanizer rules mechanically. Meaningful contrasts, necessary scope limits, first-person self-implication, and short paragraphs were retained where they still carried information or voice.

## Semantic invariants checked

No revision may silently change:

- factual meaning;
- certainty;
- causality;
- quantitative claims;
- scope;
- attribution;
- material caveats.

### Section 2 — framework autopsy

Canonical basis remains the framework kill criteria, Framework Autopsy V1, DEC-0009, and EXP-0009 correspondence/unblinding.

Preserved:

- the five-verb framework was once the project organizing model;
- explicit kill criteria predated its retirement;
- collaboration lost peer-stage status because allocation/configuration evidence did not support a universal collaboration stage;
- Ground/Compound boundaries became operationally muddy as state/context/freshness/provenance problems overlapped;
- verification behaved cross-cutting rather than as a late stage;
- the arrow-chain became difficult to defend;
- producer and blind autopsy runs were separate receipts, not independent empirical confirmations;
- the old framework was retired before EXP-0009;
- proposed replacement compressions were not canonized;
- EXP-0009 did not restore the five verbs or justify a compact replacement;
- fifteen blind clusters are not treated as fifteen true categories.

Changed presentation:

- EXP-0009 mechanics/counting detail was compressed;
- the failed framework is now explicitly described as project **intellectual history/process record**, not substantive empirical evidence;
- repeated `this is not a framework` defenses were reduced to one clear distinction between editorial organization and empirical ontology.

No new empirical claim introduced.

### Section 3 — configuration

Canonical basis remains CLM-0002 and relevant CLM-0005 boundaries, with Vaccaro, fact-checking, radiology, P&G, and legal assistance-design evidence.

Preserved:

- `human + AI` covers materially different configurations/interventions;
- augmentation and synergy are different comparisons;
- Vaccaro's pooled result improved on human-alone while underperforming the stronger standalone actor on average;
- heterogeneous tasks and some successful synergy cases prevent an AI-only universal conclusion;
- fact-checking selective automation captured essentially all measured value of the more assistive policy in that setting;
- radiology AI predictions did not improve average assisted-radiologist diagnostic quality in the represented experiment;
- positive direct-assistance evidence remains visible through P&G;
- legal highlighting versus summaries remains evidence that assistance form can matter;
- no universal routing algorithm or `less interaction is better` rule is asserted.

Changed chapter job:

- removed duplicate development of later-unaided learning, peer-support, and worker-heterogeneity examples that belong more naturally in Section 6 or other later synthesis;
- defined `configuration` and `assistance design` explicitly enough for reader continuity without claiming a universal taxonomy;
- made the chapter own the **intervention and comparator** side of the argument.

No claim-strength increase.

### Section 5 — verification

Canonical basis remains CLM-0001, CLM-0004, EVD-0019, EVD-0022, EVD-0027 through EVD-0033, and the project's `VERIFICATION.md` operating policy.

Preserved:

- another model/reviewer call does not by itself establish independent scrutiny;
- same-model repetition can still add value;
- deterministic checks remain strongly favored where the oracle is valid;
- EVD-0019 supports the bounded point that erroneous patches can pass incomplete deterministic tests;
- humans are not installed as universal final verifiers;
- verifier effectiveness can vary by failure category;
- judge stability and correctness remain different properties;
- calibrated abstention/escalation remains scoped to its studied regime;
- `verification is routing, not a staircase` remains project engineering policy informed by evidence, not a universally proven architecture.

Changed presentation:

- merged the redundant `another call` and `different logo` ideas;
- shortened serial treatment of verifier categories;
- added a direct bridge: verification asks whether an artifact/claim satisfies a property; deployment evaluation asks whether the arrangement produces the decision-relevant outcome.

No new hierarchy or universal verifier router introduced.

### Section 6 — success/outcomes

Canonical basis remains CLM-0005, CLM-0006, CLM-0007 and the Bastani, Brynjolfsson, Doshi & Hauser, Microsoft 365 Copilot, and cross-population heterogeneity evidence already audited for the chapter.

Preserved:

- assisted performance does not by itself establish later unaided capability;
- Bastani's unrestricted-GPT assisted gains coexisted with worse later unassisted exam performance versus control;
- the guardrailed tutor avoided the same penalty without producing a positive later unassisted effect over control;
- Brynjolfsson remains counter-pressure suggesting some workplace learning/retention may occur;
- individual/local improvement does not automatically establish collective/organizational improvement;
- Doshi & Hauser preserve the higher-rated-story / greater-similarity divergence;
- Copilot local email-time reductions are not promoted into proven organization-level transformation;
- population heterogeneity remains conditional, with no universal novice/expert direction;
- negative AI claims receive the same scope discipline as positive ones.

Changed chapter job:

- removed detailed repetition of the legal assistance-design example and instead cross-references Section 3 for intervention definition;
- made Section 6 own **outcome, level, population, comparator, and time horizon**;
- explicitly distinguishes deployment/outcome evaluation from artifact/property verification;
- retained the bounded success-claim template because REV-0017 identified it as one of the most useful passages.

No claim-strength increase.

## Humanizer-specific audit

Patterns reduced materially across the bundle:

1. **Not-X-but-Y staging:** reduced, but retained when the negative half carries an actual scope boundary.
2. **One-line closers / dramatic fragments:** reduced; short paragraphs remain where they are deliberate voice rather than repeated template.
3. **Sayings that sound deep:** competing aphorisms reduced; each chapter now has fewer summary slogans.
4. **Staged run-ups / arguing with no one:** reduced, especially repeated preemptive anti-AI/pro-AI rebuttals.
5. **Forced repeated rhythm:** more ordinary expository paragraphs introduced.
6. **Formatting-by-rule:** lists remain where they encode real distinctions rather than decorative completeness.

Humanizer's default no-dash rule was **not** adopted as a universal constraint. Project voice takes precedence; punctuation is edited for repetition, not sanitized by rule.

## REV-0017 criticisms addressed

- Sections 3/6 overlap: **addressed** through chapter ownership and removal of repeated evidence exposition.
- verification vs outcome evaluation bridge: **addressed** explicitly in both Sections 3/5/6.
- caveat fatigue: **reduced** without deleting material scope limits.
- hidden-framework smell: **reduced** by one explicit editorial-structure/ontology distinction rather than repeated denials.
- Section 2 procedural weight: **reduced**.
- Section 5 repetition: **reduced**.
- terminology bridge: **added**.
- project autobiography: **reduced to process-history role**.
- bounded worked example: **still open for a later manuscript section**, not required for this style pass.

## Result

**PASS.**

The V2 drafts are meaningfully different in rhythm, duplication, and chapter ownership while preserving the factual and epistemic boundaries of the V1 drafts.

No additional paid reader call is warranted immediately. The next useful test should come after more manuscript structure exists or after a later edit materially changes the argument, not merely because the style pass occurred.
