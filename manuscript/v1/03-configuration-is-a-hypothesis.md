# 3. Configuration is a hypothesis, not a default

A lot of AI advice quietly assumes one responsible design:

> Keep the human in the loop.

That phrase sounds sensible while saying surprisingly little about the system.

The human might write while the AI critiques. The model might draft while the human approves. The AI might rank cases and send uncertain ones to people. It might summarize, highlight, generate options, automate easy cases, or provide feedback without taking over the task.

Those are different interventions.

Calling all of them `human + AI` is a little like evaluating transportation by comparing `person + vehicle` against walking. The plus sign hides most of the design.

This chapter uses **configuration** for that design: who does what, what information each actor sees, what authority each actor has, and how work moves between them. **Assistance design** is narrower: the particular way the AI helps inside that arrangement.

## Augmentation and system performance are different objectives

A meta-analysis by Vaccaro and colleagues makes the distinction concrete. They separated **augmentation** — whether a human performs better with AI than without it — from **synergy** — whether the human+AI combination beats whichever standalone actor was already stronger.

Across 106 experiments, human+AI systems improved on humans alone on average. Against the stronger standalone baseline, the pooled result went the other direction: the combination underperformed the better standalone actor on average. Some combinations did achieve synergy, and results varied by task and relative human-versus-AI capability.

So `the tool helped the worker` and `this was the best-performing system` should remain separate questions.

## Direct assistance is sometimes useful and sometimes redundant

A fact-checking experiment compared policies for dividing cases between people and AI. One automated cases where the model was confident and sent uncertain cases to humans while showing the AI prediction. Another used the same routing but withheld that prediction. In that setting, the two policies were statistically indistinguishable. The extra direct assistance added negligible value beyond selective automation.

Professional radiology gives another bounded example. In one experiment, AI predictions were more accurate than most participating radiologists, yet showing those predictions did not improve average diagnostic quality. Contextual clinical history did help. Under the study's estimated environment, conditional assignment among human, AI, and assisted-human configurations was preferable for many cases to simply showing the AI output to everyone.

These experiments do not produce a universal routing rule. They show that a strong component can sit inside a weak combination.

There is strong positive evidence for direct assistance too. In a preregistered field experiment with hundreds of Procter & Gamble professionals, individuals using generative AI produced product-innovation solutions with quality comparable to two-person human teams without AI, and AI-assisted individuals crossed normal functional boundaries more often.

The useful conclusion is local: configuration is part of the treatment.

## `AI-assisted` can erase the experimental variable

Even when human and AI roles sound similar, the form of assistance can change the result.

A legal-work experiment compared AI-generated highlighting, summaries, and combinations of the two. Highlighting improved performance where summaries alone did not; adding summaries to highlighting was less efficient than highlighting alone, although still more efficient than no assistance.

All of those conditions could be summarized lazily as `lawyers used AI`.

That description would throw away the thing the experiment actually manipulated.

Generation, feedback, routing, summarization, highlighting, prediction disclosure, tutoring, and automation are different interventions. If the intervention changes, the outcome claim may change with it.

## Describe the arrangement before judging it

Before saying a human-AI system worked, make the intervention legible:

1. **Who did what?** Which parts belonged to the human, the AI, or a routing rule?
2. **What did each actor see?** Predictions, summaries, source material, feedback, uncertainty, or nothing at all?
3. **What was the comparator?** Human alone, AI alone, the prior workflow, or another assisted design?

Those questions define the treatment. Section 6 handles what counts as success.

The current evidence does not provide a universal router that can assign every task to human, AI, or an ideal combination in advance. The structured fact-checking and radiology settings support local allocation policies; the broader evidence shows heterogeneity rather than one simple rule.

So treat configuration as a hypothesis. Compare plausible alternatives when the stakes justify the cost, measure the outcome that matters, and be willing to change the arrangement when later evidence or review makes it look worse than the alternative.

`Human in the loop` is a value statement until the actual loop is specified.