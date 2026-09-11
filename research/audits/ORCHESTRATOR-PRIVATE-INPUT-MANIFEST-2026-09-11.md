# Orchestrator private-input manifest — 2026-09-11

Status: derived metadata only. Raw private transcripts and raw private attachment bodies are **not** committed here.

Purpose: make future BRAINSWAPs cheap. A successor should be able to treat ADAM 1–3 as compiled history and ask John only for the immediately preceding orchestrator transcript plus genuinely new private files, unless one exact historical artifact becomes necessary for a new unresolved question.

## Successor contract

A future orchestrator should **not** ask John to re-upload ADAM 1, ADAM 2, ADAM 3, their old attachment packets, or the historical PDF corpus merely to regain context.

Instead:

1. verify the current repo and the latest BRAINSWAP against live Git;
2. read the derived reconstruction/audit files listed below;
3. treat the raw private exports as already inspected historical sources;
4. ask for an old raw file only when an exact unresolved quote/version/byte/visual question requires it;
5. otherwise request only the immediately preceding orchestrator transcript and files introduced during that orchestrator session.

Raw private source absence in a future chat does **not** erase the derived Git record, but the derived record must never be represented as a verbatim transcript substitute when exact wording matters.

## ADAM 1 transcript artifacts

| Local supplied filename | Bytes | SHA-256 | Role / note |
| --- | ---: | --- | --- |
| `ai-work-autopsy - [ADAM] Original Chat Session _ Orchestrator #0001(2)(2).md` | 646,644 | `078718c874a00606a2684faefb98da14929722991440715931d19069de697724` | fullest supplied ADAM 1 export; begins with original book question; parsed as 79 human + 79 ADAM turns |
| `ai-work-autopsy - [ADAM] Original Chat Session _ Orchestrator #0001(4).md` | 572,104 | `ba56e29ba26871709ddfc5381174d76eaec6ca403a9e8d26fe22ed437645c1b` | non-identical alternate export; begins later and has ordering irregularities; preserve as historical export, not authoritative replacement |

The fuller export is used for descriptive turn counts. Chronology still requires Git corroboration because the export itself contains ordering/coverage irregularities and ChatGPT session-tail loss is a known author-observed risk.

## ADAM 1 high-value attachment packet supplied

These were selected from the 67-file local folder because they are unique conversation/review/process artifacts rather than ordinary papers that can usually be resolved through canonical source identity.

