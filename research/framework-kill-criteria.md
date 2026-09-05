# Framework Kill Criteria

> **Outcome — 2026-09-05:** Framework Autopsy V1 triggered the whole-framework `simpler model` and `evidence clusters differently` criteria, with five-box operationality also materially failing. `DEC-0009` therefore retires **Choose -> Ground -> Collaborate -> Verify -> Compound** as the project's current organizing model. This file is preserved as the test that killed it. The replacement ontology remains provisional.

The five-part working model existed to be useful, not immortal.

**Choose -> Ground -> Collaborate -> Verify -> Compound**

A framework that survives every attack by becoming broader and vaguer is not resilient. It is unfalsifiable mush with nice typography.

This file defines what would make us remove, merge, demote, or abandon parts of the framework.

## Rules

For each component, distinguish four possible outcomes:

- **keep** — evidence and field use support it as a distinct, practically useful construct;
- **merge** — it matters, but is not meaningfully separable from another construct;
- **demote** — it is an implementation pattern or useful tactic rather than a top-level framework component;
- **kill** — it does not improve explanation, prediction, decision quality, or practical use enough to justify keeping it.

The framework itself can also be killed.

## CHOOSE

Current idea: intelligent AI use begins with selecting the appropriate allocation mode for the task: human-only, AI-only, ask, explore, collaborate, delegate, route, or escalate.

### Merge or demote CHOOSE if

- task allocation is better explained as part of verification/risk management rather than a distinct phase;
- users cannot practically improve task-allocation decisions beyond simple domain rules;
- the construct becomes equivalent to the tautology "use the right tool for the job."

### Kill CHOOSE if

- evidence shows that task-allocation guidance does not improve outcomes beyond ordinary competent tool use;
- the jagged-frontier problem becomes negligible for relevant frontier systems and tasks;
- it contributes no independently useful decision rule to the final playbook.

## GROUND

Current idea: model performance depends on the quality, relevance, freshness, structure, and authority of the context/evidence available for the task.

### Merge or demote GROUND if

- context curation is better represented as ordinary data preparation or memory/retrieval engineering rather than a human-AI operating principle;
- modern systems become robust enough to noise, stale context, and retrieval errors that explicit grounding contributes little in our target work.

### Kill GROUND if

- curated or authoritative context fails to improve reliability on representative complex tasks;
- maximal/raw context performs as well as or better than curation across the use cases we care about without meaningful cost or contamination.

## COLLABORATE

Current idea: iterative human-AI interaction is one useful work mode, but not a mandatory maturity stage.

### Merge or demote COLLABORATE if

- collaboration is adequately described by CHOOSE as one allocation mode and adds no distinct mechanics;
- the useful practices we call collaboration reduce to grounding plus verification loops.

### Kill COLLABORATE if

- repeated human-AI iteration shows no reproducible advantage over well-designed delegation/routing for the target classes of work;
- keeping it as a top-level concept causes readers to infer that more interaction is inherently better despite contrary evidence.

## VERIFY

Current idea: define the failure class, use the most objective valid check that can see it, add complementary checks for residual risk, and escalate uncertainty rather than relying on one universal review ladder.

### Merge or demote VERIFY if

- verification is inseparable from task allocation and can be represented more cleanly as one risk-management layer around all work;
- the distinctions among deterministic, evidentiary, model, adversarial, and human review do not lead to different practical decisions.

### Kill VERIFY if

- verification architecture does not materially improve output reliability or merely shifts equivalent effort into different forms;
- its cost exceeds the value of prevented errors for ordinary target use cases and no useful risk-tiering strategy emerges.

## COMPOUND

Current idea: useful AI work should preserve revisable state—knowledge, decisions, provenance, memory, and lessons—without treating accumulation as inherently good.

### Merge or demote COMPOUND if

- durable state is simply project management/version control rather than a distinct human-AI competency;
- memory architecture matters only for autonomous agents and not the broader knowledge-work audience.

### Kill COMPOUND if

- structured external project memory does not improve long-running work relative to simpler conversational history or ordinary documents;
- maintenance, stale-state, retrieval, and synchronization costs erase its practical benefit.

## Kill the entire five-part framework if

Any of these are sufficient reasons to abandon it as the organizing model:

1. **It becomes tautological.** The final explanation reduces to "use AI appropriately, provide good information, check the work, and remember useful things."
2. **The parts cannot be operationalized.** Two competent readers cannot reliably classify the same workflow or derive different actions from the categories.
3. **It does not predict or improve anything.** Applying it does not measurably improve task selection, quality, reliability, cost, learning, or maintenance.
4. **A simpler model explains the evidence just as well.** Fewer concepts produce the same practical guidance.
5. **The evidence clusters around different constructs.** Synthesis produces a better ontology than the one we started with.
6. **The repo's own experiments repeatedly contradict it.** We do not get to preserve the diagram because we already bought the domain name.

## Anti-loophole rule

A failed component may not be "saved" merely by redefining it broadly enough to include the counterexample.

When counterevidence arrives, ask in order:

1. Did the evidence expose a boundary condition?
2. Did it reveal that the component should be narrower?
3. Did it reveal that the component belongs inside another component?
4. Did it make the component too generic to be useful?
5. Would we have considered the revised definition meaningful before seeing the counterevidence?

If the answer to #5 is no, we may be moving the goalposts.

## Review trigger

Revisit this file whenever:

- a top-level framework decision changes;
- a research gap closes with evidence that materially affects a component;
- the first real claim-synthesis batch is completed;
- a project experiment produces results inconsistent with the framework;
- the manuscript outline begins treating the framework as settled fact.

The framework was guilty until proven useful.

It did useful work as a scaffold. It did not survive its trial as the final organizing model.
