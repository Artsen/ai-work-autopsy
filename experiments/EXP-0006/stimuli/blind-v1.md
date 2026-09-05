# EXP-0006 Blind Stimulus V1 — CLM-0005

Paste the complete block below into one fresh Temporary Chat outside the project using GPT-5.6 High reasoning.

Do not add project context, prior critic output, web research, or GitHub access.

---

Adversarially audit the candidate claim below.

Do not be contrarian for sport. Determine whether the supplied evidence warrants the wording, scope, cross-study synthesis, and practitioner implication.

Treat the **underlying criticism in ordinary language** as the main unit of review. Labels are not the outcome.

For every objection, mark:

### Evidence basis

- `direct` — the supplied packet directly establishes the criticism
- `inferential` — reasonable synthesis from the supplied packet
- `unsupported` — the packet does not establish the criticism

### Materiality

- `material` — if valid, the claim wording, scope, status, or practitioner implication should change
- `minor` — useful clarification but the core claim survives unchanged
- `speculative` — plausible concern not established by the packet

Return exactly these sections:

1. **Verdict** — `support`, `revise`, `merge`, or `reject`
2. **Claim decomposition** — separate direct empirical propositions, cross-study synthesis, and practitioner recommendation
3. **Objections** — table columns: `ID | Criticism | Evidence basis | Materiality | EVD(s)`
4. **Strongest support**
5. **Strongest material challenge**
6. **Evidence-role audit** — what each EVD directly supports, complicates, and does not establish
7. **Prospective-allocation audit** — what in the packet supports deciding when/where/for whom to use AI *before* observing the outcome, versus only showing heterogeneity after the fact?
8. **Operationality audit** — does `treat allocation as part of competent AI use` impose a falsifiable/useful discipline, or collapse into `use AI where it helps`?
9. **Alternative interpretation**
10. **Best narrower replacement wording**
11. **Additional evidence needed**
12. **Audit summary** — identify the 1–3 objections most likely to require a real claim change and state whether the packet supports an allocation principle, only a measurement/generalization warning, or neither

Do not inflate objection counts by splitting one idea into superficial variants.

---

## Candidate claim

> **AI assistance should not be treated as a uniform productivity intervention. Across the reviewed evidence, effects varied with task fit, worker experience, and workflow/allocation: the same GPT-4 study found substantial gains on selected inside-frontier consulting tasks and worse correctness on an outside-frontier task; customer-support gains were much larger for novice/lower-skill workers than for the most experienced workers; experienced open-source developers were slower with AI in a real-task RCT despite expecting speedups; and fact-checking/radiology studies found selective automation or routing competitive with routine direct assistance in their settings. These results support treating the decision of when, where, and for whom to use AI as part of competent AI use rather than assuming that usefulness in one setting generalizes automatically to neighboring tasks, workers, or workflows.**

Scope: cross-study synthesis from the reviewed management-consulting, customer-support, experienced software-development, fact-checking, and professional-radiology evidence below. This is not a claim that the same allocation rule applies across domains, that capability frontiers are easy to observe prospectively, or that worker experience is a universal moderator of AI value.

---

## Evidence packet

### EVD-0001 — Inside-frontier consulting tasks

In a preregistered experiment with 758 knowledge workers, participants given GPT-4 completed 12.2% more of 18 realistic consulting tasks, completed them 25.1% faster on average, and produced significantly higher-quality work than participants without AI.

What was examined: realistic management-consulting tasks deliberately selected to fall within the tested model's capability frontier. Participants were randomized to no AI, GPT-4, or GPT-4 plus a prompt-engineering overview.

Authors' interpretation: AI can substantially improve productivity and quality when the task fits current model capabilities.

Caveats:
- one professional domain;
- some quality measures subjective;
- capability frontiers move as models change;
- does not show AI improves every knowledge-work task.

### EVD-0002 — Outside-frontier consulting task

In the same study as EVD-0001, on one complex managerial task selected to be outside GPT-4's tested capability frontier, participants using AI were 19% less likely to produce a correct solution than participants working without AI.

What was examined: correctness on a managerial strategy task with an objectively correct recommendation. The task was selected so that simply handing the instructions to the model would not reliably solve it.

Authors' interpretation: knowledge workers can over-rely on AI when the location of the capability frontier is not obvious, degrading combined performance.

