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
| EVD-0019 | Deterministic tests can certify bad patches when the oracle is incomplete | UTBoost | VERIFY / oracle validity |
| EVD-0020 | Selective automation nearly captured the best collaboration policy | Designing Human-AI Collaboration | CHOOSE / allocation |
| EVD-0021 | AI predictions did not improve average radiologist performance | Radiology experiment | CHOOSE / COLLABORATE |
| EVD-0022 | Multi-agent debate often fails to beat strong simple baselines | Stop Overvaluing MAD | VERIFY / agents |
| EVD-0023 | Long delegated editing can silently corrupt the working artifact | DELEGATE-52 | CHOOSE / VERIFY / COMPOUND |
| EVD-0024 | Plausible distractors can sharply degrade modern reasoning models | NoisyBench | GROUND |
| EVD-0025 | Agentic workflows can amplify noisy-context errors | NoisyBench | GROUND / VERIFY / agents |
| EVD-0026 | Updated evidence can be retrieved while stale state still controls behavior | STALE | COMPOUND / memory |
| EVD-0027 | Self-refinement can amplify a model's bias toward its own output | Pride and Prejudice | VERIFY / self-review |
| EVD-0028 | Generation skill does not fully predict critique/correction skill | CriticBench | VERIFY / reviewer selection |
| EVD-0029 | Debate can improve weak oversight under controlled information asymmetry | Khan et al. debate | VERIFY / adversarial review |
| EVD-0030 | Calibrated abstention can route uncertain evaluations | Trust or Escalate | VERIFY / escalation |
| EVD-0031 | Useful cross-model auditors are failure-specific | Chain-of-Models | VERIFY / reviewer diversity |
| EVD-0032 | LLM code review is useful but not a standalone approval gate | Cihan et al. code review | VERIFY / software |
| EVD-0033 | A single LLM-judge call can be a noisy measurement | Coin Flip Judge | VERIFY / judge reliability |

## Current state

DR-0001 is now doing what the project wanted: changing the operating model rather than merely making the bibliography look expensive.

The first two post-DR ingestion batches now support several concrete corrections:

- **VERIFY:** objective checks are only as trustworthy as the oracle/specification they cover (`EVD-0019`); AI critics are fallible detectors with self-bias, pairing, calibration, and stochastic-reliability problems (`EVD-0027`, `EVD-0028`, `EVD-0031`, `EVD-0032`, `EVD-0033`); uncertainty can be routed rather than forced into a verdict (`EVD-0030`). `DEC-0003` is now accepted and the workflow has been rewritten around validity, complementary coverage, and escalation.
- **CHOOSE/COLLABORATE:** human+AI interaction is one allocation strategy, not an automatic optimum (`EVD-0020`, `EVD-0021`). `DEC-0004` is accepted.
- **GROUND:** modern reasoning/agent systems can be actively misled by plausible context noise (`EVD-0024`, `EVD-0025`).
- **COMPOUND:** long-running work needs artifact integrity and memory invalidation, not merely accumulated history (`EVD-0023`, `EVD-0026`).
- **ADVERSARIAL REVIEW:** debate can help when competing agents expose evidence the judge lacks (`EVD-0029`), while broader MAD evidence warns that adding agents is not intrinsically useful (`EVD-0022`). Both facts belong in the model.

The next ingestion pass should focus on productivity/allocation and cognition: *Shifting Work Patterns*, technical-debt/maintenance burden, calibration, cross-task belief spillover, cognitive forcing, and persuasion-vs-truth-tracking.

The older-source backlog still includes useful granular extraction from METR, *The Cybernetic Teammate*, Work Trend Index, Enterprise AI Playbook, and the empirical references behind *Tools for Thought*.

The full AI Fluency framework remains a source gap: the current Project Source is only a one-slide summary, so we should not pretend we have reviewed the underlying framework evidence yet.
