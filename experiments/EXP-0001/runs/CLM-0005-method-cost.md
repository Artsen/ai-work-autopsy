# EXP-0001 Run — CLM-0005 synthesis cost

```yaml
experiment: EXP-0001
target: CLM-0005
status: complete
started_at: "2026-09-05"
ended_at: "2026-09-05"

cost_observations:
  source_discovery_time: "not applicable for initial pass; using already-ingested EVDs"
  primary_source_review_time: "already incurred before this run; do not double-count"
  source_record_time: "already incurred before this run; do not double-count"
  evidence_extraction_time: "already incurred before this run; do not double-count"
  claim_synthesis_time: "focused minutes unavailable"
  independent_review_time: "one external GPT-5.6 High run; focused minutes unavailable"
  maintenance_synchronization_time: "focused minutes unavailable"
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
    - "Producer self-critique caught the gap between heterogeneous observed outcomes and a generally reliable prospective allocation method. The frozen claim risked turning `task fit` into hindsight and `competent use` into `use AI where it works` unless allocation remained a testable, revisable hypothesis."
    - "Blind external review caught that `uniform productivity intervention` was too narrow for a packet that materially includes correctness, diagnostic quality, and policy-level outcomes. Final wording changed to broader `effects`."

notes:
  - "Prospective log opened before producer self-critique and external review."
  - "REV-0007 returned revise and identified heterogeneity-not-a-router, circular task-fit, CLM-0002 duplication, and measurement-versus-allocation issues."
  - "EXP-0006 Blind 01 returned revise and independently confirmed the prospective-allocation limit."
  - "The external critic added one novel material outcome-scope correction; repeated confirmation of the allocation concern is not double-counted."
  - "No informed duplicate was run. The one-blind-review burden rule resolved the claim-quality question."
  - "CLM-0005 remained distinct from CLM-0002 after adjudication because it addresses heterogeneous AI effects, cross-setting generalization, and empirical reassessment of deployment rather than only direct-assistance mode."
  - "Focused labor time remains unavailable; elapsed conversation time is not treated as work time."
```

## Rude questions answered

1. **Does the claim establish anything beyond `AI effects differ sometimes`?**  
   Yes, but only after operational narrowing: local success should not be generalized automatically, and deployment should remain an explicit hypothesis that can be tested and revised.

2. **Does heterogeneous performance justify prospective allocation advice, or only measurement and monitoring?**  
   It justifies a limited allocation discipline, not a universal ex-ante router. EVD-0020 provides the strongest direct policy evidence; the rest mostly establish why local testing/reassessment is necessary.

3. **Is `task fit` predictive or post-hoc?**  
   The packet does not establish a generally reliable prospective task-fit classifier. Final wording therefore avoids making `task fit` the operative construct.

4. **Does CLM-0005 add something distinct from CLM-0002?**  
   Yes. CLM-0002 concerns direct assistance versus alternative interaction/allocation modes; CLM-0005 concerns heterogeneous effects and the danger of cross-setting generalization.

5. **Did the external critic find a material problem the producer missed?**  
   Yes: the `productivity` outcome-scope mismatch.

## Cost/value verdict

For this claim, the external call earned its burden.

The useful output was not a second `revise` vote. It was one real claim-boundary correction that the producer review had missed.
