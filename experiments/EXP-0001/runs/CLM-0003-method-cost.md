# EXP-0001 Run — CLM-0003 synthesis cost

```yaml
experiment: EXP-0001
target: CLM-0003
status: complete
started_at: "2026-09-05T15:44:00-04:00"
ended_at: "2026-09-05; exact focused end time not captured"

cost_observations:
  source_discovery_time: "not applicable for initial pass; using already-ingested EVDs"
  primary_source_review_time: "already incurred before this run; do not double-count"
  source_record_time: "already incurred before this run; do not double-count"
  evidence_extraction_time: "already incurred before this run; do not double-count"
  claim_synthesis_time: "focused minutes unavailable"
  independent_review_time: "two external GPT-5.6 High conditions completed; focused minutes unavailable"
  maintenance_synchronization_time: "low; claim-index consistency is now CI-enforced"
  human_copy_paste_steps: 2
  fresh_model_calls_requested_from_user: 2
  model_calls_or_token_cost: "not available from product instrumentation"

outcome_observations:
  unsupported_claims_caught: 0
  materially_overstated_claims_caught: 2
  omitted_counterevidence_caught: 0
  stale_state_incidents: 0
  novel_material_errors_found_by_external_review: 1
  serious_errors_prevented:
    - "Producer self-critique caught that the initial claim risked bundling prompt context, noisy agent state, and persistent memory into one umbrella while implying remedies more strongly than the evidence tests them."
    - "Blind external review sharpened EVD-0025's evidence boundary: agentic degradation is directly observed, while error propagation/overtrust/contaminated routing are proposed mechanisms rather than isolated causal findings. The final claim no longer states propagation as though directly established."

notes:
  - "Prospective log opened before CLM-0003 synthesis."
  - "Research Integrity now checks both evidence and claim indexes; no manual index drift was rediscovered in this run."
  - "Focused labor time remains unavailable; elapsed conversation time is not treated as work time."
  - "EXP-0004 kept objection text primary and category labels secondary after EXP-0003 showed label instability."
  - "Blind 01 required one human copy/paste step and one fresh GPT-5.6 High call."
  - "Informed 01 required one additional copy/paste step and one fresh GPT-5.6 High call."
  - "The blind critic produced one genuinely useful causal-directness sharpening. The informed critic produced no novel material evidentiary defect, but preserved that criticism despite being shown the producer's preferred propagation framing."
  - "The informed critic changed the top-line verdict from revise to split and downgraded the EVD-0025 objection from material to minor while retaining the same criticism; this is further evidence that verdict/severity labels should not be treated as primary measurements."
  - "Do not double-count repeated confirmation as additional errors prevented."
  - "For future claim-quality review, a blind external critic has shown clearer marginal value than automatically repeating a matched informed critic. Additional informed conditions should have a specific experimental reason rather than becoming ritual."
```

## Rude-question answers

### 1. Did the claim machinery stop us from collapsing several different context failure modes into one slogan?

Yes. The frozen umbrella survived only after dropping real-project transfer language, one-mechanism implications, and the bundled remedy claim. The final CLM keeps the shared principle while preserving distinct empirical sub-findings.

### 2. Did an external critic find a material problem the producer missed?

Yes, narrowly. Blind 01 caught that the EVD-0025 wording converted an authors' mechanism interpretation into language that sounded directly experimentally isolated. That changed the final claim.

### 3. Did the blind/informed pair justify two more user copy/paste steps?

Partly.

The **blind** call earned its keep by finding one novel material sharpening.

The **informed** call did not find another material evidentiary defect. Its value was experimental: it tested whether the producer framing would erase the newly identified mechanism criticism. It did not. That is useful for EXP-0004, but it does not justify making an informed duplicate mandatory for every future claim.

### 4. Did the new claim-index check prevent a real synchronization mistake?

No new stale claim-index incident occurred in this run. That is consistent with the check working, but absence of a failure is not proof that it prevented one. Do not count hypothetical prevented drift as an observed save.

## Method implication

The accumulating pattern is becoming clearer:

> **External review is useful when it exposes a different evidence boundary. More reviewers are not automatically more useful.**

For the next synthesis claims, default to one fresh blind external critic unless there is a concrete reason to run a matched informed condition. Context-contamination research should eventually become its own controlled experiment rather than piggybacking indefinitely on every claim review.
