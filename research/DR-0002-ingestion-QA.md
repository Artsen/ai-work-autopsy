# DR-0002 intake QA

Date: 2026-09-06. The original candidate QA below is preserved as pre-adjudication history. REV-0010 subsequently completed source-to-EVD adjudication; the post-adjudication section records its mechanical application without repeating the research review.

## Post-adjudication update — 2026-09-06

- Original Astra intake: 65 candidates; original locator history remains 65/65 EVDs and 66/66 anchors.
- [REV-0010](../reviews/REV-0010-dr-0002-evidence-adjudication.md): 64 accepted + 1 split; 0 rejected and 0 deferred.
- Result: 66 reviewed EVDs, EVD-0034 through EVD-0099. EVD-0056 was split into revised EVD-0056 (best-of-three/median) and EVD-0099 (same-model self-grading). EVD-0057's cost-comparison proposition is unchanged.
- Post-adjudication locator checks: one added page-5 median anchor for EVD-0056; one new EVD-0099 locator check covering two page-5 anchors. These are three additional anchors, not a rewrite of the original 66-anchor history.
- No claim-support edges or architecture decisions changed. Build-vs-borrow and claim-pressure adjudication remain separate; PR #18 remains draft.
- All 47 source packets remain candidate and unchanged. Source rights/version issues and original extraction-confidence fields are not automatically promoted by evidence review.

### Post-adjudication mechanical validation

- Complete Windows suite: 66 tests passed, including 18 DR-0002 invariant tests.
- Existing local acquisition suite: 7 tests passed. Local ingestion suite: 13 tests passed (9 preserved original tests plus 4 mechanical REV-0010 checks).
- Current locator validation: 66/66 reviewed EVDs and 69/69 anchors resolve in the existing local extracted corpus. The three additional anchors are reported above; the original 65/65 EVD and 66/66 anchor history remains unchanged.
- Research Integrity: 0 errors, 23 existing warnings, 133 informational findings. The one added orphan-EVD notice is expected: EVD-0099 has no claim-support edge.
- Claim index: synchronized, 5 claims. Evidence index: all 66 DR-0002 IDs represented once.
- Frozen-HEAD comparison: the 64 accepted propositions, their locators and all 65 original extraction records are unchanged. EVD-0057 remains unchanged apart from reviewed-state metadata. All 47 source packets and artifact/version/hash/URL/license metadata are unchanged.
- Changed-file scope and machine-path/credential checks passed. No claim, support, decision, experiment or architecture-disposition changes; no web browsing or live inference/API experiment calls. Git synchronization and PR publication are separate network activity.
- Final diff-check and hosted CI results are reported with the single mechanical follow-up commit on draft PR #18.

## Original pre-adjudication counts

| Check | Result |
| --- | --- |
| Conceptual sources / new source records | 47 / 47 |
| Papers / specification-documentation / repositories | 14 / 20 / 13 |
| Physical inventory files / distinct SHA-256 values | 415 / 203 |
| Acquisition primary artifacts | 47 |
| Original inventory bytes / unique-content bytes | 2,432,508,779 / 2,430,362,922 |
| Local text extractions / wholly failed extractions | 47 / 0 |
| Partial non-text representations | 43; see definition below |
| Extracted text bytes | 4,661,121 |
| OCR operations / downloaded-code executions | 0 / 0 |
| Preserved wrong-work citation mismatches | 2 |
| Candidate EVDs | 65; EVD-0034 through EVD-0098 |
| Exact-locator anchor verification | 65/65 EVDs; 66/66 anchors including the two-page Agent-Sentry comparison |
| Exact duplicate candidate statements | 0 |
| Lexical near-duplicate candidate pairs | 0 at normalized SequenceMatcher ratio >= 0.65 |
| Candidate maximum for one source | 3, SodaMem paper; no source above 3 |
| Sources with zero EVDs | 1, survey companion repository |
| Full source-text files committed | 0 |

The per-source candidate counts, versions, artifacts and license conditions are in the [47-row crosswalk](DR-0002-source-crosswalk.md) and its [JSON representation](DR-0002-source-crosswalk.json).

## What the original checks mean

All 415 inventoried physical files were rehashed and size-checked without replacing them. Thirteen bare repositories were checked against their recorded HEAD commits and passed `git fsck --full`. Selected repository files have independently calculated SHA-256 fingerprints, file paths, inclusive one-based line ranges and immutable commits. The count includes internal Git files and repeated artifacts; it is not a count of distinct papers or independent evidence.

Every EVD resolves to a source record and a reviewed representation fingerprint. A short anchor was checked against its exact local PDF page, specification object/heading, or repository file/line range. PDF anchor normalization is explicitly recorded: Unicode NFKC, line-end dehyphenation and whitespace collapse; inline markup is removed for matching. Extracted source text itself is not rewritten into these normalized anchors. The additional Agent-Sentry page is separately bound to the same PDF fingerprint.

The operator read the selected primary passages and kept proposed design, observed code, reported measurement, author interpretation and project relevance distinct. The lexical test only establishes presence of the anchor, not entailment of the full paraphrase. Confidence remains medium for scope pending adjudication. Candidate fields cannot be interpreted as accepted support: all 65 remain `extracted` / `candidate` / `unadjudicated`, with no review approval or canonical claim link.

