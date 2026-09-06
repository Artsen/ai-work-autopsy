# CLM-0005 — AI effects are conditional, so deployment should be testable and revisable

```yaml
id: CLM-0005
claim: >
  AI should not be assumed to have uniform effects across tasks, populations, assistance designs, outcomes, or time horizons.
  In the reviewed evidence, neighboring tasks, worker groups, baseline-performance strata, and alternative assistance forms
  produced materially different results. Worker experience or baseline performance did not have a consistent directional
  relationship with benefit across settings. These findings support treating an AI deployment as a task-, population-,
  workflow-, outcome-, and horizon-specific hypothesis that should be tested, measured, and revised rather than assuming
  benefits generalize automatically from another setting. They do not establish a universal worker moderator, allocation
  rule, or method that can always identify the best configuration in advance.
status: supported
scope: >
  Cross-study synthesis from the reviewed management-consulting, customer-support, software-development, entrepreneurship,
  legal-work, mathematics-education, peer-support, professional-writing, fact-checking, and radiology evidence represented
  by the supporting EVD set below. The empirical outcomes include speed, throughput, quality, correctness, diagnostic quality,
  assisted practice, later unaided exam performance, conversational empathy, and policy-level performance. These are not
  treated as one common outcome variable or one latent `AI effect`.

supporting_evidence:
  - EVD-0001
  - EVD-0002
  - EVD-0003
  - EVD-0004
  - EVD-0020
  - EVD-0021
  - EVD-0100
  - EVD-0101
  - EVD-0105
  - EVD-0106
  - EVD-0107
  - EVD-0108
  - EVD-0109
  - EVD-0110
  - EVD-0111
  - EVD-0112
  - EVD-0115
  - EVD-0116
  - EVD-0120
  - EVD-0121
supporting_sources: []
counterevidence: []
field_evidence: []

assumptions:
  - "Heterogeneous effects across tasks, workers, assistance designs, outcomes, and horizons can support a generalization warning without implying one latent variable or one universal allocation algorithm."
  - "A practitioner workflow can make deployment choices explicit and revisable even when the evidence does not provide a generally reliable ex-ante router."

caveats:
  - "EVD-0001 and EVD-0002 come from the same Jagged Frontier study and should not be counted as independent replications."
  - "EVD-0003 involved only 16 highly experienced developers working in familiar mature repositories with early-2025 tools; it does not show AI slows developers generally or that experience caused the slowdown."
  - "EVD-0004, EVD-0106, EVD-0116, and EVD-0121 all show larger gains for lower-experience, lower-baseline, or self-identified-difficulty groups in their own settings, but EVD-0101 shows the opposite directional pattern in entrepreneurship."
  - "Worker experience, skill, baseline performance, and self-identified difficulty are not interchangeable constructs."
  - "EVD-0107 through EVD-0109 show that assistance form mattered within one legal task; they do not establish highlighting as a generally superior interface."
  - "EVD-0110 through EVD-0112 separate assisted practice from later unaided performance in one education setting; immediate task gains and durable capability are not interchangeable outcomes."
  - "EVD-0115 and EVD-0116 concern conversational empathy in peer support, not clinical outcomes or durable skill."
  - "EVD-0120 and EVD-0121 concern short self-contained professional-writing tasks and immediate output, not long-horizon organizational productivity."
  - "EVD-0020 and EVD-0021 directly test allocation/assistance policies in structured fact-checking and radiology settings, not open-ended generative knowledge work."
  - "`tested, measured, and revised` is the project's evidence-informed operating discipline, not a directly measured construct shared by the studies."

what_would_change_our_mind:
  - "Strong cross-domain evidence that AI effects are sufficiently uniform across neighboring tasks, worker groups, assistance designs, outcomes, and time horizons that local testing and reassessment add little practical value."
  - "Evidence that a simple worker characteristic such as experience or baseline performance predicts the direction of AI benefit consistently enough across domains to justify a broadly transferable targeting rule."
  - "Evidence that simple blanket-use policies perform as well as or better than allocation-aware or locally evaluated policies across matched tasks without materially increasing error or cost."
  - "Evidence that explicit measurement/revision adds more overhead than decision value in realistic deployments."

wording_risks:
  causal: false
  quantitative: false
  universalizing: false
  time_sensitive: true

synthesis_provenance:
  actor: mixed
  model: "GPT-5.6 Sol"
  run_id: "REV-0015 adjudication / Issue #24"
  context_pack: "EVD-0001..0004, EVD-0020..0021, Issue #24 EVD-0100..0121 selective families; REV-0015 blind review"
  synthesized_at: "2026-09-06"

reviews:
  - actor: model
    model: "GPT-5.6 Sol"
    run_id: "current producing project conversation"
    blind_to_prior_reasoning: false
    criteria: "producer self-critique against heterogeneity, prospective allocation, task-fit circularity, duplication, and framework fit"
    result: revise
    reviewed_at: "2026-09-05"
  - actor: model
    model: "GPT-5.6 High reasoning"
    run_id: "EXP-0006 blind-01"
    blind_to_prior_reasoning: true
    criteria: "blind evidence audit of frozen CLM-0005 candidate, including prospective-allocation and operationality checks"
    result: revise
    reviewed_at: "2026-09-05"
  - actor: model
    model: "GPT-5.6 Sol"
    run_id: "REV-0015 / 20260906T230043Z-7eae052a"
    blind_to_prior_reasoning: true
    criteria: "Frozen Issue #24 claim-boundary packet; no tools; attack heterogeneity scope, worker-moderator direction, outcomes, horizons, and claim role"
    result: revise
    reviewed_at: "2026-09-06"

used_in: []
last_reviewed: "2026-09-06"
notes:
  - "Issue #24 materially broadens the variables that must remain explicit: assistance form, outcome, time horizon, and baseline/experience direction."
  - "The entrepreneurship result is retained as direct counter-pressure against any simple `lower baseline benefits more` story."
  - "CLM-0002 remains distinct: it concerns direct assistance versus alternative arrangements; CLM-0005 concerns transportability, heterogeneous effects, and empirical reassessment."
  - "CLM-0006 and CLM-0007 are kept separate because temporal assistance-state inference and aggregation-level inference are distinct problems, not merely more moderators."
```

## What changed after Issue #24

The original claim said effects vary across tasks, workers, and workflows. That remains true, but the new evidence makes the word `effects` too easy to flatten.

The corpus now includes different kinds of outcomes that can move differently:

- immediate speed, throughput, and quality;
- correctness and diagnostic quality;
- assisted practice versus later unaided performance;
- conversational empathy;
- policy-level allocation performance.

It also includes opposite worker/baseline patterns. Several studies report larger gains among lower-experience, lower-baseline, or self-identified-difficulty participants, while the entrepreneurship experiment reports the lower-baseline group worsening. The safe synthesis is therefore not `novices benefit more` or `experts benefit more`.

It is:

> **Do not generalize a favorable result as though it were a property of AI in the abstract. Specify the task, population, assistance design, outcome, and time horizon, then measure whether the deployment actually works there.**

That is still not a universal router. It is a refusal to hide scope and outcome choice inside the phrase `AI works`.
