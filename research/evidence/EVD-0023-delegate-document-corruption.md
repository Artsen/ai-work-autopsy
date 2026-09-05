# EVD-0023 — Long delegated editing can silently corrupt the working artifact

```yaml
id: EVD-0023
source_id: laban-2026-delegate-52
status: reviewed

type: experimental-result

title: "Frontier models accumulated substantial document corruption over long delegated workflows"

locator:
  pages: [1]
  section: "Abstract; Figure 1"
  figure_or_table: "Figure 1 shows example degradation trajectories over 20 interactions"

source_statement: >
  DELEGATE-52 evaluates 19 LLMs on repeated document-editing workflows across 52 professional domains. The authors
  report that even frontier models including Gemini 3.1 Pro, Claude 4.6 Opus, and GPT-5.4 corrupt an average of roughly
  25% of document content by the end of long workflows. Agentic tool use does not eliminate the problem, and
  degradation worsens with document size, interaction length, and distractor files.

what_was_measured_or_examined: >
  Fidelity of structured/textual work artifacts as models execute sequences of requested edits, restorations, and
  transformations over twenty interactions.

authors_interpretation: >
  Current LLMs are not reliable unattended delegates for long document workflows because sparse errors silently
  compound across repeated edits.

our_use: >
  Directly relevant to how we should work on this report and repo: the authoritative artifact cannot merely be handed
  back to an agent over and over while assuming unchanged regions remain intact. Version control, diffs, bounded edits,
  and verification are not process theater here; they address an observed failure mode.

scope:
  population_or_domain: "52 professional document/work-artifact domains"
  task_or_setting: "20-interaction delegated editing sequences"
  model_or_tool: "19 LLMs including frontier 2026 models"
  time_context: "arXiv v1 April 2026; preprint under review"

caveats:
  - "Benchmark corruption rate is not a field estimate for ordinary user documents."
  - "The study does not isolate one causal mechanism such as context length."
  - "A human with aggressive diff/test review could catch failures not caught in unattended delegation."

does_not_show:
  - "That short bounded delegation is unsafe."
  - "That all frontier models corrupt exactly 25% of real documents."

related_claims: []
tags: [CHOOSE, VERIFY, COMPOUND, delegation, document-integrity, version-control]
```
