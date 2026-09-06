# EXP-0001 V2 Run — EXP-0009 framework-blind evidence selection

```yaml
experiment: EXP-0001
protocol_version: v2
target: "EXP-0009 framework-blind evidence-selection stress test"
status: active
opened_at: "2026-09-06T16:13-04:00"
closed_at: ""

run_boundary:
  included:
    - "EXP-0009 protocol/stimulus design after this record was opened"
    - "deterministic construction and validation of a framework-scrubbed reviewed-EVD corpus"
    - "one fresh stateless blind inductive-clustering call over the frozen corpus"
    - "one fresh stateless framework-blind web-discovery call from the core research question"
    - "post-blind comparison/adjudication against the canonical claim/evidence state"
    - "repository synchronization and deterministic integrity checks caused by this experiment"
  excluded_sunk_work:
    - "REV-0008 identification of the upstream selection-bias gap"
    - "Issue #12 creation"
    - "DR-0001/DR-0002 source discovery, ingestion, and adjudication"
    - "EXP-0007 framework autopsy and DEC-0009 framework retirement"
    - "EXP-0001 V2 protocol/template design and PR #22"

cheaper_workflow_baseline:
  frozen_before_execution: true
  description: >
    Continue using the already-reviewed corpus and current canonical claim set, perform an ordinary informed synthesis/check,
    and run deterministic ledger integrity checks, without a framework-blind corpus reclustering pass or a fresh external
    literature-discovery pass.
  included_components:
    - "existing reviewed evidence corpus"
    - "ordinary informed synthesis/adjudication"
    - "deterministic repository integrity checks"
  excluded_components:
    - "blind inductive clustering"
    - "framework-blind external discovery"
    - "blind-versus-canonical comparison matrix"

method_components:
  - "sanitized_corpus_generation"
  - "blind_inductive_clustering"
  - "blind_external_discovery"
  - "post_blind_comparison_adjudication"
  - "deterministic_integrity_checks"

human_time_sessions: []

model_tool_cost_events: []

mechanical_burden:
  manual_copy_paste_transfers:
    state: known_zero
    count: 0
  user_command_blocks:
    state: known_zero
    count: 0
  planned_external_model_calls:
    state: measured
    count: 2
  replacement_or_retry_calls:
    state: known_zero
    count: 0
  methodology_sync_commits:
    state: measured
    count: 1

catch_events: []
false_positive_events: []
rework_events: []
stale_state_events: []
support_lookup_events: []

end_summary:
  human_minutes_by_phase: {}
  unknown_human_time_fields:
    - "Any human reading/adjudication time not prospectively timed remains unknown rather than inferred from chat or Git timestamps."
  known_direct_model_tool_cost_usd: null
  material_novel_catches_by_component: {}
  minor_novel_catches_by_component: {}
  false_positive_count: null
  observed_rework_minutes: null
  stale_state_detected_or_prevented: null
  stale_state_escaped: null
  counterfactuals_remaining_unknown: []
  component_verdicts: []
  overall_cost_value_verdict: insufficient_measurement

notes:
  - "Opened before substantive EXP-0009 execution, as required by EXP-0001 V2."
  - "The two planned model calls are different task conditions, not independent replications of one another."
  - "Same-model/fresh-session separation is provenance distinction, not evidence independence."
  - "No retrospective focused-time reconstruction is authorized."
```
