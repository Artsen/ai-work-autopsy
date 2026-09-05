# EXP-0001 Run — CLM-0003 synthesis cost

```yaml
experiment: EXP-0001
target: CLM-0003
status: active
started_at: "2026-09-05T15:44:00-04:00"
ended_at: null

cost_observations:
  source_discovery_time: "not applicable for initial pass; using already-ingested EVDs"
  primary_source_review_time: "already incurred before this run; do not double-count"
  source_record_time: "already incurred before this run; do not double-count"
  evidence_extraction_time: "already incurred before this run; do not double-count"
  claim_synthesis_time: "in progress; focused minutes unavailable"
  independent_review_time: "blind condition complete; exact focused minutes unavailable"
  maintenance_synchronization_time: pending
  human_copy_paste_steps: 1
  fresh_model_calls_requested_from_user: 1
  model_calls_or_token_cost: "not available from product instrumentation"

outcome_observations:
  unsupported_claims_caught: 0
  materially_overstated_claims_caught: 2
  omitted_counterevidence_caught: 0
  stale_state_incidents: 0
  novel_material_errors_found_by_external_review: 1
  serious_errors_prevented:
    - "Producer self-critique caught that the initial claim risks bundling prompt context, noisy agent state, and persistent memory into one umbrella while implying remedies more strongly than the evidence tests them."
    - "Blind external review sharpened EVD-0025's evidence boundary: agentic degradation is directly observed, while error propagation/overtrust/contaminated routing are proposed mechanisms rather than isolated causal findings. The final claim should not state propagation as though directly established."

notes:
  - "Prospective log opened before CLM-0003 synthesis."
  - "Research Integrity now checks both evidence and claim indexes; manual index drift should be caught by CI rather than rediscovered later."
  - "Focused labor time remains unavailable unless directly observed; do not treat elapsed conversation time as work time."
  - "EXP-0004 keeps objection text primary and category labels secondary after EXP-0003 showed label instability."
  - "Blind 01 required one human copy/paste step and one fresh GPT-5.6 High call."
  - "Three of the blind critic's four material objections substantially overlapped the producer baseline; one materially useful causal-directness sharpening was novel."
  - "Do not double-count repeated confirmation as additional errors prevented."
```

## Rude questions for this run

1. Did the claim machinery stop us from collapsing several different context failure modes into one slogan?
2. Did an external critic find a material problem the producer missed?
3. Did the blind/informed pair justify two more user copy/paste steps?
4. Did the new claim-index check prevent a real synchronization mistake?
