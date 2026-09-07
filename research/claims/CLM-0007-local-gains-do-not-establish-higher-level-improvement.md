# CLM-0007 — Local gains do not by themselves establish collective or organizational improvement

```yaml
id: CLM-0007
claim: >
  Individual or local performance gains do not by themselves establish collective or organizational improvement. In the
  reviewed evidence, AI-assisted writers produced higher-rated individual stories while the set of stories became more
  homogeneous, and enterprise copilot users spent less time on email without a detected broad change in measured task
  quantity or composition. Higher-level outcomes should therefore be measured separately rather than inferred from a
  favorable local result.
status: supported
scope: >
  A narrow aggregation-level non-equivalence claim grounded in three unlike source families: EVD-0113 and EVD-0114 on
  individual creative-output ratings versus set-level similarity; EVD-0103 and EVD-0104 on individual email-time changes
  versus broader measured task quantity/composition in an enterprise field experiment; and EVD-0122 and EVD-0123 on
  repository-level development activity versus PR rework and contributor-level redistribution in one quasi-experimental OSS
  setting. This does not define one common `higher-level outcome`, does not extend to unmeasured system-level welfare, and
  does not claim local gains are irrelevant evidence.

supporting_evidence:
  - EVD-0103
  - EVD-0104
  - EVD-0113
  - EVD-0114
  - EVD-0122
  - EVD-0123
supporting_sources: []
counterevidence: []
field_evidence: []

assumptions:
  - "Three heterogeneous source families can support the narrow inferential rule that a favorable lower-level outcome is insufficient by itself to establish a favorable higher-level outcome."
  - "Collective diversity, organization-level task composition, and project maintenance/burden distribution are distinct outcomes; their common role is to expose aggregation-level inference, not to form one latent construct."

caveats:
  - "EVD-0103 and EVD-0104 are two outcomes from one enterprise source family, EVD-0113 and EVD-0114 are two outcomes from one creativity source family, and EVD-0122 and EVD-0123 are two outcomes from one Xu OSS source family; this is three source families, not six independent replications."
  - "Greater cross-story similarity is a distinct collective outcome but is not by itself proof of reduced welfare, cultural harm, or organizational performance loss."
  - "The enterprise study's failure to detect broad task reorganization does not prove organizational gains are impossible, especially under different adoption, telemetry, coordination, or redesign conditions."
  - "Xu et al. use Copilot programming-language endorsement as the exposure proxy; individual tool use is unobserved, PR rework is a bounded maintenance/technical-debt proxy, and core status is based on pre-treatment contribution volume."
  - "The Xu evidence does not establish that AI universally creates technical debt, that experienced developers are generally harmed, or that burden redistribution is necessarily negative for total project welfare."
  - "Local gains can be relevant evidence for higher-level outcomes; the claim only says they are insufficient by themselves."
  - "The supplied evidence does not directly establish a system-level outcome, so the claim deliberately stops at collective and organizational levels."

what_would_change_our_mind:
  - "Evidence that individual/local performance measures reliably predict the relevant collective or organizational outcomes across the kinds of settings represented here, making separate higher-level measurement add little information."
  - "Matched studies showing that the apparent cross-level divergence disappears once the same outcome construct is measured consistently at both levels."
  - "Evidence that the higher-level measures used here are invalid or unrelated to the intended collective/organizational questions."

wording_risks:
  causal: false
  quantitative: false
  universalizing: false
  time_sensitive: true

synthesis_provenance:
  actor: mixed
  model: "GPT-5.6 Sol"
  run_id: "REV-0015 adjudication / Issue #24; evidence addition REV-0021"
  context_pack: "EVD-0103, EVD-0104, EVD-0113, EVD-0114; REV-0015 P4; EVD-0122, EVD-0123; REV-0021"
  synthesized_at: "2026-09-06"

reviews:
  - actor: model
    model: "GPT-5.6 Sol"
    run_id: "REV-0015 / 20260906T230043Z-7eae052a"
    blind_to_prior_reasoning: true
    criteria: "Frozen Issue #24 claim-boundary packet; no tools; attack aggregation-level inference, construct lumping, and system-level overreach"
    result: revise
    reviewed_at: "2026-09-06"
  - actor: model
    model: "GPT-5.6 Sol"
    run_id: "REV-0021-Xu-targeted-intake-20260907"
    blind_to_prior_reasoning: false
    criteria: "Primary-source check of Xu v3; test whether EVD-0122/EVD-0123 widen CLM-0007, create new technical-debt/expert-harm claims, or only add bounded support"
    result: "support existing wording; add one source family; no new claim"
    reviewed_at: "2026-09-07"

used_in: []
last_reviewed: "2026-09-07"
notes:
  - "REV-0015 rejected the candidate phrase `should not be treated as evidence of` as too absolute; final wording uses `do not by themselves establish`."
  - "REV-0015 also rejected `system-level` as unsupported by the supplied packet; the canonical claim stops at collective and organizational outcomes."
  - "REV-0021 adds Xu et al. as a third source family without changing the canonical claim wording; its maintenance/rework and contributor-burden results remain bounded to the paper's quasi-experimental exposure design and operationalizations."
  - "This remains separate from CLM-0006: CLM-0006 is about assistance-state/time inference, while CLM-0007 is about aggregation-level inference."
  - "Practitioner shorthand: `A local win is not a roll-up.`"
```

## Why this is a separate claim

This claim is about **level of analysis**.

In the creativity experiment, AI assistance improved the average rating of individual stories while the resulting set of stories became more similar to one another. Those are different outcomes at different aggregation levels.

In the enterprise experiment, users saved time on email, but researchers did not detect a broad shift in measured task quantity or composition over the study horizon. Again, the local outcome and the organization-level outcome are not the same measurement.

Xu et al. add a third, different pattern. In Microsoft-owned OSS repositories exposed through Copilot-endorsed programming languages, development activity increased while PR rework also increased, and contributor-level estimates showed development/review work shifting differently across pre-period contribution strata. That source does not establish one net project-welfare result; it reinforces the need to measure output, maintenance burden, and burden distribution separately.

None of these results says the higher-level outcome was necessarily bad. The point is narrower: a favorable result down low does not complete the argument about what happened higher up.
