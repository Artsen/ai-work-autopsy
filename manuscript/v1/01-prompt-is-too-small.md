# 1. The prompt is too small a unit for persistent work

Prompting matters. A vague instruction can produce vague work; missing context can send a model in the wrong direction; a well-structured request can make a task easier to perform and inspect.

The mistake is treating prompt quality as a proxy for work quality.

A model can follow an excellent instruction and still use stale evidence. It can produce a clean answer nobody checks against the property that matters. It can improve a metric that is not the decision-relevant outcome. A second model can endorse the result without adding much new failure coverage.

Those failures live partly outside the prompt and sometimes outside the response.

For a disposable task that may be fine. If I ask for ten names or a rewrite I can judge immediately, the interaction can begin and end in one sitting. The current state is obvious and the output is cheap to throw away.

Persistent work accumulates history: sources, requirements, intermediate artifacts, corrections, assumptions, decisions, and prior model output that becomes new input. The amount of generated material can eventually exceed what one person can casually inspect. At that point the current prompt still matters, but it no longer describes the whole system producing the result.

## Four recurring failure surfaces

Across the reviewed evidence and this project's own failures, four problems kept resurfacing:

- **configuration** — who or what is doing the work, under what arrangement;
- **information and state** — what is current, relevant, and actually controlling the work;
- **verification** — what a check can validly establish;
- **outcome evaluation** — what changed, for whom, compared with what, at what level, and over what horizon.

The studies behind those distinctions come from writing, software, education, radiology, fact-checking, legal work, workplace deployments, model evaluation, and other settings. They do not estimate one universal effect of `AI`, and these four headings are not a claim that the subject has exactly four natural parts.

They are useful because each kills a shortcut.

A credible case where direct assistance loses to another arrangement kills `human + AI is always the best configuration`. A case where updated evidence is retrieved but stale state still controls the answer separates retrieval from reliable use. A test that runs correctly while missing required behavior separates checker type from checker adequacy. Assisted performance improving while later unaided performance does not separates those outcomes.

That is a much more useful starting point than asking whether `AI works` in the abstract.

## Persistence turns interaction into a work-system problem

A one-shot prompt has an obvious present tense. A long-running project has history.

Which decision is current? Which source version should control this task? Which earlier conclusion has been superseded? Did a result change because the evidence changed, the prompt changed, or the model simply behaved differently on another run?

This project ran into those questions repeatedly. Some of the machinery we built helped; some of it became its own bug farm.

Once work persists, **presence is not enough**. Some mechanism has to distinguish state that exists from state that should currently influence the work, and important changes need to be explainable when the stakes justify the overhead.

The same expansion happens with checking. `Be accurate` is an instruction, not an oracle. When the workflow produces more surface than a person can carefully inspect, the reliability question becomes which properties have cheap direct checks, which require comparison with primary evidence, and which still require judgment.

Outcome claims expand the object again. A faster answer, a better draft, a higher practice score, and an organization-level improvement are different things. Once the claim moves beyond `did the model answer this request?`, evaluation has moved beyond the prompt too.

## The larger object is the work system

Earlier drafts used **epistemic environment** as an umbrella for what a project is allowed to treat as known, current, relevant, checked, and actionable. I still like the phrase for that narrow job, but the argument does not depend on branding a new construct.

The claim is stronger without it: **for persistent or consequential AI-assisted work, reliability depends on the work system around the prompt.** Configuration, state, verification, and outcome measurement can each break a result even when the prompt itself is excellent.

Persistence is not presented here as a literature-proven causal treatment. It is the condition that makes these failures accumulate, interact, and survive long enough to matter in the kind of work this project studies.

## Use only as much process as the risk earns

There is no threshold where prompt engineering expires and a grander discipline begins.

What matters is the failure surface and the cost of escape. A disposable brainstorming prompt has little downstream reach. A months-long research project with changing sources, several model calls, downstream publication, and multiple reviewers gives plausible errors more places to survive.

More surface does not automatically justify more ceremony. A cheap valid check is better than an elaborate ritual that observes the wrong property. Extra provenance, review, state tracking, or measurement should earn its maintenance cost against a real failure someone cares about.

That proportionality rule applies to everything that follows.

The prompt is one control surface inside the work. **The rest of the report is about the machine around it.**
