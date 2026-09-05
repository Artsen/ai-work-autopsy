# Source — Designing Human-AI Collaboration

```yaml
id: agarwal-2026-designing-human-ai-collaboration
title: "Designing Human-AI Collaboration: A Sufficient-Statistic Approach"
authors:
  - Nikhil Agarwal
  - Alex Moehring
  - Alexander Wolitzky
published: "June 2025; revised August 2026"
type: empirical-study
status: canonical

provenance:
  canonical_url: "https://www.nber.org/papers/w33949"
  doi: "10.3386/w33949"
  retrieved_at: "2026-09-05"
  local_archive: "Working-chat attachment: w33949.pdf (August 2026 revision)"
  sha256: ""
  license: "NBER copyright; short quotation with attribution permitted; do not redistribute PDF without permission"

summary: >
  Develops and experimentally validates a method for designing human-AI classification policies that may automate
  some cases and route others to humans with or without AI assistance. In an online fact-checking experiment,
  humans under-responded to AI predictions and reduced effort when AI predictions were confident. The estimated
  optimal policy automated confident AI cases and delegated uncertain cases to humans; direct AI assistance to
  humans added negligible value beyond selective automation in this setting.

method:
  sample: "Online fact-checking experiment; exact analytic N should be pulled from the methods tables before claim-level use"
  design: "Preregistered multi-stage experiment; AEA RCT AEARCTR-0013990; policy predictions validated out of sample"
  measures: "Classification accuracy, human probability assessments, response to AI predictions, effort crowd-out, policy performance"
  important_limitations:
    - "Binary classification/fact-checking setting, not open-ended generative knowledge work"
    - "Optimal routing depends on the specific joint distribution of human and AI information in the task"
    - "The paper does not show that selective automation is universally better than collaboration"

claims_supported: []
claims_weakened: []
useful_quotes: []

what_it_establishes:
  - "Blanket human-AI assistance need not be the optimal collaboration design."
  - "In this experiment, selective automation plus human delegation performed approximately as well as the best policy while direct AI assistance to humans added negligible incremental value beyond selective automation."
  - "Human belief updating and effort responses are part of collaboration-system design, not incidental user noise."
what_it_does_not_establish:
  - "That collaboration is generally worse than delegation or automation."
  - "A universal confidence threshold for deciding what AI should automate."
  - "An optimal policy for open-ended LLM writing, coding, research, or agentic work."

used_in: []
notes:
  - "Current local copy is explicitly Revised August 2026; preserve this version in citations/locators."
```
