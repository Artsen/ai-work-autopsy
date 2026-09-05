# EXP-0001 Run — CLM-0004 synthesis cost

```yaml
experiment: EXP-0001
target: CLM-0004
status: complete
started_at: "2026-09-05"
ended_at: "2026-09-05"

cost_observations:
  source_discovery_time: "not applicable for initial pass; using already-ingested EVDs"
  primary_source_review_time: "already incurred before this run; do not double-count"
  source_record_time: "already incurred before this run; do not double-count"
  evidence_extraction_time: "already incurred before this run; do not double-count"
  claim_synthesis_time: "completed; focused minutes unavailable"
  independent_review_time: "one blind GPT-5.6 High review completed; focused minutes unavailable"
  maintenance_synchronization_time: "claim, claim index, DEC-0003, workflow, experiment records, and PR updated; focused minutes unavailable"
  human_copy_paste_steps: 1
  fresh_model_calls_requested_from_user: 1
  model_calls_or_token_cost: "not available from product instrumentation"

outcome_observations:
  unsupported_claims_caught: 0
  materially_overstated_claims_caught: 1
  omitted_counterevidence_caught: 0
  stale_state_incidents: 0
  novel_material_errors_found_by_external_review: 0
  novel_minor_wording_sharpenings_from_external_review: 1
  serious_errors_prevented:
    - "Producer self-critique caught that the frozen candidate turned verifier-specific limitations into a broader routing architecture more confidently than the packet directly validates; residual uncertainty, complementary checking/escalation, and cost/consequence of escape are not one common empirically established routing rule across the EVDs."
    - "The claim-synthesis pass prevented DEC-0003's project operating architecture from being restated as though the cited studies proved routing universally superior to every possible fixed hierarchy."

notes:
  - "Prospective log opened during initial CLM-0004 synthesis before producer self-critique and before external review."
  - "The claim re-examined an architecture already accepted in DEC-0003, creating an explicit confirmation-bias risk."
  - "REV-0006 returned revise before external review and distinguished direct verifier findings from practitioner architecture."
  - "Blind 01 required one human copy/paste and one fresh GPT-5.6 High call."
  - "Blind 01 added no novel material defect versus the producer baseline; it added one minor lexical correction (`pass erroneous patches` rather than `certify bad outputs`) and sharpened the universal-hierarchy wording."
  - "Repeated confirmation is not counted as another error prevented."
  - "No informed duplicate was requested, consistent with the burden reduction learned from EXP-0004."
  - "Focused labor time remains unavailable; elapsed conversation time is not treated as work time."
```

## Rude-question answers

### 1. Did we test DEC-0003 or launder it?

The process caught the laundering risk. The final claim is narrower than the accepted decision, and DEC-0003 now explicitly says the full routing architecture is a project policy rather than a universally proven empirical result.

### 2. Does the evidence support routing by property/failure class?

It supports **conditional verifier adequacy** and several local routing mechanisms. The strongest direct failure-specific selection evidence is EVD-0031 with known bias classes. General cross-domain routing remains practitioner synthesis.

### 3. Are oracle adequacy, uncertainty, and cost of escape all empirically supported routing dimensions?

No.

- oracle adequacy is directly motivated in software by EVD-0019;
- calibrated abstention/uncertainty is directly studied in EVD-0030's preference-evaluation regime;
- judge instability is observed in EVD-0033 but is not one calibrated uncertainty score;
- cost of escape is a project risk-engineering principle, not established by this packet.

### 4. Did the blind external critic find a material problem the producer missed?

No.

It independently converged on the material architecture-overreach objections and added one useful but minor wording correction.

## Cost judgment

One blind external critic remains a reasonable ordinary claim-review default for now, but CLM-0004 is a data point **against** assuming it will always add novel material information. Its value here was independent confirmation and wording precision, not discovery of a new material defect.
