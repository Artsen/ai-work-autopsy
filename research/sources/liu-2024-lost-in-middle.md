# Source — Lost in the Middle

```yaml
id: liu-2024-lost-in-middle
title: "Lost in the Middle: How Language Models Use Long Contexts"
authors:
  - Nelson F. Liu
  - Kevin Lin
  - John Hewitt
  - Ashwin Paranjape
  - Michele Bevilacqua
  - Fabio Petroni
  - Percy Liang
published: "2024"
type: empirical-study
status: canonical

provenance:
  canonical_url: "https://doi.org/10.1162/tacl_a_00638"
  doi: "10.1162/tacl_a_00638"
  retrieved_at: "2026-09-04"
  local_archive: "ChatGPT Project Sources; public repo copy not yet staged"
  sha256: ""
  license: "CC BY 4.0"

summary: >
  Controlled evaluation of how language models use long input contexts. Performance often degraded when relevant
  information was placed in the middle rather than at the beginning or end, and adding more retrieved documents
  produced diminishing returns in an open-domain QA case study.

method:
  sample: "2,655 NaturalQuestions-Open queries plus synthetic key-value retrieval experiments"
  design: "Controlled manipulation of context length and position of relevant information"
  measures: "Question-answering and retrieval accuracy"
  important_limitations:
    - "Evaluated older model generations including GPT-3.5-Turbo and Claude 1.3"
    - "Controlled retrieval tasks are not identical to conversational project work"

claims_supported: []
claims_weakened: []
useful_quotes: []

what_it_establishes:
  - "Long-context capacity and reliable use of every piece of context are different things."
what_it_does_not_establish:
  - "That long contexts are always harmful."
  - "That newer frontier models retain the same exact positional behavior."

used_in: []
notes: []
```
