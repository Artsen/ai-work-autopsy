# EVD-0098: The CWLProv BagIt profile requires payload checksums in every manifest and does not permit consumers to assume content-derived filenames

```yaml
id: EVD-0098
source_id: dr-0002-cwlprov
status: reviewed
intake_status: accepted
adjudication_status: reviewed
type: framework
title: The CWLProv BagIt profile requires payload checksums in every manifest and does not permit consumers
  to assume content-derived filenames
locator:
  pages: []
  section: bagit.md
  figure_or_table: ''
  anchor_quote: All checksums of data/ files MUST be included
  anchor_normalization: Unicode NFKC, PDF line-end dehyphenation, whitespace collapse, inline markup removal;
    case-insensitive matching
  repository_file: bagit.md
  line_range:
  - 35
  - 55
  commit: 845196b7c34a965b3c86dd4aaf25eaf1181c4fbc
  source_url: https://github.com/common-workflow-language/cwlprov/blob/845196b7c34a965b3c86dd4aaf25eaf1181c4fbc/bagit.md#L35-L55
  artifact_sha256: 451c8e14fb572dda30e515f44db40ac232ec5a86eb97487444e66035dfe0426b
source_fingerprint: 451c8e14fb572dda30e515f44db40ac232ec5a86eb97487444e66035dfe0426b
source_statement: The CWLProv BagIt profile requires payload checksums in every manifest and does not
  permit consumers to assume content-derived filenames.
what_was_measured_or_examined: Static targeted reading at the acquired immutable commit; not runtime verification
  or a whole-repository audit.
authors_interpretation: Not separately imported as an established conclusion. The source-statement field
  identifies reported observations or proposed rules; see source for broader interpretation.
our_use: Verify inventory content using explicit manifests rather than filenames.
scope:
  population_or_domain: integrity/attestation
  task_or_setting: Static targeted reading at the acquired immutable commit; not runtime verification
    or a whole-repository audit.
  model_or_tool: 'CWLProv: workflow-run provenance profile'
  time_context: 845196b7c34a965b3c86dd4aaf25eaf1181c4fbc
caveats:
- Payload completeness and byte integrity do not show that a reported research conclusion follows.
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
  source_fingerprint: 451c8e14fb572dda30e515f44db40ac232ec5a86eb97487444e66035dfe0426b
  extracted_at: '2026-09-06'
reviews:
- actor: model
  model: GPT-5.6 Sol
  run_id: REV-0010
  blind_to_prior_reasoning: false
  source_fingerprint: 451c8e14fb572dda30e515f44db40ac232ec5a86eb97487444e66035dfe0426b
  criteria: source-bounded evidence adjudication against extracted DR-0002 primary-source corpus
  result: pass
  reviewed_at: '2026-09-06'
related_claims: []
tags:
- DR-0002
- reviewed-evidence
- integrity/attestation
```
