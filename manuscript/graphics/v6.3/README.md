# AI Work Autopsy • V6.3 illustrations

[Illustrated proof](reading-proof.html) · [Gallery](preview.html) · [Manuscript](../../v3/AI-WORK-AUTOPSY-V3.1-READER-DRAFT-v6.3.md) · [Editorial notes](../../v3/V3.1-V6.3-EDITORIAL-REVIEW.md)

This directory holds the new review copies. The approved [V6.2 files](../README.md) stay in the parent directory. Both proofs use the same approved cover PNG. Open the HTML in a local checkout. Each figure has an enlargement control and a plain text alternative.

| Reader number | Artwork file ID | Subject |
| --- | --- | --- |
| 01 | 01 | Weekend timeline through V6.2 approval |
| 02 | 02 | The working loop |
| 03 | 04 | Turn lengths, with the ADAM 1 limitation |
| 04 | 05 | Handoff and newer Git state |
| 05 | 06 | Why the five stages overlapped |
| 06 | 07 | Study outcomes with both math conditions |
| 07 | 03 | 77 source records |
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
python source/build.py --standalone /tmp/AI-Work-Autopsy-V6.3-Reading-Proof.html
sha256sum -c SHA256SUMS
```

The build uses the original proof’s page styles and cover, then sets the new navigation and reads V6.3 directly from Markdown. The gallery links the editable and outlined files. The standalone export embeds the cover and ten outlined SVGs. No network connection is needed for reading. The project records require private GitHub access.

The final clearance run checked 652 rendered lines across four font settings. The check measures text bounds and clearance from borders and adjacent text. The approved V6.2 checks and the V6.3 navigation and evidence checks live in the repository tests.
