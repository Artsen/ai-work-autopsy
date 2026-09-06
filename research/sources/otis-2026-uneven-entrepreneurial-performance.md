# Source — The Uneven Impact of Generative Artificial Intelligence on Entrepreneurial Performance

```yaml
id: otis-2026-uneven-entrepreneurial-performance
title: "The Uneven Impact of Generative Artificial Intelligence on Entrepreneurial Performance: Evidence from a Field Experiment in Kenya"
authors:
  - Nicholas G. Otis
  - Rowan Clarke
  - Solène Delecourt
  - David Holtz
  - Rembrand Koning
published: "2026"
type: empirical-study
status: candidate

provenance:
  canonical_url: "https://doi.org/10.1287/mnsc.2024.06909"
  doi: "10.1287/mnsc.2024.06909"
  retrieved_at: "2026-09-06"
  local_archive: "No local byte archive. Reviewed against the published Management Science/eScholarship record plus author/institutional manuscript surfaces from Harvard Business School, Columbia Business School, and UC Berkeley Haas."
  sha256: ""
  source_version: "Management Science journal publication (2026); final-result wording cross-checked against current Berkeley Haas/eScholarship record"
  artifact_status: externally-available
  license: "Journal/working-paper copyright applies; metadata and original paraphrase only."

review_provenance:
  registered_by:
    actor: model
    model: "GPT-5.6 Sol"
    run_id: "issue-24-chatgpt-source-intake-20260906"
    registered_at: "2026-09-06"
  primary_source_checked: true
  checked_against_fingerprint: ""
  reviews:
    - actor: model
      model: "GPT-5.6 Sol"
      run_id: "issue-24-chatgpt-source-intake-20260906"
      blind_to_prior_reasoning: false
      criteria: "Primary/author-source identity, version consistency, experimental scope, subgroup-result wording, and mechanism caveats."
      result: pass
      reviewed_at: "2026-09-06"

summary: >
  Reports a randomized field experiment with Kenyan entrepreneurs given access to a GPT-4-powered business assistant.
  The published version reports no statistically distinguishable average treatment effect on firm revenues/profits, but
  substantial heterogeneity by baseline business performance: lower-performing entrepreneurs did worse while higher-performing
  entrepreneurs may have benefited. The final paper attributes the differential pattern more to which advice entrepreneurs
  selected and implemented than to differences in questions asked or advice supplied.

method:
  sample: "640 Kenyan entrepreneurs in the author working-paper description; the published study is the same field experiment."
  design: "Randomized field experiment; treatment received a GPT-4-powered business assistant via WhatsApp, with business performance tracked over multiple survey waves."
  measures: "Small-business revenues and profits / performance index; heterogeneous treatment effects by baseline performance; interaction/advice-selection analyses."
  important_limitations:
    - "The headline average result is a failure to reject a null average treatment effect, not proof of exactly zero effect."
    - "High/low-performer subgroup estimates are heterogeneous-effect/subsample results and should not be generalized into a universal worker-skill moderator."
    - "The setting is Kenyan microenterprise advice involving open-ended business decisions, not ordinary office knowledge work."
    - "The final 2026 publication/revised manuscript differs from the early December 2023 working paper in exact subgroup estimates and in mechanism framing; EVDs below use the final published/revised wording rather than silently mixing versions."
    - "The implementation-selection analysis is suggestive about mechanism and does not by itself identify a universal causal pathway from baseline ability to AI benefit."

claims_supported: []
claims_weakened: []
useful_quotes: []

what_it_establishes:
  - "In this randomized field setting, access to the AI business assistant did not yield a statistically distinguishable positive average effect on revenues/profits."
  - "Treatment effects differed materially by baseline business performance, with lower performers doing worse and higher performers potentially benefiting."
  - "The published analysis points to advice selection/implementation, rather than merely asking different questions or receiving different advice, as an important explanation for the heterogeneity."
what_it_does_not_establish:
  - "That AI generally harms low-skilled workers or generally benefits high-skilled workers."
  - "That the average treatment effect is exactly zero."
  - "That baseline ability alone causally determines whether AI helps."
  - "That advice-selection/implementation is the only mechanism behind heterogeneous AI effects."

used_in: []
candidate_evidence:
  - EVD-0100
  - EVD-0101
  - EVD-0102
notes:
  - "EXP-0009 surfaced this work as omitted from the reviewed EVD corpus; Issue #24 owns downstream intake."
  - "Final-result wording checked against the 2026 Management Science/eScholarship abstract and UC Berkeley Haas journal summary. The HBS/Columbia author manuscript establishes the 640-participant randomized WhatsApp design but earlier versions report somewhat different subgroup magnitudes/mechanism language."
```
