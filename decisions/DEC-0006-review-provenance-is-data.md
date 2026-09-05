# DEC-0006 — Review provenance is project data

```yaml
id: DEC-0006
date: 2026-09-05
status: accepted
title: "Record how evidence abstractions were produced and reviewed"

context: >
  A cold adversarial review identified an important hidden-correlation problem: one model/session can read a source,
  create a source record, extract evidence, interpret it, update a literature map, recommend a framework change, and
  later review the resulting claim. Seven artifacts can therefore represent one epistemic event. Existing statuses such
  as reviewed do not say who or what reviewed the record, against which source version, with what context, or whether
  the reviewer was meaningfully independent from the producer.

options_considered:
  - option: "Keep review provenance only in chat history/commit history"
    advantages:
      - no extra fields
    problems:
      - future agents cannot reliably reconstruct the review chain
      - commits identify repository authorship, not the model/context/evidence configuration
  - option: "Require full transcript provenance for every record"
    advantages:
      - maximum auditability
    problems:
      - high overhead
      - privacy/publication problems
      - creates more context than most future tasks need
  - option: "Store compact extraction/review provenance on the record"
    advantages:
      - makes correlated review visible
      - low enough overhead to use routinely
      - does not require publishing every raw conversation
      - supports future integrity checks and experiments
    problems:
      - some historical records will initially have unknown provenance
      - model/product identifiers can be incomplete or change over time

decision: >
  Add compact extraction and review provenance fields to new source/evidence/claim records. Record the actor/model when
  known, date/run/session identifier when available, whether review was blind or exposed to prior reasoning, the source
  version/hash used, and the review result. Historical records may use unknown rather than fabricated precision. Do not
  equate a fresh window with epistemic independence; provenance describes the configuration so independence can be
  evaluated rather than assumed.

why:
  - "Artifact count is not evidence independence."
  - "The project is explicitly studying review architectures, so reviewer configuration is itself research data."
  - "Compact provenance gives future readers receipts without forcing raw private transcripts into Git."

rejected_because: []
supersedes: []
superseded_by: []
related_claims: []
related_sources: []
related_evidence:
  - EVD-0027
  - EVD-0028
  - EVD-0031
  - EVD-0033
related_commits: []
```

## Minimum record when known

```yaml
extraction:
  actor: human | model | mixed | unknown
  model: ""
  run_id: ""
  source_fingerprint: ""
  extracted_at: ""

reviews:
  - actor: human | model | mixed | unknown
    model: ""
    run_id: ""
    blind_to_prior_reasoning: true | false | unknown
    source_fingerprint: ""
    criteria: ""
    result: pass | revise | dispute | unknown
    reviewed_at: ""
```

The schema should stay compact until actual use proves more detail is worth the paperwork.
