# EXP-0001 Run — CLM-0002 synthesis cost

```yaml
experiment: EXP-0001
target: CLM-0002
status: active
started_at: "2026-09-05T14:10:00-04:00"
ended_at: null

cost_observations:
  source_discovery_time: "not applicable for initial pass; using already-ingested EVDs"
  primary_source_review_time: "already incurred before this run; do not double-count"
  source_record_time: "already incurred before this run; do not double-count"
  evidence_extraction_time: "already incurred before this run; do not double-count"
  claim_synthesis_time: "in progress; exact focused minutes unavailable"
  independent_review_time: "blind condition complete; exact focused minutes unavailable"
  maintenance_synchronization_time: pending
  human_copy_paste_steps: 1
  fresh_model_calls_requested_from_user: 1
  model_calls_or_token_cost: "not available from product instrumentation"

outcome_observations:
  unsupported_claims_caught: 0
  materially_overstated_claims_caught: 1
  omitted_counterevidence_caught: 0
  stale_state_incidents: 0
  serious_errors_prevented:
    - "Producer self-critique flagged `interaction intensity` as an unmeasured cross-study construct before external review."

notes:
  - "Prospective log started before CLM-0002 synthesis, unlike CLM-0001 where timing was reconstructed too late."
  - "Wall-clock time will be approximate because repository/tool execution and user pauses are mixed into the same conversation. Do not pretend that elapsed chat time equals focused labor time."
  - "EXP-0003 deliberately requests one matched GPT-5.6 High blind/informed pair by default instead of duplicating the anonymous/free pair from CLM-0001."
  - "The blind external critic independently confirmed the producer's central material objections but did not add a novel material issue. Do not double-count confirmation as a second serious error prevented."
  - "The typed objection rubric did make the overlap easier to compare and sharpened the evidence-role boundary for EVD-0011 and the strength of the design-recommendation wording."
```

## Rude questions for this run

1. What meaningful error did the claim/review machinery catch?
2. Did the structured critic protocol catch anything the producer self-critique did not?
3. How many user copy/paste steps did the process demand?
4. Did any bookkeeping exist only to keep bookkeeping synchronized?

If the answer to #1 and #2 is basically "nothing," this run counts against the elaborate method rather than being explained away.
