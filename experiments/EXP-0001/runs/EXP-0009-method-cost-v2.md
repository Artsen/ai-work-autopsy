# EXP-0001 V2 Run — EXP-0009 framework-blind evidence selection

```yaml
experiment: EXP-0001
protocol_version: v2
target: "EXP-0009 framework-blind evidence-selection stress test"
status: complete
opened_at: "2026-09-06T16:13-04:00"
closed_at: "2026-09-06T17:33-04:00"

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

human_time_sessions:
  - phase: "live_execution_pre_bridge"
    measurement: prospective_stopwatch
    seconds: 1.4
    minutes: 0.023333
    note: "Active user command/setup time only; timer stopped before API wait."
  - phase: "live_execution_post_bridge"
    measurement: prospective_stopwatch
    seconds: 3.1
    minutes: 0.051667
    note: "Active user git/status/commit/push bridge time after API completion."

model_tool_cost_events:
  - component: "blind_inductive_clustering"
    run_id: "20260906T212012Z-adf6e1fc"
    model: "gpt-5.6-sol"
    service_tier: "default"
    input_tokens: 22678
    cache_write_tokens: 22675
    cached_tokens: 0
    output_tokens: 15288
    reasoning_tokens_within_output: 6647
    web_search_calls: 0
    wall_clock_seconds: 246.35
    published_list_price_estimate_usd: 0.419147
  - component: "blind_external_discovery"
    run_id: "20260906T212012Z-adf6e1fc"
    model: "gpt-5.6-sol"
    service_tier: "default"
    input_tokens: 124104
    cache_write_tokens: 5209
    cached_tokens: 0
    output_tokens: 21041
    reasoning_tokens_within_output: 8872
    web_search_calls: 14
    wall_clock_seconds: 398.04
    published_list_price_estimate_usd: 1.062445
  - component: "astra_preflight"
    state: cost_unknown
    note: "Astra was used for the deterministic local preflight because local checkout execution was required; no provider charge was supplied, so cost is not estimated."
  - component: "chatgpt_orchestrator_analysis"
    state: cost_unmetered_here
    note: "ChatGPT product/tool usage is not converted into an invented API-equivalent dollar cost."

pricing_basis:
  checked_at: "2026-09-06"
  source: "https://developers.openai.com/api/docs/pricing"
  model_standard_short_context_usd_per_1m:
    input: 4.00
    cache_write: 5.00
    output: 20.00
  web_search_usd_per_1000_calls: 10.00
  note: >
    Estimates use contemporaneous published list pricing and recorded usage, not an invoice. Cache-write tokens are priced
    at the published cache-write rate; web-search tool calls are added separately. Both requests remained below the published
    long-context pricing threshold on input tokens.

mechanical_burden:
  manual_copy_paste_transfers:
    state: measured
    count: 2
    note: "One bounded Astra preflight handoff and one direct PowerShell live-execution block."
  user_command_blocks:
    state: measured
    count: 2
  planned_external_model_calls:
    state: measured
    count: 2
  completed_external_model_calls:
    state: measured
    count: 2
  replacement_or_retry_calls:
    state: known_zero
    count: 0
  methodology_sync_commits:
    state: measured_at_analysis_commit
    count: 28
    note: "Includes PR #23 setup/freeze/live-result history plus the batched adjudication commit; GitHub per-file write mechanics inflated commit count during setup. Later administrative finalization commits are outside this snapshot."

catch_events:
  - id: "CATCH-EXP0009-01"
    component: "sanitized_corpus_generation"
    materiality: material
    kind: methodology_self_catch
    self_induced_methodology_defect: true
    description: >
      Pre-execution inspection caught that an earlier blind-corpus design exposed canonical EVD/source identifiers and
      project-created interpretive fields. The frozen corpus was changed to opaque blind record/source-family IDs and a
      withheld reversible manifest before any blind result existed.
  - id: "CATCH-EXP0009-02"
    component: "blind_external_discovery"
    materiality: minor
    kind: methodology_self_catch
    self_induced_methodology_defect: true
    description: >
      Prompt review caught language telling the researcher not to infer a hidden project framework, which itself primed the
      existence of such a framework. The priming language was removed before execution.
  - id: "CATCH-EXP0009-03"
    component: "sanitized_corpus_generation"
    materiality: material
    kind: reproducibility_self_catch
    self_induced_methodology_defect: true
    description: >
      The first corpus receipt design depended on mutable git HEAD and would have failed its own post-commit reproduction
      check. Stable builder/input hashes replaced mutable HEAD dependence before the corpus freeze.
  - id: "CATCH-EXP0009-04"
    component: "blind_external_discovery"
    materiality: minor
    kind: validity_rule_self_catch
    self_induced_methodology_defect: true
    description: >
      Discovery JSON formatting was separated from scientific trial validity because web citation rendering can make a useful
      completed research result non-JSON. The frozen validity rule requires a completed response, actual web-search use, and
      source receipts while still requesting JSON.
  - id: "CATCH-EXP0009-05"
    component: "blind_inductive_clustering"
    materiality: material
    kind: substantive
    self_induced_methodology_defect: false
    description: >
      The framework-blind map did not warrant one compact ontology and exposed a coherent critical-thinking/trust/metacognition
      cluster with no single canonical claim counterpart.
  - id: "CATCH-EXP0009-06"
    component: "blind_external_discovery"
    materiality: material
    kind: substantive
    self_induced_methodology_defect: false
    description: >
      Framework-blind discovery surfaced multiple materially relevant studies absent from the reviewed EVD corpus; selected
      candidates survived primary/first-party headline verification and introduced durable-capability, system-level-outcome,
      interface-design, organizational-transformation, synergy, and reversing-heterogeneity evidence.

false_positive_events: []

rework_events:
  - state: observed_time_unknown
    description: >
      Pre-execution methodology defects caused prompt/builder/harness revisions. The existence of the rework is observed, but
      focused rework minutes were not prospectively timed and are not reconstructed from Git or chat timestamps.

stale_state_events:
  - id: "STALE-EXP0009-01"
    state: prevented_before_live_execution
    description: "Mutable-HEAD corpus receipt would have made a frozen historical artifact fail reproduction after commit; fixed before execution."

support_lookup_events:
  - state: unmetered_or_unknown
    description: >
      Post-blind repository lookup and primary-source verification were performed by the orchestrator, but no human focused-time
      stopwatch was running and ChatGPT product/tool cost is not converted into an API-equivalent estimate.

end_summary:
  human_minutes_by_phase:
    live_execution_user_bridge: 0.075
  unknown_human_time_fields:
    - "Human reading/adjudication time was not prospectively timed and remains unknown."
    - "Astra preflight operator time/cost was not supplied and remains unknown."
    - "No focused-time estimate is reconstructed from elapsed conversation or commit timestamps."
  published_list_price_estimate_direct_api_usd: 1.481592
  known_billed_cost_usd: null
  material_novel_catches_by_component:
    sanitized_corpus_generation: 2
    blind_inductive_clustering: 1
    blind_external_discovery: 1
  minor_novel_catches_by_component:
    blind_external_discovery: 2
  false_positive_count: unknown_for_unverified_candidates
  observed_rework_minutes: null
  stale_state_detected_or_prevented: 1
  stale_state_escaped: 0
  counterfactuals_remaining_unknown:
    - "Whether an ordinary informed researcher would have found the same omitted studies during the same period without the blind-discovery protocol."
    - "Whether a different model/order would produce materially different blind clusters."
    - "Whether ingesting the verified candidates will ultimately create new claims rather than only broaden existing ones."
  component_verdicts:
    - component: "sanitized_corpus_generation"
      verdict: "necessary_for_this_blind_test_but_not_general_default"
    - component: "blind_inductive_clustering"
      verdict: "useful_periodic_framework_stress_test_not_routine_claim_step"
    - component: "blind_external_discovery"
      verdict: "high_value_periodic_selection_bias_check"
    - component: "post_blind_comparison_adjudication"
      verdict: "decision_useful_but_human_time_cost_unknown"
    - component: "deterministic_integrity_checks"
      verdict: "keep_low_marginal_burden"
  overall_cost_value_verdict: worthwhile_as_periodic_risk_tiered_stress_test_not_default_pipeline

notes:
  - "Opened before substantive EXP-0009 execution, as required by EXP-0001 V2."
  - "The two live model calls are different task conditions, not independent replications of one another."
  - "Same-model/fresh-session separation is provenance distinction, not evidence independence."
  - "All four pre-execution methodology catches are counted as self-induced complexity, not evidence that the method produced free value."
  - "The direct API list-price estimate is small relative to the setup complexity; the main unmeasured cost is synthesis/maintenance burden, not token spend."
  - "The administrative close timestamp records when the V2 run ledger was finalized; it is not a measurement of focused human work time."
  - "The result argues for a minimum-viable/risk-tiered method: use blind discovery/reclustering at major synthesis transitions, not on every claim."
```
