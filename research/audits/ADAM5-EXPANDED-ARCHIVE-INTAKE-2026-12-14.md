# ADAM 5 — expanded private archive intake, 2026-12-14

Status: bounded intake and reconciliation, not exhaustive forensic reconstruction or publication clearance. Derived evidence only. Private conversation identifiers below are locators for the author's own archive; reassess before public release. No raw transcripts, attachments, restricted papers, billing screenshots, or credentials are included.

## Baseline

Inspected branch head `dcaf97beebfd29e30677a2906ac9c616bc9603c5`, PR #70 open/draft/unmerged, repository private, Research Integrity run #370 successful. Independently recomputed V6.1 from decoded GitHub bytes (79,525 bytes): Git blob `50f75077964d303157f677616e02d228e5d7739b`; SHA-256 `69845765cb83c6d078e424f79cacbf38628757109ab5d103a97449a61821f1db`. V5 blob `20229099900f2677a158ef51224eac9707593bdc` and V6 blob `85dfa74fd6613e4c243dc73705ae5cb2aef4040c` preserved. V5 is author-accepted; V6.1 is not yet finally accepted.

Read the ADAM 4 handoff, V3 README, entire V6.1, V6 publication repair, V5 author reflection/writing audit and acceptance, REV-0026 adjudication, September private-input manifest, cross-ADAM reconciliation, weekend chronology and turn metrics. This record supplements, rather than supersedes, those files.

## Archive identity and scope

Private input: AI-Work-Autopsy-ADAM5-Expanded-Archive-2026-12-14.zip, 3,611,903 bytes, SHA-256 `fcf60f7a7500c46b0073c5ebd11981f46b5c511666172f7e4dd6b82da7f4f063`. ZIP CRC test passed; 138 file entries, 9,009,017 uncompressed bytes. Recomputed 137/137 outer and 98/98 inner checksum entries. Both nested original ZIPs passed CRC tests. These checks authenticate internal consistency, not completeness or historical identity. Do not commit the ZIP.

Three components:
- 01-chat-and-review-archive: four saved Markdown files (two ADAM 1 variants, ADAM 2, ADAM 3); four timestamped visible-reader JSON reconstructions, ADAM 4 Markdown rendering, review slices/index, attachment index and 52 text attachment files, selected Git review receipts and wheel-audit report.
- 02-october-publication-review: original October 27 revision-packet ZIP, nine-manuscript source ZIP and API-purpose/cost DOCX, unpacked text documents, Claude excerpts/coverage ledger. Unpacked and original/library representations are not new reviewer events.
- 03-expanded-search: recovered EXP-0004 informed response, additional contextual excerpts, handoff capture and Library document text captures corresponding to October packet. Search service marked many queries partial; retrieval is not an authoritative project roster.

Thirteen identified in-project chat conversations: ADAM 1–4; Deep Research #0001 and #0002; Adversarial Review #0001 and #0002; informal review; EXP-0004 informed; Review Manuscript Draft; Deep Dive Additions (podcast preparation/reaction, not a completed independent manuscript review); December Review AI Work Autopsy. Related outside-project material includes Revisit Cognitive Scaffolding (scoped review), Explain Repo Clearly (checkpoint), Substack framing (contextual read), portfolio audit (broader assessment), plus targeted additional excerpts. Wheel audit backing conversation and DR-0002 prompt thread are related research artifacts, not two independent reports merely because they have different IDs. Raw account export and all binary attachments are not supplied.

## Conversation identity and coverage

Visible-reader timestamps in UTC; dates are message timestamps, not continuous working time. Saved Markdown counts use UTF-8-sig and line-anchored standalone bold You/ChatGPT markers. Reconstructed JSON counts are message objects by role.

