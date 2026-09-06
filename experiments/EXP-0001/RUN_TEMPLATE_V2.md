# EXP-0001 V2 Run — <target>

```yaml
experiment: EXP-0001
protocol_version: v2
target: ""
status: planned | active | complete | abandoned
opened_at: ""
closed_at: ""

run_boundary:
  included: []
  excluded_sunk_work: []

cheaper_workflow_baseline:
  frozen_before_execution: true
  description: ""
  included_components: []
  excluded_components: []

method_components: []

human_time_sessions: []
# Example only; delete before use:
# - phase: review_adjudication
#   state: measured | known_zero | unknown | not_applicable
#   started_at: ""
#   ended_at: ""
#   minutes: null
#   capture_method: stopwatch | directly_timed_session | other
#   note: ""

model_tool_cost_events: []
# Example only:
# - component: blind_review
#   provider_or_tool: OpenAI API
#   model: gpt-5.6-sol
#   calls: 1
#   input_tokens: null
#   output_tokens: null
#   total_tokens: null
#   direct_cost_usd: null
#   cost_state: measured | externally_estimated | fixed_subscription_unallocated | unknown | not_applicable
#   receipt: ""
#   note: ""

mechanical_burden:
  manual_copy_paste_transfers:
    state: measured | known_zero | unknown | not_applicable
    count: null
  user_command_blocks:
    state: measured | known_zero | unknown | not_applicable
    count: null
  planned_external_model_calls:
    state: measured | known_zero | unknown | not_applicable
    count: null
  replacement_or_retry_calls:
    state: measured | known_zero | unknown | not_applicable
    count: null
  methodology_sync_commits:
    state: measured | known_zero | unknown | not_applicable
    count: null

catch_events: []
# Example only:
# - id: CATCH-01
#   criticism_or_failure: ""
#   materiality: material | minor
#   target: ""
#   first_detected_by: ""
#   first_detection_receipt: ""
#   novel_relative_to_prior_components: true | false | unknown
#   change_made: ""
#   cheaper_baseline_would_have_caught: yes | no | unknown
#   counterfactual_basis: ""

false_positive_events: []
# - id: FP-01
#   component: ""
#   criticism_or_alert: ""
#   disposition: unsupported | immaterial | duplicate | already_handled | other
#   adjudication_minutes: null
#   time_state: measured | unknown | not_applicable

rework_events: []
# - id: REWORK-01
#   type: observed_rework_caused | observed_rework_from_detected_failure | avoided_rework_inference
#   description: ""
#   focused_minutes: null
#   time_state: measured | unknown | not_applicable
#   receipt: ""
#   inference_basis: ""

stale_state_events: []
# - id: STALE-01
#   outcome: detected | prevented | escaped
#   description: ""
#   artifact_or_check: ""
#   receipt: ""
#   caused_by_methodology_itself: true | false | unknown

support_lookup_events: []
# Append prospectively if/when later reuse occurs.
# - needed_for: ""
#   focused_minutes: null
#   time_state: measured | unknown
#   resolved_from_ledger: true | false | partial
#   additional_research_required: true | false
#   receipt: ""

end_summary:
  human_minutes_by_phase: {}
  unknown_human_time_fields: []
  known_direct_model_tool_cost_usd: null
  material_novel_catches_by_component: {}
  minor_novel_catches_by_component: {}
  false_positive_count: null
  observed_rework_minutes: null
  stale_state_detected_or_prevented: null
  stale_state_escaped: null
  counterfactuals_remaining_unknown: []
  component_verdicts: []
  overall_cost_value_verdict: earned_measured_burden | did_not_earn_measured_burden | insufficient_measurement | mixed

notes: []
```

## Rules

- Open this record **before** substantive work begins.
- Never backfill focused time from chat/git timestamps.
- `unknown` is not zero.
- Count underlying problems, not repeated reviewer restatements.
- Preserve raw API/tool receipts separately and reference them here rather than copying them into this log.
- Do not force a dollar ROI when human time or counterfactual benefit is materially unknown.
