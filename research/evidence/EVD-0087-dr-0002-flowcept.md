# EVD-0087: Flowcept documents mapping PROV-AGENT provenance into Workflow, Task and Blob/Object record types

```yaml
id: EVD-0087
source_id: dr-0002-flowcept
status: reviewed
intake_status: accepted
adjudication_status: reviewed
type: framework
title: Flowcept documents mapping PROV-AGENT provenance into Workflow, Task and Blob/Object record types
locator:
  pages: []
  section: docs/schemas.rst
  figure_or_table: ''
  anchor_quote: three main record types
  anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup removal;
    case-insensitive matching
  repository_file: docs/schemas.rst
  line_range:
  - 24
  - 44
  commit: c000b10ea49659af6c5821b61918f3893bd46a92
  source_url: https://github.com/ORNL/flowcept/blob/c000b10ea49659af6c5821b61918f3893bd46a92/docs/schemas.rst#L24-L44
  artifact_sha256: fe07ad535da2a12793225dbd78d576143ed8eed913fcccce4f729987ab38911e
source_fingerprint: fe07ad535da2a12793225dbd78d576143ed8eed913fcccce4f729987ab38911e
source_statement: Flowcept documents mapping PROV-AGENT provenance into Workflow, Task and Blob/Object
  record types.
what_was_measured_or_examined: Static targeted reading at the acquired immutable commit; not runtime verification
  or a whole-repository audit.
authors_interpretation: Not separately imported as an established conclusion. The source-statement field
  identifies reported observations or proposed rules; see source for broader interpretation.
our_use: Compare a compact storage projection rather than assuming a full RDF store is required.
scope:
  population_or_domain: provenance/lineage
  task_or_setting: Static targeted reading at the acquired immutable commit; not runtime verification
    or a whole-repository audit.
  model_or_tool: 'Flowcept: runtime provenance for distributed scientific and AI workflows'
  time_context: c000b10ea49659af6c5821b61918f3893bd46a92
caveats:
- The documented mapping does not validate support edges or prove lossless interoperability.
does_not_show:
- Adoption suitability, independent replication, or semantic truth merely from structural validity or
  artifact identity.
source_stated_limitations: []
source_limitation_review: Explicit limitation candidates are linked separately in this source packet;
  empty list means none separately extracted for this proposition, not that the source has no limitations.
candidate_basis: direct
extraction_confidence:
  locator: 'high: local anchor checked'
  scope: 'medium: targeted model extraction pending human/source adjudication'
extraction:
  actor: model
  model: unknown (Codex session; exact backend identity not independently recorded)
  run_id: dr-0002-local-intake-20260906
  source_fingerprint: fe07ad535da2a12793225dbd78d576143ed8eed913fcccce4f729987ab38911e
  extracted_at: '2026-09-06'
reviews:
- actor: model
  model: GPT-5.6 Sol
  run_id: REV-0010
  blind_to_prior_reasoning: false
  source_fingerprint: fe07ad535da2a12793225dbd78d576143ed8eed913fcccce4f729987ab38911e
  criteria: source-bounded evidence adjudication against extracted DR-0002 primary-source corpus
  result: pass
  reviewed_at: '2026-09-06'
related_claims: []
tags:
- DR-0002
- reviewed-evidence
- provenance/lineage
```
