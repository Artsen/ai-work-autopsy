# Source — Impact of Code Context and Prompting Strategies on Automated Unit Test Generation

```yaml
id: walczak-2026-unit-test-generation
title: "Impact of Code Context and Prompting Strategies on Automated Unit Test Generation with Modern General-Purpose Large Language Models"
authors:
  - Jakub Walczak
  - Piotr Tomalak
  - Artur Laskowski
published: "2026"
type: empirical-study
status: candidate

provenance:
  canonical_url: "https://doi.org/10.1016/j.jss.2026.112834"
  doi: "10.1016/j.jss.2026.112834"
  retrieved_at: "2026-09-05"
  local_archive: "No local Project Source; final publisher PDF paywalled. Public author manuscript located via ResearchGate."
  sha256: ""
  license: "Do not archive publicly until version-specific license is confirmed; public author-manuscript metadata reports a CC license"

summary: >
  Exploratory study of automated unit-test generation using six general-purpose LLMs on 12 custom Python methods,
  varying code context and prompting strategy. Public publisher highlights/abstract report strong branch coverage but
  materially lower mutation scores and systematic omissions of robustness cases such as None, infinity, and NaN.

method:
  sample: "12 custom-developed Python methods; six LLMs"
  design: "Comparative experiment varying context level and simple versus sequential multi-turn prompting"
  measures: "Compilation success, branch coverage, mutation score, test uniqueness/redundancy"
  important_limitations:
    - "Very small handcrafted code sample"
    - "Final publisher PDF not reviewed yet"
    - "Need to verify exact version/license and tables from the public author manuscript before creating EVD records"

claims_supported: []
claims_weakened: []
useful_quotes: []

what_it_establishes: []
what_it_does_not_establish:
  - "No claim should rely on this source until the full public manuscript is reviewed."

used_in: []
notes:
  - "No reason to pay the publisher fee: a public author manuscript exists."
  - "Potentially useful for distinguishing coverage metrics from fault-detection adequacy."
```
