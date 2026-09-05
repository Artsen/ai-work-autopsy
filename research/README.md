# Research System

This directory is the evidence layer behind the project.

It should let a future reader answer five questions quickly:

1. What source did we actually review?
2. What did it actually establish?
3. Which small pieces of evidence did we extract from it?
4. Which claims in the manuscript rely on those pieces?
5. Where did we overreach, revise, or disagree?

## Structure

- `sources/` — one reviewed source record per source
- `evidence/` — atomic source-bounded findings, results, limitations, and framework elements
- `claims/` — one claim record per important manuscript claim
- `literature-map.md` — thematic map of the field
- `research-gaps.md` — questions we still need evidence for
- `deep-research/` — bounded research briefs/prompts used to fill those gaps
- `SOURCE_TEMPLATE.md` — provenance/source packet template
- `EVIDENCE_TEMPLATE.md` — atomic evidence template
- `CLAIM_TEMPLATE.md` — claim ledger template

The source library should be curated. "We downloaded it" is not the same thing as "we reviewed it."

The evidence layer exists because "this 70-page paper supports my sentence" is usually too mushy. A future reader or agent should be able to move through the chain explicitly:

`source -> evidence -> claim -> manuscript`

That chain is part of the product.
