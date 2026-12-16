# AI Work Autopsy · Illustrated V6.2

John Crafts approved all ten figures, including the revised 04–09. The [December 15 freeze](../v3/V3.1-V6.2-AUTHOR-ACCEPTANCE-2026-12-15.md) keeps the manuscript separate from layout. Open either HTML file in a local checkout to see the images.

- [Reading proof](reading-proof.html) includes the opening, nine chapters, references, all ten illustrations and the approved front cover. The index links to individual chapters and figures. Use **Enlarge** to inspect details or **Hide figures** to read the text alone.
- [Figure gallery](preview.html) includes descriptions, editable masters, outlines and PNG downloads.
- [Approved front cover](cover/AI-Work-Autopsy-Cover-Proof-02.png) is the 1024 × 1536 RGB image John Crafts selected on December 15, 2026. The printer paper forms a 3D-modeled Möbius strip. The red diagonal and generated lettering come from [proof 01](cover/AI-Work-Autopsy-Cover-Proof-01.png), retained for design history. Print dimensions, bleed, spine and back cover depend on the chosen edition.

## Where the figures appear

The numbers identify the artwork. This table follows reading order so the numbers stay stable if placement changes.

| ID | Text location | Editable SVG | What to check |
|---|---|---|---|
| 01 | Opening | [Weekend timeline](figures/01-weekend-timeline.svg) | Eastern time, selected events |
| 02 | Chapter 1 | [The working loop](figures/02-orchestrator-loop.svg) | Who steered, executed and returned evidence |
| 04 | Chapter 1 | [Turn lengths](figures/04-turn-shapes.svg) | Median visible words in the saved transcripts |
| 05 | Chapter 3 | [Stale handoff](figures/05-stale-handoff.svg) | The review results preceded the new conversation |
| 06 | Chapter 5 | [Retiring the framework](figures/06-framework-death.svg) | The questions survived the fixed sequence |
| 07 | Chapter 6 | [Study outcomes](figures/07-study-outcomes.svg) | Five different outcomes, each with its own comparison |
| 03 | Chapter 7 | [Source migration](figures/03-source-migration.svg) | The first read-only audit, 77 records |
| 08 | Chapter 7 | [Costs and unmeasured time](figures/08-measured-vs-not.svg) | The experiment estimate falls inside reported usage |
| 10 | Chapter 8 | [Five questions](figures/10-five-questions.svg) | The five chapter prompts |
| 09 | Chapter 8 | [From paper to manuscript](figures/09-source-evidence-claim.svg) | Two evidence records from one study |

The [verification record](../../research/audits/V6.2-PUBLICATION-VERIFICATION-2026-12-15.md) gives the sources and interpretation limits. The [text](../v3/AI-WORK-AUTOPSY-V3.1-READER-DRAFT-v6.2.md) stays authoritative. The reading proof is a layout copy.

## Files and reproduction

- [figures/](figures/) contains the ten approved native SVG masters. Preserve live text when editing. [outlined/](outlined/) contains the display copies from the illustrated proof, with lettering converted to paths to keep font substitutions from moving labels. Keep the descriptions in both HTML files when embedding these copies. [exports/](exports/) contains the 2× PNGs.
- [SHA256SUMS](SHA256SUMS) covers those 30 files. From this directory run `sha256sum -c SHA256SUMS` on a checkout with LF line endings. [The freeze tests](../../tests/test_v62_freeze.py) check the approved cover separately and verify that the reading proof and gallery point to it.
- [layout.html](source/layout.html) is the input for 04–09. The archived HTML had earlier wording for 05, 07, 08 and 09. The working source now reproduces all six approved SVGs byte for byte. The other four masters are authored directly as SVG.
- Run `python source/check.py` from this directory to typeset in a temporary folder, compare with the six masters and measure text bounds and clearances with Inkscape. The check leaves the approved files untouched. To produce a revision, work in a separate copy. Running `python source/render.py` directly writes the six editable SVGs in that copy.
- The verified environment used PyMuPDF 1.26.6, lxml 6.1.1, fonttools 4.61.1 and Inkscape 1.4. The renderer expects DejaVu Sans, DejaVu Sans Mono and Liberation Sans under `/usr/share/fonts/truetype` or the equivalent `FIGURE_FONTS` directory. Geometry checks also exercise Noto Sans, Noto Sans Mono, Nimbus Sans and Liberation Mono. No fonts are bundled.

## Original production notes for 01–03

### FIG-01 — A weekend, not months.

Caption: Selected Git-backed milestones from the September 4–6 core investigation and the later manuscript reconstruction and December editing. Times are Eastern, rounded down to the displayed minute; event spacing is editorial, not proportional to elapsed time or effort.

Alt text: The repository is initialized late September 4. The five-verb framework is retired September 5. September 6 includes the Brain Swap, a read-only source audit, framework-blind experiment merge, and omitted-evidence intake. September 7–11 is reconstruction and drafting; December 13–14 is author acceptance of V5 and later repairs.

Evidence: [Weekend chronology](../../research/audits/ORCHESTRATOR-WEEKEND-CHRONOLOGY.md), [V5 acceptance](../v3/V3.1-V5-AUTHOR-ACCEPTANCE-2026-12-13.md), [V6 repair](../v3/V3.1-V6-PUBLICATION-REPAIR-AUDIT-2026-12-13.md), [V6.2 repair](../v3/V3.1-V6.2-PUBLICATION-FACTUAL-REPAIR-2026-12-14.md). Main Git anchors: `3e5e3dc`, `ac1f018`, `4226d5b`, `45315bc`, `35a4197`. Brain Swap interval is the chronology's Git-backed reconstruction, not a measured human work interval.

### FIG-02 — The actual working loop

Caption: A simplified representation of the observed ADAM 1–3 collaboration. The branches distinguish direct tool execution from local work mediated by John; Git carries durable state across turns. This is descriptive, not a validated or mandatory workflow.

Alt text: John steers. ADAM checks Git state and decomposes work, then uses direct tools or routes local execution through John to Astra. John returns local receipts. ADAM adjudicates the result and records changes or no change; John accepts, rejects or redirects the next turn.

Evidence: [Cross-ADAM reconciliation](../../research/audits/ORCHESTRATOR-CROSS-ADAM-RECONCILIATION-2026-09-11.md) and [weekend chronology](../../research/audits/ORCHESTRATOR-WEEKEND-CHRONOLOGY.md), especially phases 5–7. Git reads/writes can happen throughout a real tool interval; the arrows identify roles and relationships rather than exact execution ordering. No human/AI contribution or productivity estimate is implied.

### FIG-03 — The software passed. The proposal lost.

Caption: The first DEC-0007 read-only audit found 28 of 77 source records fully mapped under the proposed rules, with 49 containing at least one unresolved mapping. Even the mapped proposals still required policy ratification; no source migration occurred in the audit.

Alt text: A unit chart with 28 solid squares and 49 diagonally marked squares. Each represents one source record. The audit completed without changing source files, but the proposed automatic migration was not justified.

Evidence: [First dry-run report](../../research/audits/DEC-0007-source-state-dry-run.md), [validation receipt](../../research/audits/DEC-0007-source-state-dry-run-validation.md). The chart represents records, not unresolved fields. Do not confuse this run with the later scoped dry run.
