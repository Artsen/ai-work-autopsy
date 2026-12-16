# AI Work Autopsy · V6.7

**Frozen for human review on December 16, 2026**

Download [reading-proof.html](reading-proof.html) using the raw file download on GitHub. Open the downloaded file in a browser. It contains the approved cover, all ten illustrations, text descriptions, the reading bar and four expandable records. The only file a reader needs is the HTML. Source links require a connection.

[Author acceptance](../../v3/V3.1-V6.7-AUTHOR-ACCEPTANCE-2026-12-16.md) · [Markdown edition](../../v3/AI-WORK-AUTOPSY-V3.1-READER-DRAFT-v6.7.md) · [Local figure gallery](preview.html) · [Checksums](SHA256SUMS)

## Artwork

The figure numbers follow reading order. The filenames retain the artwork IDs used in earlier editions. The SVGs below are the exact files embedded in the approved proof. Their lettering is stored as paths. The [front cover](../cover/AI-Work-Autopsy-Cover-Proof-02.png) is the approved cover from V6.2.

| Figure | Subject | Artwork |
| --- | --- | --- |
| 01 | The weekend timeline | [01-weekend-timeline.svg](outlined/01-weekend-timeline.svg) |
| 02 | Between human turns | [02-orchestrator-loop.svg](outlined/02-orchestrator-loop.svg) |
| 03 | Short prompts, long replies | [04-turn-shapes.svg](outlined/04-turn-shapes.svg) |
| 04 | What the handoff missed | [05-stale-handoff.svg](outlined/05-stale-handoff.svg) |
| 05 | What broke the sequence? | [06-framework-death.svg](outlined/06-framework-death.svg) |
| 06 | Better at what, exactly? | [07-study-outcomes.svg](outlined/07-study-outcomes.svg) |
| 07 | The first dry run | [03-source-migration.svg](outlined/03-source-migration.svg) |
| 08 | What we measured | [08-measured-vs-not.svg](outlined/08-measured-vs-not.svg) |
| 09 | Five questions | [10-five-questions.svg](outlined/10-five-questions.svg) |
| 10 | From paper to manuscript | [09-source-evidence-claim.svg](outlined/09-source-evidence-claim.svg) |

## Records

- [Ten reviewer responses as coded](records/AI-Work-Autopsy-10-reviews.csv)
- [The same 77 sources across two migration trials](records/AI-Work-Autopsy-77-sources.csv)

## Verify a checkout

From the repository root, run `python -m unittest discover -s tests -p 'test_v67_freeze.py'`. The test compares the proof and manuscript with the recorded hashes and compares the cover, SVGs and CSVs with the bytes inside the proof.

To verify the 14 entries in the [inventory](SHA256SUMS), run `sha256sum -c SHA256SUMS` in this directory. The inventory covers the HTML, Markdown, ten SVGs and two CSVs. The gallery and this guide are navigation aids.
