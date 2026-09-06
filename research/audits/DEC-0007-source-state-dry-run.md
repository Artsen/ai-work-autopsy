# DEC-0007 read-only source-state migration dry run

Date: 2026-09-06. Baseline: `ef51b48c384c51a801c244e7d66feef4a3c544ac`. PR #19 remains draft; DEC-0007 remains proposed. No canonical records or enforcement changed.

The [JSON report](DEC-0007-source-state-dry-run.json) contains each proposal's exact file, JSON pointer into parsed YAML/JSON, existing value (or explicit field-absent marker), input fingerprints, and unresolved reason. All source records were parsed; no outside facts or private acquisition data were used. Input hashes normalize checkout line endings to LF. Run `py -B tools/source_state_dry_run.py --check` to reproduce both generated reports without writing anything.

Sources: **77**. Fully resolved under these audit rules: **28**. Records with at least one UNRESOLVED cell: **49**. Even resolved proposals require policy ratification; they are not authorization to migrate.

## Counts

| Dimension | Proposed values (including zero counts) | UNRESOLVED |
| --- | --- | --- |
| review_status | discovered: 0; screened: 0; extracted: 2; reviewed: 46; rejected: 0 | 29 |
| version_status | pinned: 47; mutable: 5; superseded: 0; unknown: 0 | 25 |
| artifact_status | locally_retained: 47; externally_available: 0; unavailable: 0; unknown: 0 | 30 |
| publication_status | peer_reviewed: 1; working_paper: 2; preprint: 7; standard: 15; documentation: 3; repository: 13; vendor: 4; framework: 2; other: 0 | 30 |
| rights_status | redistribution_confirmed: 23; limited_excerpt_only: 6; metadata_only: 1; unclear: 17 | 30 |

UNRESOLVED is an audit sentinel, not a new enum. Missing facts are not silently converted to unknown, unclear, other, or discovered. Zero counts mean no qualifying tracked assertion under these rules, not proof the category cannot exist.

## Findings and schema pressure (not a policy redesign)

Partial mapping is possible; a lossless, fully automatic corpus migration is not yet justified. These are conservative dry-run rules, not accepted schema or new source adjudication.

