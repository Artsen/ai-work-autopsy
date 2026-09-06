# Claim confidence audit v1

Date: 2026-09-06

Issue: #13 — operationalize or replace claim confidence.

## Question

Does the current `confidence: low | medium | high` claim scalar carry a defined, useful project assertion that should be retained and operationalized?

## Current corpus

The project has five canonical claim records. All five are `status: supported` and all five carry `confidence: medium`.

The repository does not define a calibrated mapping from evidence quantity, directness, source quality, reviewer provenance, independence, consistency, generalizability, temporal stability, or any other observable input to `low | medium | high`.

The five claims already preserve uncertainty through more explicit fields:

- claim wording and `scope`;
- `supporting_evidence`, `counterevidence`, and `field_evidence`;
- assumptions and caveats;
- `what_would_change_our_mind`;
- wording-risk flags;
- synthesis and review provenance;
- claim `status` under the accepted Research Integrity V1.2 support-state rules.

## Mechanical consumers

The only current executable consumer found for the claim-level scalar is `tools/claim_index_check.py`, which copies each claim's `confidence` value into the human-facing `research/claims/README.md` table and fails if the duplicated value differs.

Research Integrity does not use claim confidence to determine support, validity, decision acceptance, evidence state, or any other integrity predicate.

Historical experiment/review documents also mention phrases such as `supported at medium confidence`. Those records describe what the project said at the time and should remain historical receipts rather than being rewritten to match a later schema decision.

## Failure modes of keeping the scalar

1. **Pseudo-measurement.** The three-level label looks more calibrated than the repository can justify.
2. **False compression.** Distinct limitations such as weak independence, narrow generalizability, mixed directness, or temporal instability do not collapse cleanly into one ordinal value.
3. **No discriminative value in the current corpus.** All five canonical claims use the same value.
4. **Duplicate synchronization burden.** The current index checker mechanically maintains a value that has no independent executable semantics.
5. **Risk of retrospective rationalization.** Defining thresholds after all five claims already landed at `medium` would invite a rubric designed to explain existing labels rather than a prospectively validated measure.

## Failure modes of replacing it with six scored dimensions

Replacing one unsupported scalar with several ordinal scores would not solve the underlying problem unless each dimension had an operational definition, a reliable input source, and a concrete consumer. The current ledger already records much of the underlying information in prose and typed relationships. A six-axis scorecard would therefore add machinery before demonstrating a decision it improves.

## Smallest defensible change

Remove/demote claim-level `confidence` as an authoritative canonical field rather than inventing a replacement score.

Use claim `status` only for the bounded workflow assertion defined by project policy. Public wording for `supported` should be:

> **Supported at its current wording and scope by the currently reviewed corpus.**

That phrase is deliberately not equivalent to `true`, `proven`, `high confidence`, `replicated`, or `universally established`.

Uncertainty remains explicit in scope, caveats, counterevidence, provenance, review history, and what-would-change-our-mind. If a future consumer needs a particular dimension such as temporal stability or evidence independence, add that dimension only after defining the predicate and the decision it changes.

## Migration boundary

- Remove `confidence` from the claim template and current canonical claim records.
- Remove the Confidence column and confidence synchronization rule from the current claim index.
- Preserve historical experiment/review prose that said `medium confidence`.
- Do not replace the scalar with a composite score or six unlabeled ordinal dimensions.
- Do not change any claim's wording, scope, status, evidence edges, or review provenance as part of this migration.

## Review burden

No new model/API review is required for this bounded deletion. REV-0008 already identified the pseudo-measurement problem, and this change removes unsupported semantics rather than adding a stronger methodological mechanism. The acceptance test is deterministic: confidence stops being canonical/current-state data while every substantive uncertainty-bearing field and claim status remains intact.
