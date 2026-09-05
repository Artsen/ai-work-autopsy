# Literature Map

This is the current map of the evidence landscape, not the book outline.

The important distinction is between **evidence we have**, **frameworks that organize the problem**, and **things that still sound right mostly because we want them to be right**.

## CHOOSE — decide what job AI should have

### Strongest current evidence

- `EVD-0001` — substantial gains on selected consulting tasks inside the tested capability frontier.
- `EVD-0002` — lower correctness on a task outside that frontier.
- `EVD-0004` — productivity effects differed sharply by worker experience in customer support.

### Useful frameworks / descriptive material

- `EVD-0009` — automation strategy is itself a metacognitive demand.
- `EVD-0012` — asking, exploration, collaboration, and delegation as a descriptive four-mode framework.
- `EVD-0018` — AI Fluency already treats delegation as a first-class competency.

### Still weak

We do not yet have a good validated decision procedure for predicting whether a specific task should be done manually, augmented, delegated, or automated.

See `GAP-005`.

---

## GROUND — give the model the right reality

### Strongest current evidence

- `EVD-0010` — long-context capacity does not imply uniform use of information; position and added distractors mattered in controlled evaluations.

### Mainstream baseline

- `EVD-0016` — vendor prompting guidance already tells users to provide context, use documents, add constraints, and iterate.

### Still weak

The classic long-context evidence uses older models. We need modern 2025-2026 evidence on context rot, stale/contradictory context, curated context packs, retrieval noise, and long-running project memory.

See `GAP-006` and `GAP-007`.

---

## COLLABORATE — use iteration and complementary roles rather than treating AI as an answer vending machine

### Strongest current evidence

- `EVD-0011` — in one P&G field experiment, individuals with AI matched two-person teams without AI on solution quality and crossed functional silos more effectively.

### Related evidence

- `EVD-0005` — AI assistance in customer support showed evidence consistent with some durable learning.
- `EVD-0012` — collaboration appears as one of several task-dependent interaction modes rather than the only mode.

### Still weak

We need better evidence on when sustained collaboration beats delegation, when extra model instances add independent value, and when multi-agent systems simply multiply correlated mistakes.

See `GAP-001`, `GAP-005`, and `GAP-009`.

---

## VERIFY — move verification to the cheapest reliable layer without pretending human attention is infinite

### Strongest current evidence

- `EVD-0003` — experienced developers' perceived productivity badly diverged from measured task time in the METR RCT.
- `EVD-0006` — greater confidence in GenAI was associated with less reported critical-thinking effort; greater self-confidence with more.
- `EVD-0007` — workers described critical thinking shifting toward verification, integration, and stewardship.
- `EVD-0008` — Human Factors literature predicts evaluation burden, workflow disruption, interruptions, and task-complexity polarization.

### Useful implementation material

- `EVD-0014` — successful enterprise cases suggest exception/escalation review can be productive for recoverable tasks, but the comparison is heavily confounded by task selection.
- `EVD-0015` — antagonistic/provocative AI is an active research direction worth following to primary studies.

### Still weak

This is currently the largest hole in the project.

We do **not** yet have strong enough evidence for:

- independent AI reviewer effectiveness;
- same-model versus cross-model critique;
- correlated reviewer failures;
- our deterministic-checks -> evidence -> AI review -> adversarial review -> human judgment hierarchy;
- risk-tiered sampling/escalation rules;
- AI deliberately challenging the user's bad premise.

See `GAP-001`, `GAP-002`, and `GAP-003`.

---

## COMPOUND — preserve useful learning and project state

### Strongest current evidence

- `EVD-0005` — some worker gains persisted during AI outages in customer support, consistent with learning rather than pure substitution.

### Related descriptive material

- 2026 Work Trend Index material suggests advanced users and organizations more often document workflows, handoffs, and quality standards, but this still needs more granular EVD extraction.

### Still weak

Our second-brain architecture is currently more **design hypothesis** than established evidence.

We need empirical work on:

- structured memory versus raw chat history;
- decision logs and provenance;
- retrieval from versioned project state;
- memory drift and stale state;
- long-horizon agent performance.

See `GAP-007`.

---

# Cross-cutting warnings

## Productivity is heterogeneous

`EVD-0001`, `EVD-0002`, `EVD-0003`, and `EVD-0004` make it difficult to defend any sentence beginning with "AI makes workers..." without immediately specifying **which workers, which task, which model, which workflow, and which outcome measure**.

Good. That is probably one of the report's most useful habits.

## Cognition is not a one-direction story

The current corpus contains evidence and theory consistent with both learning and overreliance. We should resist both "AI makes you stupid" and "AI frees humans for higher-order thinking" as default narratives.

The actual question is closer to: **what cognition does the workflow exercise, offload, or destroy?**

## Mainstream prompting advice is already decent

`EVD-0016`, `EVD-0017`, and `EVD-0018` show that context, iteration, measurable outcomes, delegation, discernment, and responsibility are not novel claims anymore.

The project has to earn its keep somewhere deeper: workflow design, verification at scale, metacognitive self-critique, evidence architecture, long-running context, and an inspectable real-world implementation.

## Source type matters

The corpus currently contains:

- controlled/field experiments;
- observational workplace research;
- surveys;
- narrative reviews;
- conceptual frameworks;
- research agendas;
- vendor reports;
- vendor guides.

Those are not interchangeable just because they all arrive as PDFs with charts.

See each source/EVD `type` and `does_not_show` field before using it in a manuscript claim.
