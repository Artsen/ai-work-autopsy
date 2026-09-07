# 3. Configuration is a hypothesis, not a default

Status: **prose pilot V3 — reader-facing draft, not final manuscript**

A lot of AI advice contains an unstated default:

> Keep the human in the loop.

That sounds responsible, but it does not describe a system.

The human might write while the AI critiques. The AI might draft while the human approves. The model might rank cases and hand uncertain ones to people. It might summarize, highlight, generate options, automate easy cases, or provide feedback without taking over the task.

Those are different interventions.

Calling all of them `human + AI` is a little like evaluating transportation by comparing `person + vehicle` against walking. The plus sign hides most of the design.

This chapter uses **configuration** as a practical umbrella for that design: who does what, what information each actor sees, what authority each actor has, and how work moves between them. **Assistance design** is narrower: the particular way the AI helps inside that configuration.

## Augmentation and system performance are different questions

A meta-analysis by Vaccaro and colleagues gives a clean reason to care about the distinction.

They compared **augmentation** — whether a human performs better with AI than without it — with **synergy** — whether the human+AI combination beats whichever standalone actor, human or AI, was already better.

Across 106 experiments, human+AI systems improved on humans alone on average. Against the stronger standalone baseline, the pooled result went the other direction: the combined system underperformed the better standalone actor on average.

The review covered heterogeneous tasks, systems, populations, and metrics, and some combinations did achieve synergy. Task type and relative human-versus-AI capability materially changed the result.

So worker support and maximum system performance should not be treated as the same objective. An arrangement can succeed at one without winning at the other.

## Sometimes more direct interaction adds little

A fact-checking experiment makes the configuration problem concrete.

Researchers compared several policies for dividing cases between people and AI. One automated cases where the AI was confident and sent uncertain cases to humans while showing the AI prediction. Another automated confident cases and sent the rest to humans without that prediction.

In that experiment, the two policies were statistically indistinguishable. The extra direct assistance added negligible value beyond selective automation.

That is a bounded result from structured binary fact-checking, not a rule for writing, programming, research, or strategy. Its value here is as a counterexample to the assumption that more interaction must be where the value comes from.

Professional radiology gives another version. In one experiment, the AI predictions were more accurate than most participating radiologists, yet showing those predictions did not improve average diagnostic quality. Contextual clinical history did help. Under the study's estimated environment, conditional assignment among human, AI, and assisted-human configurations was preferable for many cases to simply showing the AI output to every radiologist.

A strong component can therefore sit inside a weak combination. Capability, information exposure, and decision responsibility still have to work together.

## Direct assistance can also work very well

The evidence does not point toward routing or automation as the new default.

In a preregistered field experiment with hundreds of Procter & Gamble professionals, individuals using generative AI produced product-innovation solutions with quality comparable to two-person human teams without AI. AI-assisted individuals also crossed normal functional boundaries more often than workers without the tool.

That is strong positive evidence for direct AI-assisted individual work in that setting.

The point is simply that **configuration is part of the treatment**. A result should be described closely enough that someone can tell what arrangement produced it.

## `AI-assisted` can hide the experimental variable

Even when the human and AI roles sound similar, assistance design can change the result.

A legal-work experiment compared different forms of AI assistance. AI-generated highlighting improved performance where AI-generated summaries alone did not. Combining highlighting with summaries was less efficient than highlighting alone, although it still improved efficiency over no assistance.

All of those conditions could be summarized casually as `lawyers used AI`, which would erase the thing the experiment actually changed.

Generation, feedback, routing, summarization, highlighting, prediction disclosure, tutoring, and automation are different interventions. If assistance design changes, the success claim may change with it.

## Describe the intervention before evaluating it

Before saying a human-AI system worked, write down what `human-AI system` meant in that case.

At minimum, make three things visible:

1. **Who did what?** Which parts were performed by the human, the AI, or a routing rule?
2. **What did each actor see?** Predictions, summaries, source material, feedback, uncertainty, or nothing at all?
3. **What alternative did you compare against?** Human alone, AI alone, the prior workflow, or another assisted design?

Those questions define the intervention. They do not tell you whether the intervention succeeded. That belongs to outcome evaluation.

The current evidence does not provide a universal router that can assign every task to human, AI, or some ideal combination in advance. The structured fact-checking and radiology settings support local allocation policies; the cross-domain meta-analysis shows substantial heterogeneity rather than one simple rule.

So deployment remains a local hypothesis. Describe the arrangement, compare it with plausible alternatives when the stakes justify that comparison, and evaluate the outcome that actually matters.

If the result disagrees with the theory, the arrangement should be allowed to change.

That is more useful than treating `human in the loop` as a design specification.