1. **Review scope:** 46 DR-0002 sources have a nonempty set of current EVDs whose REV-0010 passes match the reviewed fingerprints. The proposed reviewed value is bounded to that exact current EVD set, not full-source verification, independent review, or claim use. REV-0010 records `blind_to_prior_reasoning: false`; intake also records `independent_review: false`. The source packets' empty reviews and candidate-only prose are historical, not evidence that REV-0010 never occurred. Do not infer a pass from a legacy reviewed/canonical label. The survey companion has zero EVDs and structured extracted notes; it is not vacuously reviewed. Anthropic's one-slide record is legacy reviewed but its EVD-0018 remains extracted. Before migration, ratify roll-up scope, mixed/stale/disputed EVD handling, zero-EVD handling, and the treatment of legacy review without receipts. Adding/removing an EVD can change the roll-up; a scalar alone does not preserve its target set.
2. **Publication type versus maturity:** the scalar is not sufficient by itself. Crosswalk paper entries include legacy type framework, and paper is absent from the candidate enum. AgentTrace's AAAI copyright and PaperTrail's DOI/ACM permissions text do not prove the reviewed arXiv version's maturity. ACL/proceedings identity alone is not a new peer-review assertion. Conversely Dell'Acqua's Jagged Frontier notes explicitly say peer-reviewed, two records explicitly say working paper, and seven explicitly say preprint. Framework and vendor labels can coexist with journal/proceedings maturity; a priority rule is missing. W3C Recommendation and Member Submission both map to standard only if their distinct exact metadata survives. OpenTelemetry GenAI is a pinned repository containing Development conventions. SLSA v1.1 is retired but deliberately retained: upstream retirement is not project supersession. Report this pressure for policy adjudication; do not introduce replacement enums here.
3. **Version target and bundles:** CiTO has an ontology version plus mutable current/landing pages; SWHID has v1.2 specification sections plus an unversioned landing page. A single scalar cannot safely choose a bundle-wide target. OpenLineage's page displays 1.53.0 but records only an acquired HTML fingerprint, not an immutable release mapping. Those three remain unresolved. MLflow latest, Nanopublication working_draft, Trusty URI overview and OpenTelemetry overview explicitly lack immutable releases and map to mutable, despite saved snapshot hashes. A work DOI, date, or filename without a version does not automatically map to pinned. Agarwal's radiology note says the current August revision supersedes older project versions; it does not make the current record superseded or prove immutable upstream resolution.
4. **Local retention:** all 47 DR-0002 source packets themselves assert locally retained acquired corpus, archived status, exact fingerprints, and successful historical inventory checks. Thus a *recorded-retention assertion* can be mapped from tracked sources alone, without private manifests. Current physical existence, hash verification and resolution to a machine path require private/local acquisition metadata and bytes; this dry run does not reverify them. The other 30 records do not establish fingerprinted controlled retention. ChatGPT Project Sources are not automatically a controlled local/private exact-byte archive. A URL is not a current availability test.
5. **External/unavailable cases:** Cui and Walczak explicitly distinguish a paywalled final article from public alternative manuscripts and say there is no local Project Source. They do not identify an exact reviewed alternative or establish its current availability. Neither externally_available nor unavailable can safely describe the whole record; both stay unresolved. No clean positive exact-external-only or unavailable example is established by current tracked metadata. Those enum branches need fixtures and later adjudication, not browsing to fill this audit's gaps.
6. **Rights:** the 47 DR-0002 classifications map exactly: 23 redistribution_confirmed, 6 limited_excerpt_only, 1 metadata_only, 17 unclear. This is lossless only while preserving license, scope, conditions, terms URLs and third-party exclusions. ECP has distinct code/documentation terms; PaperTrail retains unresolved permission scope. The scalar alone loses information. The other 30 have license prose but no explicit project posture, so remain unresolved even when CC BY appears. No legal clearance is inferred.
7. **Correspondence/corrections:** all 47 retain `reviewed_object.historical_dr_exact_artifact_match` as an unresolved process-specific assertion. AgentTrace and Agent-Sentry retain their incorrect discovery URLs, wrong-work artifact hashes/roles, corrected canonical URLs and corrected hashes in `citation_correction`; wrong-work evidence is never part of the valid reviewed fingerprint set. These are work-identity mismatches, not a source rejection or superseded reviewed version. No new global historical status is introduced. Ragas' original/canonical repository correspondence and survey/companion differences likewise remain provenance.
8. **Legacy status compatibility:** observed values are candidate, canonical and reviewed; no rejected record exists. Canonical's former authority/curation role has no explicit counterpart, deliberately so in DEC-0007; preserve the exact legacy value instead of translating it into reviewed. Candidate mixes screened discoveries with extracted and subsequently adjudicated sources. Reviewed includes a partial slide and records without review provenance. Existing metadata may preserve descriptions but cannot reconstruct absent review events. Rejected is representable in principle only with the exclusion reason; the current corpus does not exercise that branch. No value should erase an exclusion or invent one.

## Compatibility/migration plan — later authorization required