| Original/role filename | Uploaded filename | Bytes | SHA-256 | Role |
| --- | --- | ---: | --- | --- |
| `DR-0001.md` | `DR-0001(1).md` | 79,841 | `523e0e8b3c0285fc481590f630b6ac8ba231a0475363f50e7a33ad12661df180` | first broad evidence-discovery report |
| `DR-0002.md` | `DR-0002(1).md` | 82,342 | `f6dd11901001bc01ee23b1185936b24c845a530987312e38956418959fd8f866` | prior-art / build-vs-borrow research report |
| `Pasted markdown.md` | `Pasted markdown(20260911-050218).md` | 18,661 | `0d912755dbf0eaa48c58cb360e3df2a7a7cd1c7682ebeed9076bf4dc63cdabdb` | zero-context repo/adversarial review; upload filename changed, content/size maps to original role |
| `Pasted markdown(1).md` | `Pasted markdown(1)(1).md` | 12,817 | `cf58c557db936990e82a983e41c935a6d3ecbed7259f977788f4ab8bf7982627` | reviewer artifact |
| `Pasted markdown(2).md` | `Pasted markdown(2)(1).md` | 11,238 | `d7bb6c3e34563567f86f4b7f4b4b6e032bf52fcfe5f1b35086e7998a316b58c` | reviewer artifact |
| `Pasted markdown(3).md` | `Pasted markdown(3)(1).md` | 13,604 | `ce8c68c40b6e95d671c2061f3abbb1431d4d547d44aee2c33921089e695b090e` | reviewer artifact |
| `Pasted markdown(4).md` | `Pasted markdown(4)(1).md` | 13,852 | `b469d6d22d185d5aa3fb2ae76f353238817ea1509904f9a5d2b2edfa020dba33` | reviewer artifact |
| `Pasted markdown(5).md` | `Pasted markdown(5)(1).md` | 16,612 | `6ddfa0ef181b522d93fbfb022249ce4084e0511c09c01ad948f413369860720c` | reviewer artifact |
| `Pasted markdown(6).md` | `Pasted markdown(6)(1).md` | 19,338 | `aab9e69ac74887e74867b7dd168014775764372373765345bb4f6cc15e22dedf` | reviewer artifact |
| `Pasted markdown(7).md` | `Pasted markdown(7)(1).md` | 16,121 | `9b0f1936a18b4d25f26f5e8c5399b959fb8d4efcad714567ca7953571425e2a7` | reviewer artifact |
| `Pasted markdown(8).md` | `Pasted markdown(8)(1).md` | 15,628 | `45577f52b2bd613a65cd63bf30038fe8d57862447f091bb075e42e58c1bc0a0d` | reviewer artifact |
| `Pasted markdown(9).md` | `Pasted markdown(9)(1).md` | 23,922 | `c3eca3edb173291f932c192c85ec8cf0ec31e0efcdf9f1e136898516511aa980` | later zero-context adversarial review |
| `Pasted markdown(10).md` | `Pasted markdown(10)(1).md` | 16,418 | `6f046169ec6c827e82a2c19321c5a93c48dabcc978e0a736bc38f0ed8dc7e232` | duplicate bytes of the next file |
| `Pasted markdown(20260905-215034).md` | `Pasted markdown(20260905-215034)(1).md` | 16,418 | `6f046169ec6c827e82a2c19321c5a93c48dabcc978e0a736bc38f0ed8dc7e232` | exact duplicate of `Pasted markdown(10).md`; count as one artifact, not two observations |
| `Pasted markdown(20260905-232336).md` | `Pasted markdown(20260905-232336)(1).md` | 16,911 | `099680c37fb5e3383190e3b42c11dbda5ba10e05dcd2395ac2c81850db0a0f62` | audience/persona review artifact |
| `Pasted text(2).txt` | `Pasted text(2)(1).txt` | 13,220 | `1909a9e0ee9ac81b358855ad663499028d5fbe2c21b7025905128bf4d4cb0274` | failed API diagnostic receipt |
| `Pasted text(3).txt` | `Pasted text(3)(1).txt` | 13,016 | `87dddd24b931590e915e99fa048626c09f42c9f96faf4b418807cc453cf20b06` | successful API diagnostic receipt / credential-error episode context |
| `manifest.json` | `manifest(1).json` | 2,270 | `b06018085c70aee7df4f69e922a3bf4ac935c8f590de5a06a3ac8cb543811fb` | EXP-0008 successful 10/10 controlled API run manifest |
| `reveal-map.json` | `reveal-map(1).json` | 10,359 | `55287e0e5fefee54b5e79298e411bf0b2f81b0af3e288c281cf21ff8c7f5f5c` | withheld condition/configuration reveal map for EXP-0008 coding packet |
| `_review-corpus.md` | `_review-corpus(1).md` | 4,687,897 | `072f2323bae2f992bf0800a9c571463574eab750b40acde358576da01cf06365` | assembled DR-0002 extracted-text corpus ADAM reviewed; private research input, not to publish wholesale |

Historical research PDFs from the same folder are **not** required as chat context by default. Resolve them through source records/DOIs/arXiv/canonical online representations; request original bytes only when exact representation identity matters.

## ADAM 2 transcript + attachments

| Local supplied filename | Bytes | SHA-256 | Role / note |
| --- | ---: | --- | --- |
| `ai-work-autopsy - [ADAM 2] Branch of Original Chat Session _ Orchestrator #0002(2)(2).md` | 246,332 | `52a343477ac9935c58350c509310c5d84daabcedf5e1a812dfb09585ec505b2e` | ADAM 2 export; parsed as 32 human + 32 ADAM turns by strict marker parsing |
| `ai-work-autopsy - [ADAM 2] Branch of Original Chat Session _ Orchestrator #0002(4).md` | 246,332 | `52a343477ac9935c58350c509310c5d84daabcedf5e1a812dfb09585ec505b2e` | exact duplicate upload; same artifact, not a second transcript |
| `Pasted text(4).txt` | `Pasted text(4)(2).txt` | 24,213 | `0e57671e20f4481c1cd337a7db36c1bf70f15217d86772734c47938142a61e1a` | Brain Swap handoff entering ADAM 2 |
| `Pasted markdown(20260907-070554).md` | `Pasted markdown(20260907-070554)(2).md` | 12,952 | `b4111ef48b5a348437234dd35dbe528c199246720980cc6db0457b4d20955615` | outside review/status artifact supplied during ADAM 2 |

