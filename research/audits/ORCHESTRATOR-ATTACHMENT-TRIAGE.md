# Orchestrator Attachment Triage

## Purpose

The full ADAM exports reference attachment bodies that are not always embedded in the exported Markdown. John has preserved those files locally outside the repository. This register prevents us from either inventing missing content or asking for every file indiscriminately.

Statuses:

- `not_needed_now` — surrounding chat + durable repo artifact already establish the relevant event.
- `useful_if_needed` — may improve quotation/provenance later, but not currently blocking reconstruction.
- `request_before_publication` — exact raw artifact should be recovered before publishing a scene or claim that depends materially on it.
- `research_source` — primary/source material rather than missing interaction evidence; use the existing source/evidence system.

## ADAM 1 references

| Referenced file(s) | Role in conversation | Current status | Reason |
| --- | --- | --- | --- |
| `the-ai-skills-playbook.pdf`, `workspace_with_gemini_prompting_guide.pdf` | early landscape/prompt-guide specimens | `research_source` | already part of source landscape; not needed to reconstruct the human-orchestrator loop |
| `DR-0001.md` | first broad Deep Research gap-mapping result | `useful_if_needed` | downstream intake/decisions and the chat response preserve the consequential changes; exact raw report useful only if quoting how Deep Research framed a discovery |
| large PDF batch (`w33949.pdf`, ACL/EMNLP/arXiv/NBER/etc.) | primary research acquisition | `research_source` | use canonical source/EVD records and exact reviewed representations rather than chat attachment filenames |
| `Pasted markdown.md` | first zero-context adversarial repo review | `not_needed_now` | full raw review is already mirrored in `REV-0001-zero-context-adversarial-review.md` |
| `Pasted markdown(1).md` and `Pasted markdown(2).md` | early blind/informed claim-review results | `useful_if_needed` | formal experiment/review artifacts preserve the methodological result; raw attachment only needed for verbatim reconstruction beyond existing receipts |
| `Pasted markdown(3).md` through `Pasted markdown(8).md` | additional blind/informed claim/framework critique results | `useful_if_needed` | later review/experiment artifacts and adjudications preserve the actionable criticism; request exact attachment only if a manuscript scene quotes the raw critic |
| `Pasted markdown(9).md` | second zero-context repo review that exposed upstream evidence-selection bias and other next-level defects | `not_needed_now` | raw response is mirrored as `REV-0008-zero-context-adversarial-review-v2.md` and its adjudication; no need to pay local-processing cost |
| `Pasted markdown(10).md` | review-return placeholder in export | `useful_if_needed` | surrounding export is structurally odd here; request only if a later chronology gap cannot be resolved from Git/review records |
| `Pasted markdown(20260905-215034).md` | blind framework-autopsy result / framework kill | `request_before_publication` | the framework death is central narrative material; Git artifacts establish the decision, but exact raw review should be recovered before using verbatim critic language not already preserved in repo |
| `Pasted markdown(20260905-232336).md` | casual multi-persona/audience reaction review; Large Hadron Collider joke | `useful_if_needed` | useful voice/audience artifact, not formal evidence; exact text only needed if that line is published/attributed to the outside review |
| `DR-0002.md` | prior-art / build-vs-borrow Deep Research result | `useful_if_needed` | downstream crosswalk, source intake, REV-0010/11/12, and DEC-0011 are much stronger durable evidence of what changed |
| `Pasted text(2).txt` | API diagnostic output during harness debugging | `not_needed_now` | the scene is adequately supported by preserved probe/harness history plus the subsequent correction; raw diagnostics add little reader value |
| `Pasted text(3).txt` | final API diagnostics + human admission that the key had been entered incorrectly | `request_before_publication` | exact scene is a strong candidate; the human line is in the transcript, but the immediately preceding raw diagnostic output should be available if publication claims details about what succeeded/failed |
| `_review-corpus.md` | concatenated DR-0002 extracted primary-source text used for source-bounded adjudication | `research_source` | important for historical research reproducibility, not necessary for the human-orchestrator narrative; canonical source/EVD chain is preferred |
| DR-0002 zip/manifests/acquisition reports | local mechanical acquisition/intake receipts | `useful_if_needed` | Git contains the durable result and lineage; local binaries only needed for a provenance audit or exact reproduction |

## ADAM 2 references

| Referenced file | Role in conversation | Current status | Reason |
| --- | --- | --- | --- |
| `Pasted text(4).txt` | Brain Swap handoff supplied to ADAM 2 | `request_before_publication` | central state-recovery scene. Git proves the handoff was stale, but exact handoff body is useful to distinguish what it contained from what Git recovered and what the human later had to restore |
| `Pasted markdown(20260907-070554).md` | separate less-contextual chat reviewing the evolving repo/manuscript/product architecture | `useful_if_needed` | useful recoverability observation, but not independent evidence. Request only if it becomes a manuscript scene or we need exact language from that reviewer |

## Files not worth requesting merely because they exist

Do not ask John to upload the full PDF/source archive, every DR-0002 extracted file, every generated run JSON, or every attachment that already has an exact Git mirror. Those belong to the existing research/provenance system and would mostly recreate a context-hoarding problem.

## Current local-help decision

**No Astra/Codex run is justified yet.** The two full conversation exports plus GitHub are sufficient for the current interaction reconstruction.

The first local ask should happen only when one of these conditions is true:

1. a central manuscript scene depends on exact text that is absent from both the export and Git;
2. we need to reconcile a chronology conflict that repository timestamps cannot resolve;
3. we decide to build a deterministic attachment manifest from John's local folder for preservation before publication.

If/when condition 3 becomes worthwhile, Astra can cheaply inventory the folder **without sending file contents to a model**: filename, size, SHA-256, extension, optional first-line/title metadata, and a mapping to attachment references in the two exports. That would be a local mechanical task and should not be mixed with manuscript interpretation.
