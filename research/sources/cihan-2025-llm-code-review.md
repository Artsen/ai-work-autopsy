# Source — Evaluating Large Language Models for Code Review

```yaml
id: cihan-2025-llm-code-review
title: "Evaluating Large Language Models for Code Review"
authors:
  - Umut Cihan
  - Arda İçöz
  - Vahid Haratian
  - Eray Tüzün
published: "2025"
type: empirical-study
status: canonical

provenance:
  canonical_url: "https://arxiv.org/abs/2505.20206"
  doi: "10.48550/arXiv.2505.20206"
  retrieved_at: "2026-09-05"
  local_archive: "ChatGPT Project Sources: 2505.20206v1.pdf"
  sha256: ""
  license: "arXiv preprint; redistribution license not yet verified for public repo"

summary: >
  Evaluates GPT-4o and Gemini 2.0 Flash as code reviewers on HumanEval-derived code. Models classify whether code is
  correct and attempt repairs when it is not. Problem descriptions materially improve performance, but neither model
  is reliable enough in the experiment to function as a standalone merge-approval gate.

method:
  sample: "492 AI-generated code blocks of varying correctness plus 164 canonical HumanEval solutions"
  design: "Controlled code-review benchmark with unit-test ground truth; prompts tested with and without problem descriptions"
  measures: "Correctness classification accuracy and whether proposed repairs pass the unit tests"
  important_limitations:
    - "HumanEval/interview-style functions are far smaller and cleaner than production change sets"
    - "Unit tests are treated as ground truth, inheriting the oracle-adequacy issue highlighted by UTBoost"
    - "No direct comparison to expert human reviewers"

claims_supported: []
claims_weakened: []
useful_quotes: []

what_it_establishes:
  - "LLM code review can detect and repair a meaningful share of errors but is not dependable as an unattended approval gate in this setup."
  - "With problem descriptions, GPT-4o classified correctness at 68.50% and repaired faulty code at 67.83%; Gemini 2.0 Flash reached 63.89% and 54.26% respectively."
  - "Removing the task/problem description reduced performance."
what_it_does_not_establish:
  - "Production code-review recall or defect escape rates."
  - "That a human-in-the-loop architecture proposed by the authors is optimal."

used_in: []
notes:
  - "Useful as a ceiling/limitations source for AI reviewers, but pair with UTBoost because the benchmark oracle is itself unit-test based."
```
