# Source — Debating with More Persuasive LLMs Leads to More Truthful Answers

```yaml
id: khan-2024-debate
title: "Debating with More Persuasive LLMs Leads to More Truthful Answers"
authors:
  - Akbir Khan
  - John Hughes
  - Dan Valentine
  - Laura Ruis
  - Kshitij Sachan
  - Ansh Radhakrishnan
  - Edward Grefenstette
  - Samuel R. Bowman
  - Tim Rocktäschel
  - Ethan Perez
published: "2024"
type: empirical-study
status: canonical

provenance:
  canonical_url: "https://proceedings.mlr.press/v235/khan24a.html"
  doi: ""
  retrieved_at: "2026-09-05"
  local_archive: "Working-chat attachment: khan24a.pdf"
  sha256: ""
  license: "PMLR public proceedings; verify redistribution terms before committing PDF"

summary: >
  Tests adversarial debate as an oversight mechanism under controlled information asymmetry. Expert LLM debaters can
  access an underlying text while weaker LLM or human judges cannot. Debate substantially improves judge accuracy over
  naive and single-consultant baselines in this specific setup, and more persuasive debaters improve truth identification
  under debate while greater consultant persuasiveness can hurt.

method:
  sample: "QuALITY reading-comprehension tasks; LLM judges plus a large human-judge study with over 1,000 annotator hours"
  design: "Information-asymmetric comparison of naive, consultancy, debate, and interactive-debate oversight protocols"
  measures: "Judge answer accuracy under each protocol; effects of debater persuasiveness"
  important_limitations:
    - "Experts have controlled access to evidence the judge lacks; this is not a shared-hallucination setting"
    - "Quote tooling provides externally verified evidence from the source text"
    - "Token/latency cost and general workplace transfer are not established"

claims_supported: []
claims_weakened: []
useful_quotes: []

what_it_establishes:
  - "Adversarial debate can substantially improve weak human and LLM oversight under engineered information asymmetry."
  - "In the strongest reported condition, human judges reached 88% accuracy vs 60% naive, and LLM judges 76% vs 48% naive."
what_it_does_not_establish:
  - "That debate is a generally superior review strategy."
  - "That debate catches errors shared by both agents or caused by the user's bad premise."

used_in: []
notes:
  - "Useful positive counterweight to EVD-0022: debate can work, but conditions matter."
```
