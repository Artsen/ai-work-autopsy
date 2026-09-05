# EVD-0021 — AI predictions did not improve average radiologist performance

```yaml
id: EVD-0021
source_id: agarwal-2026-radiology
status: reviewed

type: experimental-result

title: "Radiology experiment favored conditional routing over routine AI-assisted human judgment"

locator:
  pages: [4, 5, 6, 7]
  section: "Introduction summary of experimental design, results, and optimal delegation"
  figure_or_table: "Optimal delegation analysis developed in Section 6; introduction summarizes the central result"

source_statement: >
  The experiment included 227 professional radiologists recruited through teleradiology companies. AI assistance did
  not improve average diagnostic quality even though the AI predictions were more accurate than 78% of participants;
  contextual clinical history did improve diagnostic quality. The paper attributes the unrealized AI gains to a mix of
  underweighting AI and neglecting dependence between human and AI signals. Under the estimated environment, the
  majority of cases are optimally assigned either to a radiologist or the AI alone rather than routinely to a radiologist
  with AI assistance.

what_was_measured_or_examined: >
  Professional radiologists diagnosed retrospective patient cases under experimentally varied access to chest X-rays,
  AI pathology probabilities, and contextual clinical-history information. Performance was compared to an aggregated
  diagnostic standard produced by five highly experienced board-certified radiologists.

authors_interpretation: >
  Human-AI complementarity depends not only on each side's raw accuracy but on whether humans correctly combine
  correlated information sources. When that combination is biased, selective delegation can dominate blanket assistance.

our_use: >
  A second, independent reason to demote COLLABORATE from moral center to allocation option. More information and
  more human-AI interaction can fail when the combined system integrates signals badly.

scope:
  population_or_domain: "227 professional radiologists"
  task_or_setting: "Retrospective chest-X-ray diagnostic decisions with AI predictions and contextual clinical information"
  model_or_tool: "Neural-net image classifier based on Irvin et al. (2019), trained on roughly 250,000 labeled X-rays"
  time_context: "NBER working paper revised August 2026"

caveats:
  - "Highly structured expert domain."
  - "The diagnostic standard is an aggregate expert judgment, not literal biological ground truth."
  - "Does not directly study generative LLM collaboration."
  - "Optimal routing conclusion is conditional on the estimated behavior/information structure."

does_not_show:
  - "That human-AI teams are generally worse than either humans or AI."
  - "That contextual information always matters more than model predictions."

related_claims: []
tags: [CHOOSE, COLLABORATE, allocation, expertise, radiology, belief-updating]
```