1. Adversarially review DEC-0007 together with this audit. Resolve the listed source-specific UNRESOLVED cells and publication precedence, review roll-up, exact-artifact target and retention freshness questions. No accept/reject recommendation is executed here.
2. Freeze the approved policy version and pre-migration snapshots. Keep legacy status and all existing provenance, licenses, correspondence, artifact manifests and review receipts during compatibility. Do not repurpose nested provenance.artifact_status without an explicit adapter: its enum currently differs from the proposed top-level dimension.
3. Authorize a separate deterministic migrator only after that gate. Generate a proposed patch; reject ambiguous/incomplete cells, preserve IDs/URLs/fingerprints, validate before/after and retain a reversible mapping. Do not make claim/EVD support changes as a side effect.
4. Coordinate templates and deterministic checks. In tools/research_integrity.py, ALLOWED_STATUS[source], REQUIRED_FIELDS[source] and Record.status consumers need a compatibility strategy. The canonical-only MISSING_SOURCE_HASH/MISSING_SOURCE_VERSION checks must not disappear accidentally. EVIDENCE_USES_REJECTED_SOURCE and ACCEPTED_DECISION_WEAK_SOURCE_STATE require explicit replacement predicates/severities, not merely renaming fields. Source/extraction/review fingerprint agreement and enum checks should remain structural, never semantic truth or assumed independence. DEC-0007 does not yet supply the exact new accepted-decision gate.
5. Update tests/test_research_integrity.py legacy fixtures and candidate-source acceptance-gate expectations under the approved policy. tests/test_dr0002_intake.py currently asserts candidate source state and freezes full source-packet hashes; preserve historical-baseline tests while adding approved migrated-state expectations. Do not weaken artifact/citation/license and EVD invariants. CI already runs unittest discovery and integrity/claim-index checks; no immediate workflow rewrite is necessary.
6. Update source-facing guidance and any current-state crosswalk display together; retain historical DR-0002 facts. No claim, EVD or historical decision text requires mutation for the mechanical source migration. Any eventual DEC-0007 acceptance is a separate orchestrator/human action, not a migration side effect.

Exact later source-file targets (all 77 paths), required code/template/test/docs targets and conditional targets are enumerated in the JSON report under later_migration_files and conditional_later_files. There is no separate source JSON schema in the inspected repository: the Markdown template and deterministic validator are the active conventions.


## Per-source mapping

Exact supporting receipts and unresolved explanations for every cell are in the JSON record with the same source ID. This table is only its compact index.

