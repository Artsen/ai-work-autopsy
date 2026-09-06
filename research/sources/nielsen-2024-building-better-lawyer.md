# Source — Building a Better Lawyer

```yaml
id: nielsen-2024-building-better-lawyer
title: "Building a Better Lawyer: Experimental Evidence That Artificial Intelligence Can Increase Legal Work Efficiency"
authors:
  - Aileen Nielsen
  - Stavroula Skylaki
  - Milda Norkute
  - Alexander Stremitzer
published: "2024"
type: empirical-study
status: candidate

provenance:
  canonical_url: "https://doi.org/10.1111/jels.12396"
  doi: "10.1111/jels.12396"
  retrieved_at: "2026-09-06"
  local_archive: "No controlled local byte archive recorded in this intake. Reviewed against the Wiley version-of-record abstract/full-text surface."
  sha256: ""
  source_version: "Journal of Empirical Legal Studies 21(4), first published 2024-11-17, pp. 979-1022"
  artifact_status: externally-available
  license: "Wiley/Cornell Law School copyright applies; metadata and original paraphrase only."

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
      criteria: "Version-of-record identity, randomized-assistance comparison, time-versus-quality separation, assistance-form specificity, and participant-domain scope."
      result: pass
      reviewed_at: "2026-09-06"

summary: >
  Experimental study with 206 law students completing private-law tasks under different AI-assistance forms. AI-generated
  highlighting reduced completion time by about 30% without a detected reduction in measured quality, while AI-generated
  summaries alone produced no performance change. Providing summaries together with highlighting improved efficiency versus
  no AI, but less than highlighting alone. The study therefore demonstrates that the form of assistance can matter materially,
  not merely whether an AI system is present.

method:
  sample: "206 law students"
  design: "Experiment comparing no AI assistance, AI-generated complaint summaries, AI-generated text highlighting, and combined summary+highlighting conditions."
  measures: "Task completion time and multiple measured legal-work quality indicators in a private-law complaint-analysis setting."
  important_limitations:
    - "Participants were law students, not practicing lawyers."
    - "The task was a bounded private-law exercise involving legal complaints, not the full range of legal practice."
    - "The study compares specific assistance outputs; it is not a test of unrestricted conversational LLM use."
    - "No detected reduction in measured quality does not establish that every relevant dimension of legal quality or downstream legal risk was unchanged."
    - "Two authors were affiliated with Thomson Reuters Labs, which had relevant commercial/legal-AI interests; this is a conflict-of-interest context to preserve rather than a reason to discard the experiment."

claims_supported: []
claims_weakened: []
useful_quotes: []

what_it_establishes:
  - "AI-generated highlighting reduced completion time by roughly 30% without a detected decline in the study's measured quality indicators."
  - "AI-generated summaries alone produced no change in the reported performance metrics."
  - "Combining summaries with highlighting was less efficient than highlighting alone, despite still improving efficiency over no assistance."
what_it_does_not_establish:
  - "That highlighting is the best AI interface for all legal tasks."
  - "That AI summaries are generally useless."
  - "That any form of AI assistance will improve legal work."
  - "That faster completion necessarily improves real-world legal outcomes or client value."

used_in: []
candidate_evidence:
  - EVD-0107
  - EVD-0108
  - EVD-0109
notes:
  - "EXP-0009 surfaced this work as omitted from the reviewed EVD corpus; Issue #24 owns downstream intake."
  - "This source directly tests assistance form/interface rather than treating AI access as one homogeneous intervention."
```