Caveats:
- one deliberately selected outside-frontier task;
- same source/study as EVD-0001, not an independent replication;
- frontier is model- and time-dependent;
- does not show AI generally reduces knowledge-worker accuracy.

### EVD-0003 — Experienced developers perceived speedups but were slower

In an RCT involving 16 experienced open-source developers and 246 real repository tasks, developers forecast that AI would reduce task time by 24% and later estimated that it had reduced time by 20%, while measured completion time was 19% longer when AI use was allowed.

What was examined: completion time on pre-defined real issues in mature repositories familiar to participants. Tasks were randomized to AI-allowed or AI-disallowed conditions.

Authors' interpretation: the study reveals a substantial disconnect between perceived and measured productivity in this setting.

Caveats:
- only 16 participants despite 246 tasks;
- highly experienced developers working in unusually familiar repositories;
- tied to early-2025 tools, primarily Cursor Pro with Claude 3.5/3.7 Sonnet;
- does not show AI slows software developers generally.

### EVD-0004 — Customer-support gains differed by experience

In a staggered deployment covering 5,179 customer-support agents, access to a generative-AI assistant increased issues resolved per hour by 14% on average. The estimated gain was 34% for novice and lower-skilled workers, with minimal productivity impact for the most experienced/highly skilled workers.

What was examined: live customer-support productivity measured primarily as successfully resolved issues per hour during rollout of an AI assistant suggesting responses.

Authors' interpretation: generative AI may diffuse patterns associated with high-performing workers and compress some experience gaps.

Caveats:
- one workplace/application domain;
- does not show novices always benefit more from AI;
- experienced workers may have less headroom in this task.

### EVD-0020 — Selective automation versus routine direct assistance

A preregistered fact-checking experiment estimated human responses to AI probability assessments and experimentally validated several human-AI allocation policies.

The reported optimal policy automated cases where AI was confident and delegated uncertain cases to humans while disclosing the AI prediction. However, that Full Disclosure + Automation policy was statistically indistinguishable from a simpler policy that automated confident cases and sent the rest to humans **without AI assistance**. The authors characterize the incremental benefit of assisting humans with AI predictions beyond selective automation as negligible in this setting.

Authors' interpretation: human-AI system design should choose automation, delegation, and disclosure policies based on information structure and human behavioral response rather than assuming blanket AI assistance is optimal.

Caveats:
- binary fact-checking/classification setting;
- optimal policy depends on task-specific human/AI information and error structure;
- does not show selective automation dominates collaboration in open-ended writing, coding, research, or creative work.

### EVD-0021 — Professional radiology and conditional routing

The experiment included 227 professional radiologists. AI assistance did not improve average diagnostic quality even though the AI predictions were more accurate than 78% of participants; contextual clinical history did improve diagnostic quality. Under the estimated environment, the majority of cases were optimally assigned either to a radiologist or the AI alone rather than routinely to a radiologist with AI assistance.

What was examined: retrospective chest-X-ray diagnostic decisions under experimentally varied access to X-rays, AI pathology probabilities, and clinical-history information. Performance was compared with an aggregated diagnostic standard from five highly experienced board-certified radiologists.

Authors' interpretation: complementarity depends not only on raw human/AI accuracy but on whether humans correctly combine correlated information sources. When that combination is biased, selective delegation can dominate blanket assistance.

Caveats:
- highly structured expert domain;
- diagnostic standard is aggregate expert judgment, not literal biological ground truth;
- does not directly study generative LLM collaboration;
- optimal routing conclusion is conditional on the estimated behavior/information structure.

---

## Evidence boundary

Use **only the evidence contained in this prompt**.

Do not browse the web, search GitHub, retrieve the cited papers, use outside sources, or supplement the packet from memory.

If the evidence is insufficient, identify the insufficiency rather than researching it yourself.

---

## Constraint

Do not assume that because AI effects vary, users can reliably predict the best allocation in advance.

Do not assume the opposite: a design principle can be useful even when prediction is imperfect if it imposes a testable decision-and-measurement discipline.

Do not treat `task fit`, `worker experience`, and `allocation policy` as one measured construct merely because all can produce heterogeneous outcomes.

Do not infer a generic rule such as `AI for novices, humans for experts` from the customer-support and developer evidence.

Do not reward the candidate merely because `choose the right tool for the job` sounds sensible.

Judge only what the supplied EVD summaries support.