## ADAM 3 transcript + attachments

| Local supplied filename | Bytes | SHA-256 | Role / note |
| --- | ---: | --- | --- |
| `ai-work-autopsy - [ADAM 3] Branch of Original Chat Session _ Orchestrator #0003(1).md` | 284,824 | `488de6e911d6271a7f26366f7e7e10133c9eca3982e68057e5596e75c036920` | ADAM 3 export; 36 human + 36 ADAM visible turns |
| `Pasted markdown(20260907-171648)(2).md` | same | 38,464 | `61fe27c59b1177048807c5bb77e09d38057e4c256a0393f4989b6c9b9345959` | Brain Swap/handoff context entering ADAM 3 |
| `Pasted markdown(20260907-184351)(2).md` | same | 10,281 | `8b8ab5b30dc386283f8af9e149f05661c4c1f7ea97a405521bad496469306878` | outside/Astra V2 manuscript review |
| `Pasted markdown(20260908-165628)(2).md` | same | 19,567 | `d5c4af4f0e9a7171c563025c2657abdfc8ea28e88963aa27c99934828a24b0d6` | outside discussion about academic/researcher positioning |
| `Pasted markdown(20260910-080537)(2).md` | same | 20,147 | `a48334544650a5884ac3728d1236c0308ae76270232dc2001111326d9fb73e4d` | outside whole-book V3.1 reader review |

ADAM 3 also received ADAM 1/2 transcript exports during its reconstruction work. Those are represented above rather than duplicated here.

## Derived Git artifacts a successor should read instead of requesting old uploads

At minimum:

- `manuscript/v3/V3.1-V3-AUTHOR-READ-ADJUDICATION-2026-09-11.md`
- `manuscript/v3/ADAM3-TRANSCRIPT-RECONSTRUCTION-2026-09-11.md`
- `research/audits/ORCHESTRATOR-FULL-EXPORT-RECONSTRUCTION.md`
- `research/audits/ORCHESTRATOR-WEEKEND-CHRONOLOGY.md`
- `research/audits/ORCHESTRATOR-INTERACTION-CODEBOOK.md`
- `research/audits/ORCHESTRATOR-INTERACTION-EVENTS-v1.md`
- `research/audits/ORCHESTRATOR-TURN-METRICS.md`
- `research/audits/ORCHESTRATOR-ATTACHMENT-TRIAGE.md`
- this manifest

## Interaction-shape summary

Visible export measurements are descriptive only; they are **not contribution accounting**.

| Session | Human turns | ADAM turns | Median human words | Median ADAM words | Human turns <=25 words |
| --- | ---: | ---: | ---: | ---: | ---: |
| ADAM 1 fuller export | 79 | 79 | 56 | 737 | 27 |
| ADAM 2 | 32 | 32 | 58 | 756 | 12 |
| ADAM 3 | 36 | 36 | 37.5 | 566 | 14 |

The cross-session pattern supports only the bounded observation that visible prompt length poorly represents the size or consequence of the surrounding work interval. It does not measure causal contribution, intellectual ownership, effort, or value.

## Known limitations / unresolved private-source issues

- ChatGPT session-limit behavior may drop tail messages from exports after a session is left/reopened; this is author-observed behavior and must not be converted into exact missing-message counts without corroboration.
- ADAM 1 export ordering is not reliable enough to use transcript adjacency as the sole chronology.
- The alternate ADAM 1 export is historical input evidence, not a simple `broken`/`correct` binary until exact overlap/attachment chronology is fully reconciled.
- Exact private raw wording should be requested again only when a publication decision depends on a quote or detail that was not preserved in a derived artifact.

## Future BRAINSWAP upload rule

Default expectation for ADAM N -> ADAM N+1:

- upload **ADAM N's transcript export**;
- upload only **files first introduced during ADAM N** that are not already durably represented in Git/canonical source records;
- do **not** re-upload ADAM 1–(N-1) or their old attachment sets;
- preserve a new private-input manifest delta when the new packet contains nontrivial unique artifacts.

If a successor asks for the whole historical packet without naming a specific unresolved need, it has failed the handoff design.
