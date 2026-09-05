# DEC-0002 — Deep Research is a source-discovery worker, not the author

```yaml
id: DEC-0002
date: 2026-09-04
status: accepted
title: "Use Deep Research to fill evidence gaps, not to write the report"

context: >
  The project will exceed any single model context window and needs broad external research. A tempting shortcut
  is to ask Deep Research to investigate the whole subject and write the whitepaper. That would optimize for a
  coherent-looking answer before we have an auditable evidence model, and it would make it difficult to distinguish
  sourced findings from synthesis, generic advice, and model interpolation.

options_considered:
  - option: "One giant Deep Research request that writes the report"
    advantages:
      - fast
      - superficially coherent
    problems:
      - weak provenance at the sentence level
      - difficult to audit omissions and overclaims
      - encourages generic synthesis
      - makes the final prose inherit the research agent's framing
  - option: "Use Deep Research as a bounded evidence-discovery worker"
    advantages:
      - research can be organized around explicit gaps
      - outputs can be normalized into source and evidence records
      - counterevidence can be requested deliberately
      - chapter writers later receive curated context packs instead of raw research dumps
    problems:
      - slower
      - requires ingestion and review after each research run

decision: >
  Deep Research will be given bounded research questions and asked to return candidate primary sources, methods,
  findings, limitations, counterevidence, and provenance. Its output is an intake packet, not manuscript prose.
  Nothing becomes canonical merely because Deep Research found or summarized it.

why:
  - "Research and writing should fail independently instead of sharing the same hallucination."
  - "The source -> evidence -> claim chain should exist before polished prose."
  - "Bounded research packets make context isolation possible later."

rejected_because: []
supersedes: []
superseded_by: []
related_claims: []
related_sources: []
related_commits: []
```

## Working rule

Deep Research is allowed to say, "I found this." It is not allowed to quietly upgrade that into, "therefore the book should say this."
