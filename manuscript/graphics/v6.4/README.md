# AI Work Autopsy • V6.4 illustrations

[Illustrated proof](reading-proof.html) · [Gallery](preview.html) · [Manuscript](../../v3/AI-WORK-AUTOPSY-V3.1-READER-DRAFT-v6.4.md) · [Editorial notes](../../v3/V3.1-V6.4-EDITORIAL-REVIEW.md)

The [V6.3 proof](../v6.3/reading-proof.html) and [approved V6.2 files](../README.md) remain available. Open the illustrated proof from a local checkout or build the single-file export. Its fixed bottom bar fills with the page, starting at the cover and ending after the references. Each segment links to the corresponding chapter, opening or references. Fine lines mark sections. Hiding figures, enlarging an illustration or opening its description recalculates the positions. With scripting disabled the book and index work without the bar. The printed version omits the controls.

| Reader number | Artwork file ID | Subject |
| --- | --- | --- |
| 01 | 01 | Weekend, Monday prototype and review after approval |
| 02 | 02 | The working loop |
| 03 | 04 | Turn lengths, with the ADAM 1 limitation |
| 04 | 05 | Handoff and newer Git state |
| 05 | 06 | Why the five stages overlapped |
| 06 | 07 | Study outcomes with both math conditions |
| 07 | 03 | 77 sources and the rights-field recount |
| 08 | 08 | Reported spending and unknown labor |
| 09 | 10 | Five practical questions |
| 10 | 09 | One paper, two findings and a claim |

## Rebuild the review copies

Run these commands from the directory containing this file. Use a working copy when editing. The HTML layout is for IDs 04–09. IDs 01–03 and 10 are native SVG source files. The typesetter and clearance checker match the V6.2 tools. Dependencies include Pandoc, Inkscape, Python, PyMuPDF, lxml, fontTools, DejaVu, Liberation, Noto and Nimbus fonts. For other font locations set FIGURE_FONTS as described in the parent directory.

```sh
python source/render.py
python source/check.py
for figure in figures/*.svg
do
  inkscape "$figure" --export-text-to-path --export-plain-svg --export-filename="outlined/$(basename "$figure")"
done
python source/build.py --standalone /tmp/AI-Work-Autopsy-V6.4-Reading-Proof.html
python source/review.py /tmp/AI-Work-Autopsy-V6.4-Figure-Review.html
sha256sum -c SHA256SUMS
```

The build uses the original proof’s page styles and cover, then sets the new navigation and reads V6.4 directly from Markdown. The gallery links the editable and outlined files. The standalone export embeds the cover and ten outlined SVGs. No network connection is needed for reading. The project records require private GitHub access.

The comparison export uses the existing V6.3 proof and shows only the three revised illustrations. The generator checks the other seven outlined images against V6.3. To verify a checkout before editing, run the checksum command before rebuilding. The builder refreshes the inventory for a new export.

For this draft, the HTML artwork check covered 652 rendered lines across four font settings. Inkscape also measured the 94 live text labels in the four native SVG files at their default settings. Their bounds stayed on the artboard and clear of other text. The repository tests check the retained bibliography, artwork, navigation, inventory and migration counts.
