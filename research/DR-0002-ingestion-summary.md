# DR-0002 complete corpus intake

Status: evidence reviewed under REV-0010; source intake and architecture/claim adjudication remain separate. Date: 2026-09-06. Related work: GitHub Issue #17 remains open.

## Post-adjudication update — 2026-09-06

The original Astra intake produced 65 candidates. [REV-0010](../reviews/REV-0010-dr-0002-evidence-adjudication.md) accepted 64 and required one split: EVD-0056 now records best-of-three selection and its reported median; new EVD-0099 records same-model self-grading. The resulting set contains **66 reviewed EVDs, EVD-0034 through EVD-0099**, with 0 rejected and 0 deferred. All carry REV-0010 review provenance and reviewed/accepted state.

No claim-support edges were added. Architecture/build-vs-borrow and claim-pressure adjudication remain separate; PR #18 remains draft. All 47 source packets remain candidate and unchanged because evidence review does not resolve source rights or historical DR-byte correspondence. Intake-time extraction confidence/provenance and source-packet candidate lists remain historical; the crosswalk records the current 66-EVD mapping, including four SodaMem-paper EVDs.

## Original intake coverage and boundaries

The following coverage and state descriptions record the pre-adjudication packet, not the current EVD review state.

All 47 conceptual sources were resolved and received new source records: 14 papers, 20 specification/documentation sources, and 13 repository sources. The acquisition inventory contains 415 physical files, including bare-Git internals and duplicate content, with 203 distinct SHA-256 values. These are not 415 independent sources. All recorded hashes and sizes matched locally.

All 47 sources have local readable text. Extraction is not exhaustive content review: primary passages were read selectively for identity, relevant capabilities, candidate statements and limitations. Repository trees were indexed at exact commits and only selected explanatory/code/specification surfaces extracted. No downloaded code was executed and no empirical result reproduced.

There are 65 candidate EVDs (`EVD-0034` through `EVD-0098`) from 46 sources. The survey companion repository yields zero additional EVDs because its narrative/bibliography is not independent corroboration of the survey. The [crosswalk](DR-0002-source-crosswalk.md) gives the per-source counts; its [JSON](DR-0002-source-crosswalk.json) distinguishes conceptual work, reviewed version, acquisition primary artifact, actual reviewed representation, and EVD locator.

All source records remain `candidate`. The existing EVD enum has no candidate state, so new EVDs use `status: extracted`, `intake_status: candidate`, and `adjudication_status: unadjudicated`, with empty adjudication reviews. This is compatible supplemental intake metadata, not adoption of the proposed global state redesign in DEC-0007. Source `primary_source_checked: true` means targeted primary-material inspection, not full or independent verification. Exact backend model identity was not independently recorded; extraction provenance says unknown rather than inventing it.

No claim-support edge, decision state, experiment record, or project architecture changed. In particular, merged EXP-0008 adjudication and DEC-0010 are untouched.

## Seven distinct capability domains

Provenance says where something came from. Evidence semantics says whether something supports a proposition. Execution tracing says what caused an operation. Integrity says whether bytes and attestations are intact. Evaluation estimates semantic quality. None of these entails the others. The following groupings are intake synthesis, not claims made uniformly by the sources.

| Domain | Primary-source candidates | Candidate pressure on this project |
| --- | --- | --- |
| Provenance/lineage | PROV-DM/O/CONSTRAINTS/JSON/JSONLD (`EVD-0061`–`0065`), PROV-AGENT (`0038`), OpenLineage (`0072`), OPMW (`0074`), Flowcept (`0087`) | Compare a minimal export mapping for source versions, activities and responsible agents; do not relabel derivation as support. |
| Evidence semantics | PaperTrail (`0041`), FEVER (`0047`), VeriGraph (`0058`), Web Annotation (`0066`–`0067`), CiTO (`0068`), nanopublications (`0069`), ECP (`0088`) | Preserve atomic propositions, exact source spans and typed epistemic judgments separately from graph reachability or citation intent. |
| Execution tracing | AgentTrace (`0036`–`0037`), OpenTelemetry (`0071`), MLflow runs (`0077`), GenAI conventions (`0085`–`0086`) | Optional observation export may reuse conventions; one span can include retries, and content capture requires a separate privacy policy. |
| Integrity/attestation | Trusty URI overview (`0070`), SWHID (`0075`–`0076`), in-toto (`0079`–`0080`), SLSA (`0083`), CWLProv (`0098`) | Bind exact objects to checks/attestations. A hash or signature does not establish a scientific claim. |
| Evaluation/verification | FActScore (`0045`–`0046`, `0090`), ARES (`0049`–`0050`, `0092`), RAGChecker (`0051`–`0052`, `0093`), Ragas (`0091`), Test Result (`0081`–`0082`) | Specify check type, calibration sample, evaluator configuration and failure distinctions before comparing methods. |
| Memory/state provenance | MemIR (`0053`–`0054`), SodaMem (`0055`–`0057`, `0094`, `0099`), Graphiti (`0095`) | Separate raw evidence, retrieved cues, inferred facts, recorded time and validity time; no memory backend selected. |
| Research-compendium practice | F(AI)2R (`0043`–`0044`), YesWorkflow (`0060`), RO-Crate (`0073`, `0096`), CWLProv (`0097`) | Compare package/export conventions and human review authority without importing a workflow engine or verification ladder wholesale. |

