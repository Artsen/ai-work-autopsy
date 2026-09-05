# EXP-0005 Adjudication — CLM-0004 blind round

## Bottom line

Blind 01 returned `revise`.

Its substantive objections strongly overlap the producer self-critique. The external review did **not** surface a new material evidentiary defect that changes the project beyond what REV-0006 had already identified.

It did provide two useful sharpenings:

1. the frozen phrase `not by a universal hierarchy of verifier types` is better rewritten as **do not assume a universal verifier hierarchy from verifier type alone**;
2. `certify bad outputs` is slightly stronger than EVD-0019's operational result; `pass erroneous patches` is more exact.

The first is a clearer formulation of the producer's existing architecture-overreach objection. The second is a minor wording correction, not a novel material error.

## Objection comparison

### Universal hierarchy rejection

**Blind:** the packet does not establish that every fixed or hierarchical architecture is inferior. A calibrated fixed hierarchy could in principle embody property-specific checks and routing.

**Producer baseline:** the packet makes a fixed hierarchy suspect but does not directly compare the project's full routing architecture against universal fixed ladders.

**Adjudication:** same underlying material criticism. The blind wording is better. The final claim should distinguish:

- evidence against **assuming type-level universal ranking**;
- project choice to use a routing architecture;
- lack of evidence that routing is universally superior to every possible fixed hierarchy.

### Property/failure-sensitive verifier choice

**Blind:** failure/property-sensitive selection is a reasonable synthesis, but the cleanest direct evidence is EVD-0031 with known bias classes; EVD-0019 supports oracle adequacy rather than a general router.

**Producer baseline:** oracle adequacy, known failure-type specificity, calibration/abstention, and stochastic stability are distinct dimensions rather than one empirically operationalized routing variable.

**Adjudication:** same underlying material criticism.

### Complementary checks and escalation

**Blind:** local mechanisms exist, but no study validates the generic end-to-end rule that an insufficient first verifier should trigger a complementary verifier across domains.

**Producer baseline:** general complementary checking/escalation is sensible engineering but stronger than the packet.

**Adjudication:** same underlying material criticism.

### EVD-0019 wording

**Blind:** `certify bad outputs` may imply a stronger formal guarantee than the benchmark tests actually supplied; `pass erroneous outputs` is more exact.

**Producer baseline:** did not isolate this exact lexical issue.

**Adjudication:** valid **minor** sharpening. It changes wording, not claim architecture or status.

### EVD-0032 ground-truth limitation

Both producer and blind critic note that the LLM code-review labels are unit-test-derived and therefore inherit oracle-completeness limitations.

**Adjudication:** overlap; not novel.

## What survives

The evidence supports a narrower claim:

- verifier type alone does not determine verification quality;
- deterministic execution can be objective while the oracle remains incomplete;
- reviewer effectiveness can vary by tested failure type;
- LLM reviewers can have substantial error ceilings in bounded settings;
- a single LLM-judge call can be unstable;
- calibrated abstention/routing can work in at least one selective-evaluation setting;
- therefore verifier adequacy should be evaluated against the property/reference/failure conditions it is intended to establish rather than inferred from verifier category alone.

## What does not survive as an empirical claim

The packet does **not** establish:

- that every fixed hierarchy is inferior;
- that the project's complete routing architecture is universally optimal;
- one common residual-uncertainty score across verifier types;
- that complementary checks always reduce residual error;
- that human review is the universal final escalation target;
- the project's broader cost-of-escape routing policy.

## Decision consequence

`CLM-0004` should be revised and can be promoted to `supported` at medium confidence once the architecture/evidence boundary is explicit.

`DEC-0003` should **remain accepted as a project design decision**, but its record should be amended to distinguish a chosen operating architecture from an empirically proven universal superiority claim.

This distinction matters:

> A decision can be reasonable under incomplete evidence without pretending the evidence proved the decision is uniquely correct.

`workflow/VERIFICATION.md` can keep `Verification is routing, not a staircase` as the project's operating rule, but should label it as architecture informed by evidence rather than a theorem established by the cited studies.

## EXP-0001 value judgment

Blind 01 required one user copy/paste and one fresh external call.

- novel material external errors: **0**
- minor novel wording sharpenings: **1**
- strong confirmation of producer material objections: yes

This supports the new burden rule: one blind critic is adequate for ordinary claim review, but repeated confirmation should not be counted as multiple errors prevented.