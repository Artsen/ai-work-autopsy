# REV-0014 adjudication — Research Integrity V1.2 policy

Run: `20260906T192631Z-41794974`

Both controlled conditions completed validly under the frozen REV-0014 envelope. The blind and informed calls are provenance-distinct observations from the same model/configuration, not independent corroboration. Both returned `REVISE`.

## Adjudication

The underlying objections were evaluated against the candidate policy, current schema, DEC-0007, and the concrete validator consumer. Reviewer vote count is not the decision rule.

### A. `supporting_evidence` was treated as current-only

**Accepted.**

The candidate correctly required at least one `reviewed` EVD for a claim whose state is `supported`, but it went too far by making every `extracted` or `superseded` entry a per-item error. The current field means positive-support relation; it does not encode active-versus-historical membership. The same problem applies to treating `disputed` as uniquely retainable while other nonqualifying states are forbidden.

**Resolution:** all non-`reviewed` support states are nonqualifying for the minimum. A supported claim with zero reviewed support is an error. A non-reviewed item that remains in `supporting_evidence` is a warning, not an independent failure. Counterevidence and field evidence remain outside the positive-support gate.

### B. Fingerprint fields were conflated across object scopes

**Accepted.**

The candidate's proposed source-wide comparable hash set was too broad. A source archive hash, selected repository-file hash, reviewed representation, locator artifact hash, top-level EVD source fingerprint, extraction fingerprint, and review fingerprint are not automatically same-object aliases.

**Resolution:** V1.2 does not build a universal comparable hash set and does not require arbitrary fingerprint fields on one EVD to agree. It adds only one bounded cross-record mismatch check where the schema already names the same object strongly enough: an EVD locator that provides `repository_file + commit + artifact_sha256` can be compared to a linked source `reviewed_object.repository_file_fingerprints[]` entry with the same file and commit. A disagreement there is an error. If the EVD declares that tuple but the source has no same-file/same-commit receipt, the finding is informational `FINGERPRINT_LINK_UNVERIFIABLE`. Existing missing-fingerprint information remains.

This proves identity consistency only. It does not establish truth, support, review quality, rights, maturity, or availability.

### C. Accepted decisions still inherited legacy source trust gates

**Accepted.**

The informed condition correctly identified an ambiguity the candidate left behind: V1.1 errors on accepted decisions whose generic `related_sources` point to either `candidate` or `rejected` sources. DEC-0007 removed authority from that legacy scalar, and `related_sources` does not distinguish dependency from context/history.

**Resolution:** V1.2 removes the accepted-decision source-status error entirely for generic `related_sources`. The pre-existing EVD-to-legacy-`rejected`-source warning remains temporarily as the one explicitly bounded compatibility consumer until a narrow DEC-0007 disposition assertion replaces it.

### D. `unverifiable` reporting label was too broad

**Accepted as minor.**

The implementation uses `FINGERPRINT_LINK_UNVERIFIABLE`, scoped specifically to inability to compare the declared fingerprint link.

## Policy that survives

- `supported` is structurally inconsistent when its positive-support field contains zero resolvable EVDs in `reviewed` state.
- `reviewed` is a workflow/evidence state, not proof of truth, independence, sufficiency, or quality.
- `counterevidence` and `field_evidence` do not inherit the positive-support state gate.
- generic `DEC.related_claims` remains structural until dependency semantics exist.
- generic `DEC.related_sources` does not inherit authority from legacy source status.
- fingerprint errors require explicit same-object comparability; hash equality itself carries no semantic authority.
- semantic interpretation remains outside Research Integrity.

## No additional reviewer run

No replacement or follow-up model review is warranted for these revisions. The changes are direct contractions in response to accepted objections rather than a new stronger policy. The next acceptance evidence is deterministic tests plus current-corpus execution.