| Session | Conversation ID | Visible-reader first/last UTC | Saved Markdown human/assistant | Reader human/assistant |
|---|---|---|---:|---:|
| ADAM 1 | 6a9b7b36-f3b0-83ea-9d9b-5b6067903521 | 2026-09-05 02:16:25 – 2026-09-06 07:31:03 | 79/79 fuller; 75/75 alternate | 79/77 |
| ADAM 2 | 6a9d86c0-6e98-83ea-8906-7c0b0d9b56ab | 2026-09-06 15:29:10 – 2026-09-07 16:25:37 | 32/32 | 32/31 |
| ADAM 3 | 6a9ef17e-e5a4-83ea-88a4-d53bfb1b9d70 | 2026-09-07 17:16:55 – 2026-09-11 04:00:01 | 36/36 | 36/36 |
| ADAM 4 | 6aa37d7f-14d4-83e9-9677-f327af74f2ff | 2026-09-11 04:03:18 – 2026-12-14 05:58:45 | no separately supplied native export | 25/25 |

Reader JSON SHA-256, respectively: 
- ADAM1: `62fe5b051fe970951c3c9845ad14726d0e22d0cd68ce3ab5be1e9b3fba925176`
- ADAM2: `942cec02dd5eef0b4ccfe99ff88070829078964565313ba86177bc0a66c3520d`
- ADAM3: `521d777907ff32119bb37b6d61d7f0f37cb330e361bbe6cd7ebad5061ef0f164`
- ADAM4: `958f85fa1be067dbcb9c55eacbcc263f1aa68f2683ac647ce145ecaf5dba7f8d`

The ADAM 1 alternate has ordering irregularities and begins later. The reader representation has one distinct flagged omission and ends differently from the fuller saved Markdown. ADAM 2 saved Markdown ends with the response to its last user turn, whereas the reader ends with that user turn; the prior claim in turn metrics of 32 complete pairs plus a trailing user turn does not match this saved file. ADAM 3's loose substring count gives 37 human markers because of an inline marker; strict parsing gives 36. ADAM 4 is materially helpful new coverage, with seven distinct flagged omissions, not full native history. Its Markdown/JSON are renderings of the same recovered conversation. Empty user text with attachments is not proof of a missing message. Reader timestamps are chronological; neither representation proves that hidden work, alternative branches, or lost tails are fully recovered.

October's derived account-export summary reports an October 11 snapshot of 11 project chats, 1,365 graph nodes / 1,354 messages, 22 leaves, 86 attachment references. Those include non-visible roles/structural items and alternative paths; they cannot be compared directly with visible human/assistant counts. The underlying native account export is not included. Do not infer exact missing-message counts from graph-versus-reader differences. Keep ADAM 1–3 historical counts separate from ADAM 4's reconstruction/editorial period.

## Historic digest discrepancies — preserve both values

The recovered older Markdown filenames and byte lengths agree with the September manifest, but the full SHA-256 digests do not. The new archive's internal checksums match the recovered bytes. No determination of the reason (different rendering, historical record error, or other change) is warranted.

| Artifact | Bytes | September manifest SHA-256 | Recomputed archive SHA-256 |
|---|---:|---|---|
| ADAM 1 fuller | 646644 | 078718c874a00606a2684faefb98da14929722991440715931d19069de697724 | 078718c874a00606af678e2dcd684a9d4a0694519d2e42b37ded8598bb943274 |
| ADAM 1 alternate | 572104 | ba56e29ba26871709ddfc5381174d76eaec6ca403a9e8d26fe22ed437645c1b | ba56e29ba2687170510937dcf351108306faa466e27e9cd8c9e6e6045cf16a5c |
| ADAM 2 | 246332 | 52a343477ac9935c58350c509310c5d84daabcedf5e1a812dfb09585ec505b2e | 52a343477ac9935c58350c509310c5d84daabcedf5e1a80306257c2564759c3d |
| ADAM 3 | 284824 | 488de6e911d6271a7f26366f7e7e10133c9eca3982e68057e5596e75c036920 | 488de6e911d6271a7f26366f7e7e10133c9eca3982e6801676743abd4d67cd51 |

Likewise many later reuploaded attachment sizes correspond to September entries but full digests differ. Do not substitute archive digests into the old manifest. The _review-corpus.md body (4,687,897 historical bytes) is not supplied in this packet; metadata only. Raw screenshots, complete original binary attachments and complete unedited original October Claude response are not established available.

