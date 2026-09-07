# 2. The framework we wanted to be true

At one point this project had a very nice framework:

> **Choose -> Ground -> Collaborate -> Verify -> Compound**

It was memorable, easy to diagram, and built from concerns that still matter. `Choose` asked whether AI should do the task. `Ground` covered context and evidence. `Collaborate` captured iterative human-AI work. `Verify` made checking explicit. `Compound` tried to preserve useful state and lessons over time.

Then the evidence stopped behaving like five peer stages in one sequence.

## We had written down how the framework could lose

Before the model became too precious, the project created kill criteria. The framework was supposed to lose authority if simpler representations explained the evidence just as well, if its boxes stopped producing distinct decisions, if evidence clustered around different boundaries, or if the sequence repeatedly contradicted the work.

That mattered because frameworks are easy to rescue after the fact. A counterexample appears, a definition gets broader, and the diagram survives by becoming harder to falsify.

We eventually hit the criteria.

`Collaborate` was the first problem. Direct human-AI interaction worked very well in some settings, while routing, selective automation, human-only, or AI-only configurations were competitive or preferable in others. Once collaboration is one allocation choice among several, it no longer makes sense as a mandatory stage.

`Ground` and `Compound` leaked into each other. In persistent work, current context, durable memory, source provenance, supersession, and feedback all interact. `Compound` was also trying to hold two different ideas at once: preserving state and adapting the workflow after later outcomes.

`Verify` refused to stay at the end. Sources may need checking before they enter context; a failed test may change allocation; a reviewer may surface an objection without establishing that the objection is correct. Verification remained important, but the arrow was lying about where it belonged.

By then the sequence described the work less cleanly than the individual concerns did.

## Retirement was easier than replacement

A blind critique of the framework and later framework-blind clustering both added pressure against preserving the five-stage model. Those model runs were useful procedural challenges, not independent empirical confirmation.

The important outcome was simpler: the evidence gave us no good reason to keep the old chain and no uniquely obvious compact replacement. Later clustering produced overlapping groups and judged a compact ontology ambiguous.

So we retired the framework and did not immediately invent Framework 2.0.

That is not a claim that useful frameworks are impossible. It is a claim about this project's evidence at this point in time.

The failed diagram was still useful. It made assumptions explicit, generated hypotheses, and gave us something concrete to kill. More importantly, I liked it. The five verbs made the project easier to explain, which meant I had a real incentive to keep saving them.

Keeping the dead framework in the repository makes that preference inspectable instead of rewriting the project so the final argument looks inevitable.

The current report still has chapters and recurring distinctions. Editorial structure is unavoidable. What it no longer claims is that the structure of the book is the natural ontology of AI-assisted work.

That distinction is enough to move on.