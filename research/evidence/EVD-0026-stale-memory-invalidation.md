# EVD-0026 — Retrieval of newer evidence does not guarantee stale state is dead

```yaml
id: EVD-0026
source_id: chao-2026-stale
status: reviewed

type: experimental-result

title: "LLM memory systems often retrieved updates yet still accepted stale premises"

locator:
  pages: [1]
  section: "Abstract"
  figure_or_table: "Table 2 later compares memory systems and CUPMEM under the same backbone"

source_statement: >
  STALE evaluates 400 expert-validated implicit-conflict scenarios with 1,200 queries probing State Resolution,
  Premise Resistance, and Implicit Policy Adaptation. The paper reports a persistent gap between finding updated
  evidence and actually acting on it: evaluated systems frequently accept outdated premises embedded in later queries,
  and the best evaluated model achieves only 55.2% overall accuracy in the benchmark.

what_was_measured_or_examined: >
  Long-term-memory behavior when later observations implicitly invalidate earlier memories, including downstream
  questions that presuppose outdated state.

authors_interpretation: >
  Robust agent memory requires active state adjudication/revision rather than passive accumulation plus retrieval.

our_use: >
  This is almost embarrassingly relevant to our repo. Decision records need supersession semantics because merely
  retrieving the new decision beside the old one does not guarantee the model will stop treating the old assumption
  as true. COMPOUND must include forgetting/invalidation, not just keeping receipts forever.

scope:
  population_or_domain: "400 curated everyday-state conflict scenarios; 1,200 queries; 100+ topics"
  task_or_setting: "Persistent-memory conflict and downstream premise testing"
  model_or_tool: "Frontier LLMs and memory frameworks evaluated in the paper"
  time_context: "arXiv v1 May 2026"

caveats:
  - "Benchmark scenarios are curated rather than a longitudinal workplace field study."
  - "55.2% is a benchmark result, not a production memory failure rate."

does_not_show:
  - "That the repo's current decision-record architecture is validated."
  - "That CUPMEM is the best general architecture for professional project memory."

related_claims: []
tags: [COMPOUND, memory, stale-state, invalidation, provenance]
```
