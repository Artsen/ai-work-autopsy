# Source — CriticBench

```yaml
id: lin-2024-criticbench
title: "CRITICBENCH: Benchmarking LLMs for Critique-Correct Reasoning"
authors:
  - Zicheng Lin
  - Zhibin Gou
  - Tian Liang
  - Ruilin Luo
  - Haowei Liu
  - Yujiu Yang
published: "2024"
type: empirical-study
status: canonical

provenance:
  canonical_url: "https://aclanthology.org/2024.findings-acl.91/"
  doi: "10.18653/v1/2024.findings-acl.91"
  retrieved_at: "2026-09-05"
  local_archive: "Working-chat attachment: 2024.findings-acl.91.pdf"
  sha256: ""
  license: "CC BY 4.0 via ACL Anthology"

summary: >
  Introduces CriticBench, combining 15 datasets across mathematical, commonsense, symbolic, coding, and algorithmic
  reasoning to separately evaluate generation, critique, and correction capabilities in 17 LLMs. The paper finds these
  capabilities related but non-identical, with task-dependent correction effectiveness and nontrivial inter-model reviewer patterns.

method:
  sample: "15 datasets in five reasoning domains; responses from three LLM families; 17 evaluated LLMs"
  design: "Benchmark separating generation, critique, and correction (G/Q/C) reasoning"
  measures: "Generation correctness, critique correctness, correction success, knowledge consistency, inter-model critique"
  important_limitations:
    - "Benchmark reasoning tasks rather than open-ended workplace artifacts"
    - "Model generation is 2024-era and reviewer behavior can change with newer models"
    - "Critique success on benchmark errors does not directly estimate real-world defect recall"

claims_supported: []
claims_weakened: []
useful_quotes: []

what_it_establishes:
  - "Critique and correction are separable capabilities rather than automatic consequences of generation skill."
  - "Reviewer/producer pairing and task type affect critique/correction performance."
what_it_does_not_establish:
  - "That the strongest producer is always the best reviewer."
  - "That a separate model/session guarantees independent error detection in real work."

used_in: []
notes: []
```