| Source | Legacy | Review | Version | Artifact | Publication | Rights |
| --- | --- | --- | --- | --- | --- | --- |
| agarwal-2026-designing-human-ai-collaboration | canonical | UNRESOLVED | UNRESOLVED | UNRESOLVED | UNRESOLVED | UNRESOLVED |
| agarwal-2026-radiology | canonical | UNRESOLVED | UNRESOLVED | UNRESOLVED | UNRESOLVED | UNRESOLVED |
| anthropic-ai-fluency-summary | reviewed | extracted | UNRESOLVED | UNRESOLVED | framework | UNRESOLVED |
| brynjolfsson-2023-generative-ai-at-work | canonical | UNRESOLVED | UNRESOLVED | UNRESOLVED | working_paper | UNRESOLVED |
| chao-2026-stale | canonical | UNRESOLVED | pinned | UNRESOLVED | preprint | UNRESOLVED |
| cihan-2025-llm-code-review | canonical | UNRESOLVED | pinned | UNRESOLVED | preprint | UNRESOLVED |
| cui-2026-high-skilled-work | candidate | UNRESOLVED | UNRESOLVED | UNRESOLVED | UNRESOLVED | UNRESOLVED |
| dellacqua-2025-cybernetic-teammate | canonical | UNRESOLVED | UNRESOLVED | UNRESOLVED | working_paper | UNRESOLVED |
| dellacqua-2026-jagged-frontier | canonical | UNRESOLVED | UNRESOLVED | UNRESOLVED | peer_reviewed | UNRESOLVED |
| dr-0002-agent-sentry | candidate | reviewed | pinned | locally_retained | UNRESOLVED | redistribution_confirmed |
| dr-0002-agent-tracing-repo | candidate | extracted | pinned | locally_retained | repository | metadata_only |
| dr-0002-agenttrace | candidate | reviewed | pinned | locally_retained | UNRESOLVED | limited_excerpt_only |
| dr-0002-ares-paper | candidate | reviewed | pinned | locally_retained | UNRESOLVED | unclear |
| dr-0002-ares-repo | candidate | reviewed | pinned | locally_retained | repository | redistribution_confirmed |
| dr-0002-cito | candidate | reviewed | UNRESOLVED | locally_retained | standard | redistribution_confirmed |
| dr-0002-cwlprov | candidate | reviewed | pinned | locally_retained | repository | redistribution_confirmed |
| dr-0002-ecp | candidate | reviewed | pinned | locally_retained | repository | redistribution_confirmed |
| dr-0002-factscore-paper | candidate | reviewed | pinned | locally_retained | UNRESOLVED | limited_excerpt_only |
| dr-0002-factscore-repo | candidate | reviewed | pinned | locally_retained | repository | redistribution_confirmed |
| dr-0002-fai2r | candidate | reviewed | pinned | locally_retained | UNRESOLVED | limited_excerpt_only |
| dr-0002-fever | candidate | reviewed | pinned | locally_retained | UNRESOLVED | unclear |
| dr-0002-flowcept | candidate | reviewed | pinned | locally_retained | repository | redistribution_confirmed |
| dr-0002-graphiti | candidate | reviewed | pinned | locally_retained | repository | redistribution_confirmed |
| dr-0002-in-toto-link | candidate | reviewed | pinned | locally_retained | standard | redistribution_confirmed |
| dr-0002-in-toto-statement | candidate | reviewed | pinned | locally_retained | standard | redistribution_confirmed |
| dr-0002-in-toto-test | candidate | reviewed | pinned | locally_retained | standard | redistribution_confirmed |
| dr-0002-memir | candidate | reviewed | pinned | locally_retained | UNRESOLVED | limited_excerpt_only |
| dr-0002-mlflow-dataset | candidate | reviewed | mutable | locally_retained | documentation | unclear |
| dr-0002-mlflow-tracking | candidate | reviewed | mutable | locally_retained | documentation | unclear |
| dr-0002-nanopub | candidate | reviewed | mutable | locally_retained | standard | unclear |
| dr-0002-openlineage | candidate | reviewed | UNRESOLVED | locally_retained | documentation | unclear |
| dr-0002-opentelemetry | candidate | reviewed | mutable | locally_retained | UNRESOLVED | redistribution_confirmed |
| dr-0002-opmw | candidate | reviewed | pinned | locally_retained | standard | unclear |
| dr-0002-otel-genai | candidate | reviewed | pinned | locally_retained | repository | redistribution_confirmed |
| dr-0002-papertrail | candidate | reviewed | pinned | locally_retained | UNRESOLVED | unclear |
| dr-0002-prov-agent | candidate | reviewed | pinned | locally_retained | UNRESOLVED | redistribution_confirmed |
| dr-0002-prov-constraints | candidate | reviewed | pinned | locally_retained | standard | unclear |
| dr-0002-prov-dm | candidate | reviewed | pinned | locally_retained | standard | unclear |
| dr-0002-prov-json | candidate | reviewed | pinned | locally_retained | standard | unclear |
| dr-0002-prov-jsonld | candidate | reviewed | pinned | locally_retained | standard | unclear |
| dr-0002-prov-o | candidate | reviewed | pinned | locally_retained | standard | unclear |
| dr-0002-python-prov | candidate | reviewed | pinned | locally_retained | repository | redistribution_confirmed |
| dr-0002-ragas | candidate | reviewed | pinned | locally_retained | repository | redistribution_confirmed |
| dr-0002-ragchecker-paper | candidate | reviewed | pinned | locally_retained | UNRESOLVED | redistribution_confirmed |
| dr-0002-ragchecker-repo | candidate | reviewed | pinned | locally_retained | repository | redistribution_confirmed |
| dr-0002-ro-crate-py | candidate | reviewed | pinned | locally_retained | repository | redistribution_confirmed |
| dr-0002-ro-crate | candidate | reviewed | pinned | locally_retained | standard | redistribution_confirmed |
| dr-0002-slsa | candidate | reviewed | pinned | locally_retained | standard | unclear |
| dr-0002-sodamem-paper | candidate | reviewed | pinned | locally_retained | UNRESOLVED | redistribution_confirmed |
| dr-0002-sodamem-repo | candidate | reviewed | pinned | locally_retained | repository | redistribution_confirmed |
| dr-0002-swhid | candidate | reviewed | UNRESOLVED | locally_retained | standard | unclear |
| dr-0002-trace-survey | candidate | reviewed | pinned | locally_retained | UNRESOLVED | limited_excerpt_only |
| dr-0002-trustyuri | candidate | reviewed | mutable | locally_retained | UNRESOLVED | unclear |
| dr-0002-verigraph | candidate | reviewed | pinned | locally_retained | UNRESOLVED | redistribution_confirmed |
| dr-0002-web-annotation | candidate | reviewed | pinned | locally_retained | standard | unclear |
| dr-0002-yesworkflow | candidate | reviewed | pinned | locally_retained | UNRESOLVED | limited_excerpt_only |
| google-ai-skills-playbook | reviewed | UNRESOLVED | UNRESOLVED | UNRESOLVED | vendor | UNRESOLVED |
| google-gemini-prompting-guide-101 | reviewed | UNRESOLVED | UNRESOLVED | UNRESOLVED | vendor | UNRESOLVED |
| jung-2024-trust-or-escalate | canonical | UNRESOLVED | pinned | UNRESOLVED | preprint | UNRESOLVED |
| khan-2024-debate | canonical | UNRESOLVED | UNRESOLVED | UNRESOLVED | UNRESOLVED | UNRESOLVED |
| laban-2026-delegate-52 | canonical | UNRESOLVED | pinned | UNRESOLVED | preprint | UNRESOLVED |
| lee-2025-critical-thinking | canonical | UNRESOLVED | UNRESOLVED | UNRESOLVED | UNRESOLVED | UNRESOLVED |
| lee-2026-noisybench | canonical | UNRESOLVED | pinned | UNRESOLVED | preprint | UNRESOLVED |
| lin-2024-criticbench | canonical | UNRESOLVED | UNRESOLVED | UNRESOLVED | UNRESOLVED | UNRESOLVED |
| liu-2024-lost-in-middle | canonical | UNRESOLVED | UNRESOLVED | UNRESOLVED | UNRESOLVED | UNRESOLVED |
| metr-2025-experienced-oss-devs | canonical | UNRESOLVED | UNRESOLVED | UNRESOLVED | UNRESOLVED | UNRESOLVED |
| microsoft-2026-work-trend-index | reviewed | UNRESOLVED | UNRESOLVED | UNRESOLVED | vendor | UNRESOLVED |
| simkute-2024-ironies | canonical | UNRESOLVED | UNRESOLVED | UNRESOLVED | UNRESOLVED | UNRESOLVED |
| stanford-2026-enterprise-ai-playbook | reviewed | UNRESOLVED | UNRESOLVED | UNRESOLVED | vendor | UNRESOLVED |
| tankelevitch-2024-metacognitive-demands | canonical | UNRESOLVED | UNRESOLVED | UNRESOLVED | framework | UNRESOLVED |
| tankelevitch-2025-tools-for-thought | reviewed | UNRESOLVED | UNRESOLVED | UNRESOLVED | UNRESOLVED | UNRESOLVED |
| walczak-2026-unit-test-generation | candidate | UNRESOLVED | UNRESOLVED | UNRESOLVED | UNRESOLVED | UNRESOLVED |
| wang-2026-chain-of-models | canonical | UNRESOLVED | pinned | UNRESOLVED | preprint | UNRESOLVED |
| xu-2024-pride-prejudice | canonical | UNRESOLVED | UNRESOLVED | UNRESOLVED | UNRESOLVED | UNRESOLVED |
| yagubyan-2026-coin-flip-judge | canonical | UNRESOLVED | pinned | UNRESOLVED | preprint | UNRESOLVED |
| yu-2025-utboost | canonical | UNRESOLVED | UNRESOLVED | UNRESOLVED | UNRESOLVED | UNRESOLVED |
| zhang-2025-stop-overvaluing-mad | canonical | UNRESOLVED | pinned | UNRESOLVED | UNRESOLVED | UNRESOLVED |

