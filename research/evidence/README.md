# Evidence Ledger

Atomic evidence records extracted from reviewed sources.

These are intentionally smaller than source records and narrower than manuscript claims. The chain should remain inspectable:

`source -> EVD record -> claim -> manuscript`

## Current batch

| ID | Topic | Source | Primary use |
|---|---|---|---|
| EVD-0001 | Inside-frontier productivity/quality gains | Jagged Technological Frontier | CHOOSE / task fit |
| EVD-0002 | Outside-frontier accuracy loss | Jagged Technological Frontier | CHOOSE / overreliance |
| EVD-0003 | Perceived speedup vs measured slowdown | METR developer RCT | VERIFY / measurement |
| EVD-0004 | Productivity gains vary by worker experience | Generative AI at Work | CHOOSE / heterogeneity |
| EVD-0005 | Evidence consistent with worker learning | Generative AI at Work | COMPOUND / cognition |
| EVD-0006 | AI confidence associated with less reported critical thinking | Critical Thinking survey | VERIFY / metacognition |
| EVD-0007 | Critical thinking shifts toward verification/integration/stewardship | Critical Thinking survey | VERIFY |
| EVD-0008 | Four automation-related productivity-loss mechanisms | Ironies of Generative AI | VERIFY / workflow design |
| EVD-0009 | Metacognitive demands of GenAI work | Metacognitive Demands | CHOOSE / VERIFY |
| EVD-0010 | Long context can be used unevenly | Lost in the Middle | GROUND / context curation |
| EVD-0011 | AI reproduced some benefits of a human teammate | Cybernetic Teammate | COLLABORATE |
| EVD-0012 | Four task-dependent AI interaction modes | 2026 Work Trend Index | CHOOSE / taxonomy |
| EVD-0013 | Successful-deployment sample is explicitly selection-biased | Enterprise AI Playbook | evidence quality |
| EVD-0014 | Escalation oversight correlates with higher gains, but task selection confounds it | Enterprise AI Playbook | VERIFY / risk tiering |
| EVD-0015 | Antagonistic/provocative AI is an active research direction | Tools for Thought | VERIFY / research gap |
| EVD-0016 | Context + iteration + review are already mainstream prompting advice | Gemini Prompting Guide | differentiation |
| EVD-0017 | Mainstream vendor guidance already says to establish measurable outcomes | AI Skills Playbook | measurement baseline |
| EVD-0018 | Delegation, description, discernment, and diligence already exist as an AI-fluency framework | AI Fluency summary | differentiation |

## Current state

The first pass deliberately mixes empirical findings, limitations, reviews, research agendas, and vendor-framework baselines—but their `type` fields keep those categories separate.

The next ingestion pass should add more granular evidence from the existing sources where it matters, especially:

- the specific slowdown mechanisms in the METR developer study;
- quantitative teamwork/time effects from *The Cybernetic Teammate*;
- the Work Trend Index findings on quality control, critical thinking, documented workflows, and organizational learning;
- the Enterprise AI Playbook's prior-failure, process-redesign, and agentic-workflow observations;
- specific referenced empirical studies behind the *Tools for Thought* research agenda.

The full AI Fluency framework remains a source gap: the current Project Source is only a one-slide summary, so we should not pretend we have reviewed the underlying framework evidence yet.
