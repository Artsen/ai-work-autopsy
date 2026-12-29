# EVD-0124 — One `human-in-the-loop` label contained three different collaboration modes

```yaml
id: EVD-0124
source_id: randazzo-2025-cyborg-centaur-self-automator
status: reviewed
type: field-study-result
title: "BCG consultants using GenAI enacted three distinct knowledge co-creation modes with different divisions of steering authority"

locator:
  pages: [1]
  section: "Abstract"
  figure_or_table: ""

source_fingerprint: ""

source_statement: >
  In a field study of 244 global management consultants from Boston Consulting Group, the authors report three distinct modes
  of human-GenAI knowledge co-creation: Fused Knowledge Co-Creation (`Cyborgs`), Directed Knowledge Co-Creation (`Centaurs`),
  and Abdicated Knowledge Co-Creation (`Self-Automators`). They organize the modes around who selects what needs to be done and
  who identifies how it gets done, arguing that what appears to be the same broad `human-in-the-loop` workflow can be enacted
  through materially different divisions of human and AI authority.

what_was_measured_or_examined: >
  Human-GenAI decision-making and work patterns across a problem-solving workflow among 244 global BCG management consultants,
  with the authors deriving three observed modes of knowledge co-creation and examining their implications for expertise/skilling.

authors_interpretation: >
  The authors interpret the three modes as different underlying architectures of human-AI collaboration: not merely different
  amounts of AI use, but different assignments of what-work and how-work decisions between person and model.

our_use: >
  Bounded additional support for CLM-0002 and Chapter 4's claim that `human + AI` or `human in the loop` can conceal materially
  different arrangements. It is used as empirical vocabulary for heterogeneity of configuration, not as an exhaustive taxonomy,
  a universal routing rule, or evidence that any one mode is generally best.

scope:
  population_or_domain: "244 global management consultants from Boston Consulting Group"
  task_or_setting: "Professional problem-solving workflow studied across GenAI-assisted work"
  model_or_tool: "Generative AI; manuscript use concerns the observed division of labor rather than a frontier-model benchmark"
  time_context: "HBS Working Paper 26-036, copyright 2025; SSRN version last revised 2025-12-12"

caveats:
  - "The three modes were observed in one professional population and workflow context and should not be treated as exhaustive categories for all AI-assisted work."
  - "The evidence establishes heterogeneous collaboration architectures in the studied setting; it does not establish a universal best mode."
  - "This intake does not use the paper's skilling observations to rank modes by total productivity or organizational value."
  - "The source is a working paper rather than a peer-reviewed journal version of record."
  - "No controlled local byte archive/fingerprint was recorded in this targeted intake; primary identity and the abstract claim were checked against HBS and SSRN."

does_not_show:
  - "That Cyborg, Centaur, and Self-Automator exhaust the space of human-AI collaboration."
  - "That direct assistance should always be reduced or increased."
  - "That Centaur, Cyborg, or Self-Automator behavior is universally optimal."
  - "That the same mode distribution or skilling pattern holds across occupations, tasks, or current/future models."

extraction:
  actor: model
  model: "GPT-5.6 Sol"
  run_id: "REV-0025-Randazzo-targeted-intake-20260911"
  source_fingerprint: ""
  extracted_at: "2026-09-11"

reviews:
  - actor: model
    model: "GPT-5.6 Sol"
    run_id: "REV-0025-Randazzo-targeted-intake-20260911"
    blind_to_prior_reasoning: false
    source_fingerprint: ""
    criteria: "Primary-source abstract, sample, three-mode definitions, decision-right framing, working-paper status, and bounded fit to CLM-0002 without taxonomy or causal overreach."
    result: pass
    reviewed_at: "2026-09-11"

related_claims:
  - CLM-0002
tags: [human-ai-collaboration, knowledge-work, centaur, cyborg, self-automator, allocation, decision-rights, field-study]
```