Full EVD identifiers and records are in the [evidence index](evidence/README.md). Short numeric suffixes in this table refer to that index.

## Claim and decision pressure, not new support edges

| Existing area | Potentially relevant candidates | Required adjudication |
| --- | --- | --- |
| CLM-0001: extra AI review is not automatically independent | SodaMem self-grading/selection (`EVD-0056`, `EVD-0099`), ARES calibration (`0050`) | These are evaluator-provenance examples, not direct new estimates of multi-agent independence. |
| CLM-0002: assistance is not uniformly best | PaperTrail trust versus reliance (`0042`) | A narrow editing-interface study is not a general human+AI allocation result. |
| CLM-0003: available/retrieved information is not reliable current use | MemIR (`0053`–`0054`), temporal memory (`0055`, `0094`–`0095`) | Representation designs are candidate mechanisms, not measured proof that this claim is fixed. |
| CLM-0004: verification adequacy depends on check type | FEVER (`0048`), VeriGraph (`0058`), ECP limits (`0089`), Test Result (`0081`–`0082`) | Compare evidence-conditioned evaluation, structural validation and narrow executable checks. |
| CLM-0005: deployment effects remain testable and nonuniform | FActScore domain limits (`0046`), PaperTrail (`0042`), SodaMem comparisons (`0057`) | Transfer and deployment effects require a project-specific protocol. |

DEC-0001/0005 (atomic evidence and ledger), DEC-0003 (verification adequacy), DEC-0006 (review provenance), DEC-0007 (proposed orthogonal states), and DEC-0008 (derived backlinks) may be informed by later adjudication. The matrix does not supersede them. DEC-0010's accepted harness is not changed by observing alternative telemetry conventions.

Possible new claim areas include locator durability, provenance-display effects on verification behavior, typed memory invalidation, evidence-package interoperability, and attempt-level observation identity. These are questions, not new canonical claims.

## Recommendation provenance and weak areas

The acquisition citation list and Issue #17 supplied the wheel-audit agenda. The complete DR-0002 narrative recommendation text was not present among the tracked research records inspected. Therefore the [build-vs-borrow matrix](DR-0002-build-vs-borrow-intake.md) is an operator synthesis of that agenda and acquired primary material, not a claim to have verified each verbatim DR recommendation.

Primary-source candidates now exist for borrowing lineage vocabulary, span conventions, passage selectors, content identifiers, typed test attestations, calibrated evaluation components and compendium packaging. The case for replacing the YAML ledger, adding a graph database, relying on a universal semantic verifier, or automatically accepting retained memory remains unverified. No migration benchmark or comparative implementation trial was performed.

## Contradictions and tensions retained

- Agent-Sentry's abstract says 95.1% benign acceptance while its introduction says 95.4% (`EVD-0040`). Neither number is silently selected as correct.
- The acquired survey v4 describes six taxonomy dimensions; its pinned companion README describes five and has a different author list. Companion material is not the same reviewed object.
- PaperTrail reports increased caution without corresponding changes in editing reliance (`EVD-0042`). This qualifies a project assumption that exposing provenance necessarily changes verification behavior; it does not refute provenance packaging standards.
- FEVER separates refutation from insufficient information, while RAGChecker discloses collapsing Neutral and Contradiction in its metrics (`EVD-0047`, `0052`). The tasks differ; this is a mapping hazard, not a direct empirical contradiction.
- FActScore's implementation can apply a gamma penalty (`EVD-0090`), so its configured score need not be the raw precision described by the basic metric (`0045`).
- Development-status GenAI conventions can put all retries in one logical span (`EVD-0085`); a project observation must not infer one provider execution from one span.
- SodaMem's best-of-three self-grading and reconstructed comparison costs (`EVD-0056`–`0057`, `EVD-0099`) do not support a controlled cross-system superiority conclusion.

## Rights and remaining uncertainty

Content-permission dispositions: 23 `redistribution_confirmed`, 6 `limited_excerpt_only`, 1 `metadata_only`, 17 `unclear`. Confirmed permission is scoped to explicit first-party license declarations and their conditions, not bundled third-party material. W3C and other license pointers without completed terms/scope review remain conservative `unclear`. PaperTrail has conflicting scope cues; the two ACL paper snapshots expose multiple licenses whose scope was not resolved. No full source texts, PDFs, archives, or repository snapshots are committed under any classification.

Exact historical DR-reviewed artifact correspondence is unresolved for all 47 sources: discovery citations did not supply bytes. Acquired versions are pinned rather than asserted to be the same historical object. The two wrong-work citations and their preserved PDFs are separately documented in the crosswalk. Mutable documentation, retired SLSA v1.1, development GenAI conventions, RAGChecker author-name order, diagram/table interpretation, source scope and evidence atomicity remain on the [QA queue](DR-0002-ingestion-QA.md).
