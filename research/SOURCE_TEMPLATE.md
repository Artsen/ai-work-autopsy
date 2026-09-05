# Source Record Template

```yaml
id: author-year-short-slug
title: ""
authors: []
published: ""
type: empirical-study | review | vendor-report | framework | article | book | other
status: candidate | reviewed | canonical | rejected

provenance:
  canonical_url: ""
  doi: ""
  retrieved_at: ""
  local_archive: ""
  sha256: ""
  source_version: ""
  artifact_status: archived | externally-available | unavailable | unknown
  license: ""

review_provenance:
  registered_by:
    actor: human | model | mixed | unknown
    model: ""
    run_id: ""
    registered_at: ""
  primary_source_checked: true | false | unknown
  checked_against_fingerprint: ""
  reviews:
    - actor: human | model | mixed | unknown
      model: ""
      run_id: ""
      blind_to_prior_reasoning: true | false | unknown
      criteria: ""
      result: pass | revise | dispute | unknown
      reviewed_at: ""

summary: >
  What this source actually studies or argues.

method:
  sample: ""
  design: ""
  measures: ""
  important_limitations: []

claims_supported: []
claims_weakened: []

useful_quotes:
  - page: ""
    quote: ""
    purpose: ""

what_it_establishes: []
what_it_does_not_establish: []

used_in: []
notes: []
```

## Rules

A source record is not a bibliography entry. It is a compact research packet for future agents and humans.

Always separate:

- what the authors measured;
- what the authors concluded;
- what we infer from it;
- what would be an overclaim.

For vendor research, record conflicts of interest or obvious incentives when relevant. Do not automatically discard vendor research; do not treat marketing copy as independent evidence either.

If the original source is later removed, provenance should still make it possible to establish exactly what was reviewed.

## Version discipline

A title/DOI is not a byte-level version identifier. When we have the source artifact, record a SHA-256 and version/date. When we do not have the bytes, record the strongest available version identifier and say that the artifact fingerprint is unavailable rather than pretending the reference is immutable.

`status` is currently a legacy combined field. Do not infer from `canonical` alone that the artifact has been byte-pinned or independently checked; source-state semantics are under active review.
