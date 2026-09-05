# EXP-0001 Run — CLM-0004 synthesis cost

```yaml
experiment: EXP-0001
target: CLM-0004
status: active
started_at: "2026-09-05"
ended_at: null

cost_observations:
  source_discovery_time: "not applicable for initial pass; using already-ingested EVDs"
  primary_source_review_time: "already incurred before this run; do not double-count"
  source_record_time: "already incurred before this run; do not double-count"
  evidence_extraction_time: "already incurred before this run; do not double-count"
  claim_synthesis_time: "in progress; focused minutes unavailable"
  independent_review_time: pending
  maintenance_synchronization_time: pending
  human_copy_paste_steps: 0
  fresh_model_calls_requested_from_user: 1
  model_calls_or_token_cost: "not available from product instrumentation"

outcome_observations:
  unsupported_claims_caught: 0
  materially_overstated_claims_caught: 1
  omitted_counterevidence_caught: 0
  stale_state_incidents: 0
  novel_material_errors_found_by_external_review: 0
  serious_errors_prevented:
    - "Producer self-critique caught that the frozen candidate turns verifier-specific limitations into a broader routing architecture more confidently than the packet directly validates; in particular, residual uncertainty, complementary checking/escalation, and cost/consequence of escape are not one common empirically established routing rule across the EVDs."

notes:
  - "Prospective log opened during initial CLM-0004 synthesis before producer self-critique and before any external review."
  - "The claim re-examines an architecture already accepted in DEC-0003, creating an explicit confirmation-bias risk."
  - "REV-0006 returned revise before external review and distinguished direct verifier findings from practitioner architecture."
  - "Per EXP-0004, ordinary claim-quality review now defaults to one fresh blind external critic rather than a blind/informed pair."
  - "One blind external review has now been requested; human_copy_paste_steps remains zero until the user actually performs it."
  - "Focused labor time remains unavailable unless directly observed; elapsed conversation time is not treated as work time."
```

## Rude questions for this run

1. Are we actually testing DEC-0003, or merely laundering an accepted decision back into a `supported` claim?
2. Does the evidence support routing by property/failure class, or only show that several verifier types have different limitations?
3. Are `oracle adequacy`, `uncertainty`, and `cost of escape` empirically supported routing dimensions or practitioner synthesis?
4. Does one blind external critic catch anything material that the producer misses?