## Records requiring adjudication

Each entry names the unresolved dimensions; exact reasons/receipts are in its JSON mapping. The global review-roll-up and publication-axis questions above still apply to resolved cells.

- agarwal-2026-designing-human-ai-collaboration: review_status, version_status, artifact_status, publication_status, rights_status.
- agarwal-2026-radiology: review_status, version_status, artifact_status, publication_status, rights_status.
- anthropic-ai-fluency-summary: version_status, artifact_status, rights_status.
- brynjolfsson-2023-generative-ai-at-work: review_status, version_status, artifact_status, rights_status.
- chao-2026-stale: review_status, artifact_status, rights_status.
- cihan-2025-llm-code-review: review_status, artifact_status, rights_status.
- cui-2026-high-skilled-work: review_status, version_status, artifact_status, publication_status, rights_status.
- dellacqua-2025-cybernetic-teammate: review_status, version_status, artifact_status, rights_status.
- dellacqua-2026-jagged-frontier: review_status, version_status, artifact_status, rights_status.
- dr-0002-agent-sentry: publication_status.
- dr-0002-agenttrace: publication_status.
- dr-0002-ares-paper: publication_status.
- dr-0002-cito: version_status.
- dr-0002-factscore-paper: publication_status.
- dr-0002-fai2r: publication_status.
- dr-0002-fever: publication_status.
- dr-0002-memir: publication_status.
- dr-0002-openlineage: version_status.
- dr-0002-opentelemetry: publication_status.
- dr-0002-papertrail: publication_status.
- dr-0002-prov-agent: publication_status.
- dr-0002-ragchecker-paper: publication_status.
- dr-0002-sodamem-paper: publication_status.
- dr-0002-swhid: version_status.
- dr-0002-trace-survey: publication_status.
- dr-0002-trustyuri: publication_status.
- dr-0002-verigraph: publication_status.
- dr-0002-yesworkflow: publication_status.
- google-ai-skills-playbook: review_status, version_status, artifact_status, rights_status.
- google-gemini-prompting-guide-101: review_status, version_status, artifact_status, rights_status.
- jung-2024-trust-or-escalate: review_status, artifact_status, rights_status.
- khan-2024-debate: review_status, version_status, artifact_status, publication_status, rights_status.
- laban-2026-delegate-52: review_status, artifact_status, rights_status.
- lee-2025-critical-thinking: review_status, version_status, artifact_status, publication_status, rights_status.
- lee-2026-noisybench: review_status, artifact_status, rights_status.
- lin-2024-criticbench: review_status, version_status, artifact_status, publication_status, rights_status.
- liu-2024-lost-in-middle: review_status, version_status, artifact_status, publication_status, rights_status.
- metr-2025-experienced-oss-devs: review_status, version_status, artifact_status, publication_status, rights_status.
- microsoft-2026-work-trend-index: review_status, version_status, artifact_status, rights_status.
- simkute-2024-ironies: review_status, version_status, artifact_status, publication_status, rights_status.
- stanford-2026-enterprise-ai-playbook: review_status, version_status, artifact_status, rights_status.
- tankelevitch-2024-metacognitive-demands: review_status, version_status, artifact_status, rights_status.
- tankelevitch-2025-tools-for-thought: review_status, version_status, artifact_status, publication_status, rights_status.
- walczak-2026-unit-test-generation: review_status, version_status, artifact_status, publication_status, rights_status.
- wang-2026-chain-of-models: review_status, artifact_status, rights_status.
- xu-2024-pride-prejudice: review_status, version_status, artifact_status, publication_status, rights_status.
- yagubyan-2026-coin-flip-judge: review_status, artifact_status, rights_status.
- yu-2025-utboost: review_status, version_status, artifact_status, publication_status, rights_status.
- zhang-2025-stop-overvaluing-mad: review_status, artifact_status, publication_status, rights_status.
