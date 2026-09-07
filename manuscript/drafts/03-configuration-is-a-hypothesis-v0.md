# 3. Configuration is a hypothesis, not a default

Status: **prose pilot V2 — reader-facing draft, not final manuscript**

A lot of AI advice contains an unstated default:

> Keep the human in the loop.

That sounds responsible, but it does not describe a system.

The human might write while the AI critiques. The AI might draft while the human approves. The model might rank cases and hand uncertain ones to people. It might summarize, highlight, generate options, automate easy cases, or provide feedback without taking over the task.

Those are different interventions.

Calling all of them `human + AI` is a little like evaluating transportation by comparing `person + vehicle` against walking. The plus sign hides most of the design.

This chapter uses **configuration** as a practical umbrella for that design: who does what, what information each actor sees, what authority each actor has, and how work moves between them. **Assistance design** is narrower: the particular way the AI helps inside that configuration.

Neither term is a universal taxonomy. They are simply more precise than `used AI`.

---

## Augmentation is not synergy

A meta-analysis by Vaccaro and colleagues gives us a clean reason to care about the distinction.

They compared two questions.

**Augmentation:** does the human perform better with AI than without it?

**Synergy:** does the human+AI combination outperform whichever standalone actor, human or AI, was already better?

Across 106 experiments, human+AI systems improved on humans alone on average. Against the stronger standalone baseline, the pooled result went the other direction: the combined system underperformed the better standalone actor on average.

The review covered heterogeneous tasks, systems, populations, and metrics, and some combinations did achieve synergy. Task type and relative human-versus-AI capability materially changed the result.

So the useful distinction is simple:

> Making the human better is not the same as building the best-performing system.

If the goal is worker support, augmentation may be exactly the right success criterion. If the goal is maximum system performance, the stronger alternatives matter too.

---

## More direct AI interaction can add very little

A fact-checking experiment makes the configuration problem concrete.

Researchers compared several policies for dividing cases between people and AI. One policy automated cases where the AI was confident and sent uncertain cases to humans while showing the AI prediction. Another automated confident cases and sent the rest to humans without that prediction.

In that experiment, the two policies were statistically indistinguishable. The extra direct assistance added negligible value beyond selective automation.

That finding belongs to a structured binary fact-checking setting with a specific human/AI information structure. It does not give us a general rule for writing, programming, research, or strategy work.

What it does give us is a counterexample to the idea that more direct interaction must be where the value comes from. Sometimes the important choice is which cases get automated, which get delegated, and what information moves with the case.

This was one reason the old `Collaborate` box lost top-level status. Collaboration is one configuration among several, not the advanced form of AI use.

---

## A stronger component can still make a weak combination

Professional radiology provides another version of the same problem.

In one experiment, the AI predictions were more accurate than most participating radiologists, yet showing those predictions did not improve average diagnostic quality. Contextual clinical history did help.

Under the study's estimated environment, conditional assignment among human, AI, and assisted-human configurations was preferable for many cases to simply showing the AI output to every radiologist.

The result is specific to that study. A different model, interface, calibration scheme, case mix, or workflow could behave differently.

Its value here is architectural:

> A strong component does not guarantee a strong combination.

System performance depends on how capability, information, and decision responsibility are arranged, not just on the accuracy of each component in isolation.

---

## Direct assistance can also work very well

The point is not to turn routing and automation into the new default.

In a preregistered field experiment with hundreds of Procter & Gamble professionals, individuals using generative AI produced product-innovation solutions with quality comparable to two-person human teams without AI. AI-assisted individuals also crossed normal functional boundaries more often than workers without the tool.

That is strong positive evidence for direct AI-assisted individual work in that setting.

The lesson is therefore not `less interaction is better`. It is that the **configuration is part of the treatment**.

A useful result should be described with enough detail that someone can tell what arrangement actually produced it.

---

## `AI-assisted` can hide the experimental variable

Even when the human and AI roles sound similar, assistance design can change the result.

A legal-work experiment compared different forms of AI assistance. AI-generated highlighting improved performance where AI-generated summaries alone did not. Combining highlighting with summaries was less efficient than highlighting alone, although it still improved efficiency over no assistance.

All of those conditions could be summarized casually as `lawyers used AI`, which would throw away the thing the experiment actually changed.

The distinction appears elsewhere too. Generation, feedback, routing, summarization, highlighting, prediction disclosure, tutoring, and automation are different interventions even when the underlying model family is similar.

When assistance design changes, the success claim may change with it.

---

## Name the configuration before you celebrate it

Before saying that a human-AI system worked, write down what `human-AI system` meant in that case.

At minimum, answer three questions:

1. **Who did what?** Which parts were performed by the human, the AI, or some routing rule?
2. **What did each actor see?** Predictions, summaries, source material, feedback, uncertainty, or nothing at all?
3. **What alternative did you compare against?** Human alone, AI alone, the old workflow, or another assisted design?

Those questions define the intervention. They do not yet tell you whether the intervention succeeded.

That is the job of outcome evaluation, which comes later in this report. Section 5 asks whether a particular artifact or claim satisfies the property we care about. Section 6 asks whether the deployed configuration actually produced the decision-relevant outcome over the relevant population and time horizon.

Keeping those jobs separate prevents `we checked the output` from turning into `the workflow is effective`, and prevents `the workflow improved one metric` from turning into `the design is generally best`.

---

## Treat deployment as a local hypothesis

The evidence does not give us a universal router that can assign every task to human, AI, or some ideal combination in advance.

The fact-checking and radiology studies were structured enough to estimate or validate policies that would be much harder to specify for open-ended work. The cross-domain meta-analysis found substantial heterogeneity rather than one simple allocation rule.

So deployment should remain testable and revisable.

Describe the arrangement precisely. Compare it against plausible alternatives. Then observe whether it produces the result you actually care about.

If the result disagrees with the theory, change the arrangement instead of broadening the story until the deployment still sounds successful.

The strongest conclusion the current evidence supports is straightforward:

> **The arrangement is part of what you are testing.**

If you cannot describe the arrangement clearly enough to compare it with an alternative, you probably do not yet know what your success result applies to.