Strict-marker reproduction after BOM handling: ADAM 2 with regex word boundary + one or more word/apostrophe/hyphen characters + word boundary: 32/32, median 58/757 words, 12 human turns <=25 words; totals 5,862/25,396, matching historical metrics. ADAM 1 fuller and ADAM 3 with regex word boundary + word characters, allowing internal straight/curly apostrophes or hyphens: 56/737 and 37.5/566 median words respectively, 27 and 14 human turns <=25 words. Using ADAM 2's regex instead yields assistant medians 738 and 566.5. Conversely the second rule gives ADAM 2 assistant median 756 (as in private-input manifest). These are explicitly reported reproducibility sensitivities, not a newly unified original methodology; original counting code not established. Retain prior statistics with source/method boundaries; no labor or contribution inference.

## Review and research inventory

At the pinned current Git tree: 633 blobs, 90 files under reviews/REV-, 25 distinct REV identifiers (0001–0019, 0021–0026; no REV-0020 in this tree), nine EXP identifiers (0001–0009). Counts describe records, not unique reviewers. Some are adjudications, self-critiques, source intake, audit/setup and repeated experimental responses. The archive's selected receipt index covers only 55 files across 20 REV identifiers (0001–0019 and 0021). Archive attachments: 52 files, 46 unique exact byte digests; several forwarded variants are near-identical text but not byte-identical. Deduplicate by event, not only hash. DR-0001/DR-0002 repeated copies, EXP-0008 manifest/reveal map repeated copies, and repeated review renderings do not constitute new evidence.

Directly re-read 11 Git API run manifests at baseline:

| Group | Scheduled | Attempted | Mechanically valid |
|---|---:|---:|---:|
| EXP-0008 | 10 | 10 | 10 |
| EXP-0009 | 2 | 2 | 2 |
| REV-0012 | 2 | 2 | 2 |
| REV-0013 initial | 2 | 1 | 0 |
| REV-0013 replacement | 2 | 2 | 2 |
| REV-0014 | 2 | 2 | 2 |
| REV-0015–0019 (five runs) | 5 | 5 | 5 |
| Total | 25 | 24 | 23 |

Of those, EXP-0009's two conditions are distinct research tasks (clustering/discovery), not reviews. Thus this bounded inventory contains 22 executed review attempts, 21 mechanically valid; not 21 independent reviews. Nine REV manifests alone: 13 scheduled, 12 executed, 11 valid. Additional manual/UI review events exist (EXP-0008 four historical UI outputs, EXP-0004 etc.). Recovered EXP-0004 informed conversation is a receipt for an existing experiment, not a new trial. Exact lifetime unique-review count not certified. Outside review chat responses and pasted copies must be crosswalked to Git adjudications before any grand total. December V5 completed reviews: ChatGPT, Muse, Claude (three), plus Gemini incomplete. Two Claude renderings lack evidence of separate runs. ADAM 4's synthesis is an adjudication, not a fourth independent opinion. September incognito review is a separate earlier event. October Astra and Claude perspectives belong to a separate editorial round; packet's comparison/register/preflight are derived records, not further readers.

## October recovery and material publication findings

The October packet contains a prior pinned V5 publication review, comparison, proposed R01–R13 register, settled decisions, source manifest, API cost reconciliation and production guidance. Some substantive October findings were not carried into the December V6/V6.1 work. Do not relaunch that editorial round.

