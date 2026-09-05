# EXP-0001 — Does the autopsy machinery actually earn its keep?

```yaml
id: EXP-0001
status: planned
title: "Measure the cost and error-prevention value of the research workflow"

question: >
  Does the full source -> evidence -> claim -> review/provenance workflow materially reduce important research errors
  enough to justify its time, maintenance, and cognitive overhead compared with a simpler AI-assisted research workflow?

motivation: >
  The project can become self-defeating if methodological rigor turns into elaborate procrastination. We should not assume
  that more provenance, records, review layers, and context engineering are worth their cost merely because they feel serious.

hypotheses:
  - "The structured workflow will take substantially longer at initial ingestion/synthesis."
  - "It will reduce unsupported or overbroad claims and make later correction cheaper."
  - "Some parts of the workflow will produce little measurable value and should be removed or automated."

metrics:
  cost:
    - source_discovery_time
    - primary_source_review_time
    - source_record_time
    - evidence_extraction_time
    - independent_review_time
    - claim_synthesis_time
    - maintenance_synchronization_time
    - model_calls_or_token_cost_when_available
  outcome:
    - unsupported_claim_count
    - materially_overstated_claim_count
    - citation_or_version_error_count
    - later_correction_count
    - time_to_locate_support_for_existing_claim
    - stale_state_incidents
    - reviewer_disagreement_count
    - serious_errors_prevented_before_manuscript

comparison:
  baseline: "A simpler workflow: source collection + direct notes/synthesis + ordinary citations"
  treatment: "Current structured ledger with EVDs, decisions, provenance, adversarial review, and integrity checks"

analysis_plan: >
  Use repeated matched research/synthesis tasks where practical. Record time and errors prospectively rather than relying
  on memory. Treat qualitative high-severity catches separately from raw error counts. If the structured workflow costs much
  more without preventing meaningful errors or reducing later rework, simplify or kill the low-value components.

kill_conditions:
  - "A workflow component repeatedly adds maintenance cost without changing decisions, preventing errors, or improving retrieval."
  - "The full method creates more synchronization failures than it prevents."
  - "Equivalent claim quality can be achieved with a materially simpler process."

related_decisions:
  - DEC-0001
  - DEC-0005
  - DEC-0006
related_claims: []
```

## Important caveat

This will not be a clean laboratory RCT unless we deliberately design one. The repo is first a field case study of its own method. We should be explicit about that and avoid turning "it seemed useful while writing this book" into universal productivity evidence.

## Minimum viable measurement

Before making the process more elaborate, start logging enough data to answer three rude questions:

1. **How much time did the machinery cost?**
2. **What important mistake did it actually catch or prevent?**
3. **Would a cheaper workflow probably have caught the same thing?**

If we cannot answer those, we are not allowed to brag about the methodology yet.
