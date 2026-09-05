# EXP-0001 Run — CLM-0005 synthesis cost

```yaml
experiment: EXP-0001
target: CLM-0005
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
    - "Producer self-critique caught the gap between heterogeneous observed outcomes and a generally reliable prospective allocation method. The frozen claim risks turning `task fit` into hindsight and `competent use` into `use AI where it works` unless allocation remains a testable, revisable hypothesis."

notes:
  - "Prospective log opened before producer self-critique and external review."
  - "REV-0007 returned revise and identified heterogeneity-not-a-router, circular task-fit, CLM-0002 duplication, and measurement-versus-allocation issues."
  - "This claim risks duplicating CLM-0002 and turning observed heterogeneity into a post-hoc `choose wisely` tautology."
  - "Per EXP-0005, ordinary claim-quality review continues with one fresh blind external critic unless a concrete reason justifies more."
  - "One blind external review is now requested; human_copy_paste_steps remains zero until the user actually performs it."
  - "Focused labor time remains unavailable; elapsed conversation time is not treated as work time."
```

## Rude questions for this run

1. Does the claim establish anything beyond `AI effects differ sometimes`?
2. Does heterogeneous performance justify prospective allocation advice, or only measurement and monitoring?
3. Is `task fit` a predictive concept or a label applied after success/failure is already known?
4. Does CLM-0005 add something genuinely distinct from CLM-0002?
5. Does the external critic find a material problem the producer misses?