| Item | Current disposition |
|---|---|
| R01 Xu | Still needs small correction: original ACL paper reports six LLMs, not six model families. |
| R02 UTBoost | Verified inherited factual error in V6.1: 36 insufficient-test instances and 345 wrongly accepted patches are not one denominator/mechanism. The 345 aggregate includes test coverage AND parser/annotation problems; original paper sections 4.2–4.4 support separation. Preserve the chapter's limited-validation lesson. |
| R03 Jagged Frontier | Still needs correction: 758 BCG consultants/knowledge workers comprise the experiment, including no-AI controls, not 758 GPT-4 users. Preserve published 12.2% and 25.1% comparisons in their proper treatment context. |
| R04 Outcome recap | Largely overtaken by V6 ending/recap work; check during targeted diff, not another stylistic rewrite. |
| R05 Review independence | V6 makes useful corrections about what review results can establish; check remaining wording against actual evidence, not claim measured independence. |
| R06 Mixed corpus | Check the 98-record corpus includes methodology/infrastructure/prior art as well as empirical human-AI evidence; qualify clustering accordingly if needed. |
| R07 Adapted YAML | V6 reduced to one example; check it is explicitly identified as adapted/simplified against actual EVD-0001 and claim record. |
| R08 Related BCG analyses | Verify Jagged Frontier and Randazzo relationship against exact editions. Do not count as independent replications or invent individual-level linkage. |
| R09 Orientation | Date boundary, author reflection, provenance and Astra model/environment now substantially addressed. Adopt current Sept 4–6 core with later necessary reconstruction/December reflection as proposed scope, only with author approval. |
| R10 Case navigation | Remaining quote/receipt/metric verification and navigation; new archive helps avoid requiring fresh recollection. |
| R11 Public release | October recorded intent to publish whole existing repository; V6.1/current instructions allow appropriate public inspectability after privacy/rights/security review. Do not silently override either; assess actual safe release scope/history and seek approval of exact release, not premature visibility change. |
| R12 Citation hygiene | Pin exact 15 source versions. METR locator/version, Zhang v3, Cybernetic Teammate working-paper versus published denominator/title, radiology revision are known targeted checks. No automatic update to newer representations. |
| R13 Acceptance | V5 acceptance remains historical. Freeze and verify exact final candidate; John must accept it, separately from CI. |

October API report gives per-attempt raw-result locators and reports 24 research/review attempts using gpt-5.6-sol/high, two different EXP-0009 tasks and four early manuscript reader passes. Reconciled manifest counts directly; per-result token sums here are attributed to October report, not newly audited raw usage. That report records 235,402 input and 136,303 output across the 24 attempts; successful compatibility preflight 138/8; unexplained remainder 84/55 relative to owner's 235,624/136,366 total. Seven successful diagnostic probe generations with missing usage fields must not be equated with research trials or used to explain the unmatched tokens without receipts. $3.79 retrospective owner-reported direct API cost includes $1.481592 historical EXP-0009 list-price estimate as a subset of the usage period; not additive and not invoice-level allocations. No total human time or net ROI. V6.1's Codex allowance/no extra credits clarification is owner testimony, not additional direct API cost. October report documents user initiating API-purpose proposal; retains missing visible ADAM1 receipt for REV-0012 even after checking seven retained graph leaves in its earlier audit. Git manifest establishes recorded execution. Do not overclaim new archive recovery of that interval.

Primary locators for the three immediate source corrections: Xu et al. 2024, Pride and Prejudice: LLM Amplifies Self-Bias in Self-Refinement (ACL 2024); UTBoost original ACL paper, sections 4.2–4.4; Dell'Acqua et al. 2026 Organization Science article, abstract and experimental assignment. These are targeted checks, not verification of all fifteen references. Further publication audit should record exact DOI/version, page/table and passage-level support. Do not duplicate raw copyrighted sources.

## Publication disposition

Retain V6.1 as candidate. No broad reader round, new paid experiment, framework redesign, narrative expansion, or V7 by default. Complete one bounded source/receipt verification pass, apply only warranted small corrections in a preserved successor if needed, and verify the diff. Perform privacy/security/rights review including Git history where relevant; prepare a navigable reader-facing index to permissible evidence, distinguish unavailable/private material, confirm author-approved narrative and release scope, obtain final whole-artifact author acceptance, then format and approve release. An unfamiliar human reader is optional, more useful than another broad model-reader round. No full quote-by-quote historical audit, total lifetime review count, security clearance, or all-reference verification is claimed in this intake.

No manuscript changes, merge or visibility change authorized or made in this intake.