There are no exact or high-lexical-similarity duplicates under the reported tests. This does not prove semantic independence. Nine explicitly related source families require joint review: survey/pinned companion; PROV-AGENT/Flowcept; FActScore paper/code; ARES paper/code; RAGChecker paper/code; SodaMem paper/code; RO-Crate specification/library; OpenTelemetry overview/GenAI conventions; and RO-Crate/CWLProv compendium practice. Their records preserve distinct artifacts and scopes rather than count them as replications.

## Extraction limits

All 47 objects produced usable local embedded/selected text. The 43 partial representations flag unrendered non-text content: PDF images/vector drawings, HTML images (including site logos), and repository image references/badges. This conservative count does not mean 43 sources lack readable text. Only four selected text representations have no detected non-text elements. No diagram-derived empirical claim was inferred from a placeholder.

PDF page boundaries are retained, but column ordering, formulas, ligatures, captions and tabular alignment require visual checking before relying on those elements. No OCR was attempted. HTML preserves heading anchors, links, ordered-list positions, table DOM markup including spanning cells, and code-block line structure. Source navigation is not silently mistaken for the full linked website. Repository README/spec/code files were read statically; extracted file counts are bounded selections and not a whole-repository audit.

The original corpus, corrected PDFs and mismatched PDFs remain untouched outside Git. Full local extraction directories contain identity, artifact index, extracted text, extraction notes and license notes. A local full manifest and extraction report preserve per-source dispositions and physical verification results.

## Rights gate

| Classification | Sources | Committed treatment |
| --- | --- | --- |
| redistribution_confirmed | 23 | Explicit first-party license declaration and conditions recorded; no full text copied |
| limited_excerpt_only | 6 | Conservative minimal locator anchors and original paraphrases; no general republication grant asserted |
| metadata_only | 1 | Survey repository metadata/original intake notes only; zero EVD quotes |
| unclear | 17 | No full-text redistribution clearance; retain terms pointers and scope questions |

Repository licenses were inspected at the exact reviewed commit; ECP documentation and code have separate terms, and third-party data is not automatically covered. A public page or license hyperlink alone was not treated as completed rights clearance. The in-toto artifacts contain an explicit Apache-2.0 license notice pinned to the specification commit. No copyrighted full text, source archive or PDF enters this PR, regardless of classification.

## Original adjudication queue

Item 1's source-to-EVD review is now completed by REV-0010, including the required atomicity split. This historical queue is retained; downstream applicability, source identity/rights and architecture questions are not resolved by that review.

1. Review all 65 candidates for atomicity, exact locator, scope, and source-versus-project interpretation. Paper abstracts are often the candidate locator; that is not a claim of exhaustive methods/results review.
2. Reconcile Agent-Sentry's 95.1%/95.4% discrepancy before accepting a performance number. `EVD-0040` is an operator-observed textual mismatch, not an author-stated limitation.
3. Preserve AgentTrace's wrong `2508.16281v1` mathematical paper and Agent-Sentry's wrong `2603.16217v1` satellite-network paper as mismatch evidence. Correct reviewed PDFs are `2602.10133v1` and `2603.22868v2`; the crosswalk gives both original and corrected hashes.
4. Resolve historical DR-version correspondence if the original reviewed bytes become available. Current intake cannot establish it for any of the 47 sources.
5. Review survey v4 versus companion README taxonomy/author differences, RAGChecker author-name ordering, retired SLSA v1.1, GenAI Development status, and mutable MLflow/OpenLineage/overview pages. Do not silently update to a different version.
6. Resolve the 17 unclear permission scopes, especially PaperTrail's PDF permissions language versus arXiv license declaration and ACL article/site license distinctions. No additional clearance is assumed.
7. Reassess SodaMem best-of-three self-grading and non-unified peer costs, FActScore's domain/gamma settings, and ARES calibration requirements before using rankings or estimates in a decision.
8. Check conceptual compatibility: FEVER refutation versus insufficient information, RAGChecker's Neutral/Contradiction collapse, citation intent versus support, graph reachability versus semantic adequacy, and run spans versus provider attempts.
9. Inspect relevant diagrams/tables/formulas visually before extracting further evidence from them. Empty per-candidate limitation lists mean no separate limitation was extracted for that proposition, not that the source has none.
10. Adjudicate the [build-vs-borrow matrix](DR-0002-build-vs-borrow-intake.md) separately. No graph database, new memory backend, external checker or package exporter has been adopted.

## Original pre-adjudication validation

- Complete Windows suite: 60 tests passed, including 12 new intake-invariant tests.
- Local acquisition suite: 7 tests passed.
- Local ingestion suite: 9 tests passed, including code-line preservation and all primary locator anchors.
- Research Integrity: 0 errors, 23 existing warnings, 132 informational findings. The 65 additional orphan-EVD notices are expected because candidates have no canonical claim-support edges.
- Claim index: synchronized, 5 claims.
- Original fingerprint verification: all 415 recorded hashes and sizes match; zero replacements or hash mismatches.
- New ingestion material: 118 files scanned, with no machine-absolute paths, credential-like key material, or credential environment-variable name. The latter name already occurs in six pre-existing API harness/docs/test files; those unrelated files were not rewritten to satisfy a whole-repository zero-occurrence condition.
- No live inference/API experiment calls were made during ingestion. Network activity for Git synchronization/PR publication is separate.

Final staged diff/secret-path checks and hosted CI are reported with the draft PR. Tests validate intake consistency, not research truth.
