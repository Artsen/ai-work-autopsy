# AUTO-0001 — human escalation hypothesis

Status: **prototype hypothesis / not a normative human-AI allocation claim**  
Tracks: Issue #61  
Date: 2026-09-07

## Correction to the V0 wording

Earlier AUTO-0001 notes used language close to:

> preserve exactly one mandatory human gate: unresolved material claim adjudication after primary-source inspection and a configured adversarial pass.

That is too easy to misread as a discovered or evidence-backed statement about the correct human role.

The safer and more useful framing is:

> **V0 begins with one default mandatory human gate: unresolved material claim adjudication after primary-source inspection and configured challenge. This is an implementation hypothesis to test, not a claim that material claim adjudication is the universally correct or only place for human intervention.**

The prototype should attempt autonomous execution first and escalate on typed conditions. The benchmark is allowed to move, split, remove, or add human gates.

## Why start there anyway

Material claim adjudication is a reasonable first default because this project repeatedly encountered cases where:

- source inspection was complete enough to expose the disagreement;
- a critic could articulate the strongest objection;
- the remaining question involved scope, synthesis, materiality, or project choice rather than another mechanical lookup;
- accepting, revising, or rejecting the claim changed downstream decisions or prose.

That makes it a useful *prototype pressure point*. It does not make it a universal law.

## Additional typed escalation conditions

V0 should permit human escalation outside the default claim gate when a condition is both material and unresolved by configured automated policy. Candidate conditions include:

```text
source_identity_conflict
source_version_conflict
rights_or_access_ambiguity
primary_source_unavailable
measurement_or_operationalization_conflict
material_counterevidence_dispute
normative_or_policy_choice
high_impact_irreversible_action
repeated_validity_failure
unsupported_publication_widening
```

These are candidate control-plane states, not a final taxonomy.

## What should *not* trigger a human by default

Do not make the user a copy/paste router for ordinary execution.

The engine should normally handle:

- search execution;
- source deduplication/resolution when provider assertions agree sufficiently;
- source fetching;
- locator extraction;
- deterministic schema/integrity checks;
- evidence extraction;
- non-material wording normalization;
- configured retryable operational failures;
- context assembly;
- ordinary report regeneration from already accepted semantic state.

Human attention should be spent where the unresolved state changes meaning, risk, or project direction rather than where the system merely needs another button pressed.

## Benchmark questions

The DR-0002 migration benchmark should record at least:

1. How many times would the V0 default claim gate have paused the historical lineage?
2. Which pauses were actually necessary to reproduce accepted historical state?
3. Which material problems arose earlier than claim adjudication?
4. Could any historical human decision have been resolved by a deterministic rule or better source-resolution policy?
5. Did any automated critic manufacture ambiguity that created unnecessary human work?
6. What downstream state changed after each human decision?

The result may justify a different V1 human-allocation policy.

## Invariant

Human-gate placement is **configuration**, not epistemic authority.

A human decision remains a durable `Decision` / `Adjudication` object with its inputs and downstream effects. Being human does not make the decision automatically correct, independent, or permanent.

This is consistent with the project's broader allocation result: human+AI configuration should be treated as something to test rather than a default label that proves system quality.
