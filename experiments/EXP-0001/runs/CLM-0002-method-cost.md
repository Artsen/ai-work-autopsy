# EXP-0001 Run — CLM-0002 synthesis cost

```yaml
experiment: EXP-0001
target: CLM-0002
status: completed
started_at: "2026-09-05T14:10:00-04:00"
ended_at: "2026-09-05T15:29:00-04:00"

cost_observations:
  source_discovery_time: "not applicable for initial pass; using already-ingested EVDs"
  primary_source_review_time: "already incurred before this run; do not double-count"
  source_record_time: "already incurred before this run; do not double-count"
  evidence_extraction_time: "already incurred before this run; do not double-count"
  claim_synthesis_time: "focused minutes unavailable; elapsed run window includes tool execution and user pauses and is not treated as labor time"
  independent_review_time: "two user-run GPT-5.6 High conditions completed; focused minutes unavailable"
  maintenance_synchronization_time: "small but nonzero; claim README required manual sync; V1.1 eliminated manual EVD backreference edits"
  human_copy_paste_steps: 2
  fresh_model_calls_requested_from_user: 2
  model_calls_or_token_cost: "not available from product instrumentation"

outcome_observations:
  unsupported_claims_caught: 0
  materially_overstated_claims_caught: 2
  omitted_counterevidence_caught: 0
  stale_state_incidents: 1
  novel_material_errors_found_by_external_review: 0
  serious_errors_prevented:
    - "Producer self-critique caught that `interaction intensity` was an unmeasured cross-study construct before the claim was promoted."
  material_wording_corrections:
    - "Removed the singular `the useful unit of design is...` formulation because the studies support allocation/information as important design variables, not a uniquely established abstraction."

notes:
  - "Prospective log started before CLM-0002 synthesis, unlike CLM-0001 where timing was reconstructed too late."
  - "The 79-minute start/end window is not a focused-labor measurement; it includes repository operations and user pauses. Do not turn wall-clock chat duration into a productivity claim."
  - "EXP-0003 deliberately used one matched GPT-5.6 High blind/informed pair instead of duplicating the anonymous/free pair from CLM-0001."
  - "Both external critics independently confirmed the producer's central material objections but did not add a novel material problem. Do not double-count confirmation as additional serious errors prevented."
  - "The typed objection rubric made overlap easier to compare, but category/severity assignments were themselves unstable enough that they should remain annotations rather than metrics."
  - "A stale-state incident was found while closing the run: research/claims/README.md still listed CLM-0001 as proposed after CLM-0001 had been promoted to supported. It was corrected in this branch; the validator does not currently enforce claim-index synchronization."
```

## Rude questions answered

### 1. What meaningful error did the machinery catch?

Two material overstatements were removed before CLM-0002 was promoted:

- the claim treated `interaction intensity` like a studied cross-paper construct when it was not;
- it described allocation/work/information/authority as **the** useful unit of design rather than a supported task-dependent design focus.

The producer self-critique caught both before external review.

### 2. Did the structured external critics catch anything material the producer missed?

**No.**

They independently confirmed and sharpened the same problems, but neither blind nor informed review found a novel material evidence flaw absent from `REV-0004`.

That counts against reflexively running more reviewers. For this claim, the matched pair added audit confidence and evidence-role precision, not a new save.

### 3. What did the user have to do?

- 2 copy/paste steps
- 2 fresh GPT-5.6 High model calls

No anonymous duplicate pair was requested.

### 4. Did bookkeeping create bookkeeping?

Two opposite examples appeared:

- **good:** Research Integrity V1.1 meant no manual EVD -> claim reverse-link edits were required;
- **bad:** the human-facing claim README had drifted and still showed CLM-0001 as `proposed`.

The latter is a real stale-state incident and should become a deterministic follow-up rather than a recurring manual chore.

## EXP-0001 implication

This run is mixed evidence for the full methodology.

The source/EVD/claim discipline materially improved the final wording. The producer self-critique earned its keep. The external matched pair did **not** discover a new material problem, although it independently validated the revision and made evidence roles easier to inspect.

So the lesson is not `more review layers = better`.

It is closer to:

> **Keep the review layer that catches something. Make redundant layers prove their marginal value.**
