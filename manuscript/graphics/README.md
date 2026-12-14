# AI Work Autopsy — graphics workbench

**Status:** first three vector prototypes, December 14, 2026. Text baseline: [V6.2](../v3/AI-WORK-AUTOPSY-V3.1-READER-DRAFT-v6.2.md), blob `6c743b451cfe3e254dc98618a5e4595ab7159e0f` at `0cbf147b4e05a453f14caf55865c222dd33c1971`. Figure IDs are production identifiers, not final publication numbering. No figures are inserted in the manuscript yet.

Open [preview.html](preview.html) in a browser from a local checkout. SVG is the editable master format: text, lines, shapes and arrows are native SVG elements, without raster embedding, external image assets, scripts, or embedded fonts. PNG/WebP are optional derivative exports; the manuscript/layout should prefer vector masters where supported.

## Initial figures

| ID | Proposed placement | Master |
|---|---|---|
| 01 | Opening, after the September 4–6 date anchor | [Weekend timeline](figures/01-weekend-timeline.svg) |
| 02 | Chapter 1, after the observed-loop paragraph | [Orchestrator loop](figures/02-orchestrator-loop.svg) |
| 03 | Chapter 7, after “The software had passed. The proposal had lost.” | [Source migration](figures/03-source-migration.svg) |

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

## Visual treatment and checks

- Warm paper `#f4f2eb`, ink `#111111`, muted type `#55534f`, red `#b42930`. Red highlights a consequential rejection or human steering; shape, text and line style preserve meaning without color.
- Arial/Helvetica sans serif and DejaVu Sans Mono/Courier New fallbacks; no font redistribution. Final publication font selection and print proofs remain open.
- 960-unit SVG widths, intentional figure-specific heights, no decorative photography. Body labels use at least 23 units except small technical annotations. Aim for full text-column width; proof at final trim size before publication.
- SVG XML parsed and rasterized at 2× in the authoring environment; full-size previews visually checked. Local PNG and lossless WebP exports are derivatives, not canonical data. No claim of final print-layout approval.
- Future figure candidates: visible turn lengths, framework retirement, cost measurement boundary, source/evidence/claim/manuscript, and five questions. Choose final placement/order after author reviews these prototypes. Do not add a replacement framework or graph unrelated study metrics on a common performance scale.
