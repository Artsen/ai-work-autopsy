# AI Work Autopsy

## What Breaks When AI-Assisted Work Outgrows the Prompt

**John Crafts**  
Repository-backed practitioner report  
**V1 / EDIT-0003**  
https://github.com/Artsen/ai-work-autopsy

---

# 0. We used AI to write a report about using AI

I’m John Crafts, the human producer of this project. This is a repository-backed practitioner report for people doing AI-assisted research, analysis, coding, writing, and decision support that persists long enough, matters enough, or produces enough material that one person cannot casually keep the whole thing in their head.

Its central argument is modest: once AI-assisted work becomes persistent or consequential, prompt quality is only one part of the reliability problem. The arrangement of human and AI work, the state that actually controls decisions, the validity of checks, the outcome being measured, and the willingness to revise local choices start to matter too.

AI helped research, critique, structure, test, code, and write this report.

That is an obvious credibility problem.

If the report ends up too optimistic, maybe the models helped talk us into it. If it ends up too skeptical, maybe I built a machine for confirming my own anxiety. If a paragraph sounds suspiciously neat, there is a decent chance a model helped make it neat.

I do not have a clever disclosure that makes the circularity disappear. The best I can do is make enough of the process inspectable that a skeptical reader can find where the argument came from and where it changed.

A pronoun note: **I** means me, the human author. **We** means the mixed project process when my decisions and model work are too entangled for either `the human did it` or `the AI did it` to describe the work accurately.

## The report is three things at once

This is an evidence synthesis, a practitioner argument, and a case study of the process that produced both.

Those layers are related, but they are not interchangeable. External studies support bounded empirical claims. The repository records what happened inside this project. The manuscript then draws practitioner implications from both. When the evidence only supports a narrow result, the prose is supposed to stay narrow too.

The working chain is:

```text
source -> evidence -> claim -> manuscript
```

The repository also keeps decisions, reviews, experiments, corrections, and failed ideas. That history matters because the project changed its mind. The original five-part framework is still there even though this report no longer uses it.

## Receipts make disagreement easier to locate

Version control can show that bytes changed. Provenance can show where an assertion came from. A validator can show that references resolve. A reviewer can expose a weakness the producer missed.

None of those makes the substantive conclusion true.

The narrower benefit is inspectability. If a claim is too broad, a source was misread, a reviewer added no real failure coverage, or an attractive framework biased what we looked for, there is somewhere below the polished prose to inspect that problem.

That is the contract of this report: the receipts are an audit surface, not a certificate.

## Scope

The report is mainly about **persistent or consequential AI-assisted knowledge work**. A two-minute rewrite or brainstorming prompt usually does not need a provenance ledger, a blind review harness, or an epistemology seminar. A decent prompt and ordinary judgment may be enough.

The problems here become more visible when work survives across sessions, accumulates sources and decisions, feeds downstream choices, or generates more output than one person can comfortably inspect. The studies cited later do not collectively prove a special causal law of persistence. Persistence is the project condition under which these otherwise separate problems become harder to ignore at the same time.

So this is not a prompt guide. It is a report about the work system around the prompt when the interaction stops being the whole job.

---

# 1. The prompt is too small a unit for persistent work

Prompting matters. A vague instruction can produce vague work; missing context can send a model in the wrong direction; a well-structured request can make a task easier to perform and inspect.

The mistake is treating prompt quality as a proxy for work quality.

A model can follow an excellent instruction and still use stale evidence. It can produce a clean answer nobody checks against the property that matters. It can improve a metric that is not the decision-relevant outcome. A second model can endorse the result without adding much new failure coverage.

Those failures live partly outside the prompt and sometimes outside the response.

For a disposable task that may be fine. If I ask for ten names or a rewrite I can judge immediately, the interaction can begin and end in one sitting. The current state is obvious and the output is cheap to throw away.

Persistent work accumulates history: sources, requirements, intermediate artifacts, corrections, assumptions, decisions, and prior model output that becomes new input. The amount of generated material can eventually exceed what one person can casually inspect. At that point the current prompt still matters, but it is no longer a complete description of what determines the result.

## Four recurring places to look

The evidence in this report comes from heterogeneous settings: writing, software, education, radiology, fact-checking, legal work, workplace deployments, model evaluation, and others. They do not estimate one universal effect of `AI`.

They are often more useful here as bounded counterexamples to broad shortcuts.

Across the current claim ledger, the most useful recurring distinctions landed in four places:

- **configuration** — who or what is doing the work, under what arrangement;
- **information and state** — what is current, relevant, and actually controlling the work;
- **verification** — what a check can validly establish;
- **outcome evaluation** — what changed, for whom, compared with what, at what level, and over what horizon.

These are the parts of the current corpus that earned sustained treatment. They are not presented as a complete map of AI-assisted work.

The point of grouping them is practical. One credible case where direct assistance loses to another arrangement is enough to kill the universal rule that `human + AI` is always the best configuration. One case where updated evidence is retrieved but stale state still controls the answer separates retrieval from reliable use. One case where a test runs correctly yet misses required behavior separates checker type from checker adequacy. One case where assisted performance improves while later unaided performance does not separates those outcomes.

That is a different kind of conclusion from `AI works` or `AI fails`.

## Persistence makes state and handoffs harder to ignore

A one-shot prompt has an obvious present tense. A long-running project has history.

Which decision is current? Which source version should control this task? Which earlier conclusion has been superseded? Did a result change because the evidence changed, the prompt changed, or the model simply behaved differently on another run?

This project ran into those questions repeatedly. Some of the machinery we built helped; some of it became its own bug farm. Those are project observations, not evidence that every serious workflow needs our source ledger or integrity tooling.

The broader synthesis is smaller: once work persists, **presence is not enough**. Some mechanism has to distinguish state that exists from state that should currently influence the work, and important changes should be explainable when the stakes justify the overhead.

The same thing happens with checking. `Be accurate` is an instruction, not an oracle. When the workflow produces more surface than a person can carefully inspect, it becomes useful to ask which properties have cheap direct checks, which require comparison with primary evidence, and which still require judgment.

Outcome claims expand the object again. A faster answer, a better draft, a higher practice score, and an organization-level improvement are different things. Once the claim moves beyond `did the model answer this request?`, evaluation has moved beyond the prompt too.

## A work system, not a magic umbrella

Earlier drafts used **epistemic environment** as an umbrella for the conditions surrounding the work. I still find the phrase useful in one narrow sense: what the project is allowed to treat as known, current, relevant, checked, and actionable.

It is not a measured construct and it should not carry the whole book on its back.

The working thesis is therefore ordinary on purpose: **for persistent or consequential AI-assisted work, reliability depends on more than the prompt.** The surrounding work system matters because configuration, state, checking, and outcome measurement can all fail independently of prompt quality.

That is project synthesis, not a literature-established causal law of persistence.

## Use only as much process as the risk earns

There is no threshold where prompt engineering expires and a grander discipline begins.

What matters is the failure surface and the cost of escape. A disposable brainstorming prompt has little downstream reach. A months-long research project with changing sources, several model calls, downstream publication, and multiple reviewers gives plausible errors more places to survive.

More surface does not automatically justify more ceremony. A cheap valid check is better than an elaborate ritual that observes the wrong property. Extra provenance, review, state tracking, or measurement should earn its maintenance cost against a real failure someone cares about.

That proportionality rule applies to everything that follows.

The prompt is one control surface inside the work. The rest of the report asks what happens when we stop pretending it is the whole machine.

---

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

---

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

---

# 4. Having the information is not the same as using it

One of the stranger failures in this project happened after we had already built a source ledger, evidence records, review states, and a fairly obsessive trail of receipts.

A later framework-blind discovery run surfaced a useful paper by Cui and colleagues on generative AI and software developers.

We checked the repository.

The paper was already there.

It had a source record. We had found it earlier. We had simply never progressed it into reviewed evidence.

Nothing was missing in the ordinary sense. The information existed inside the project and still failed to affect the synthesis when it mattered.

That anecdote is not external proof. It is a good example of the problem this chapter cares about: information can be present without becoming controlling state.

## Capacity, retrieval, and use are different things

A large context window tells you how much material a model can accept. It does not certify uniform use of everything inside it.

Liu and colleagues showed this in long-context experiments where performance often varied with the position of relevant information. Their evaluated models included older systems such as GPT-3.5-Turbo and Claude 1.3, so the exact positional pattern should not be projected unchanged onto current frontier models. The durable boundary is narrower: **capacity is not evidence of uniform use**.

Noise adds another problem. NoisyBench tested reasoning systems across eleven datasets with random documents, irrelevant chat history, and hard-negative distractors. The authors reported substantial degradation in evaluated conditions, with some drops reaching as high as 80%.

That number is benchmark-specific and version-sensitive, but it punctures the comforting idea that irrelevant context is merely dead weight. Plausible distractors can compete with useful state.

Several agentic workflows in the same study also degraded under noisy conditions even when they helped under clean ones. That finding does not isolate one universal mechanism, and it comes from the same source as the other NoisyBench results. It is still enough to show that adding scaffolding does not guarantee contaminated state will be cleaned up before it propagates.

## Retrieval can succeed while resolution fails

Persistent memory gives us a cleaner state-conflict example.

The STALE benchmark evaluated long-term-memory systems across 400 expert-validated conflict scenarios and 1,200 queries. Later observations invalidated earlier memories, and the downstream questions tested whether the system could resist stale premises and adapt to the newer state.

Evaluated systems often retrieved the updated evidence and still accepted outdated premises embedded in later queries. The best evaluated model reached 55.2% overall accuracy on the benchmark.

That is not a production failure rate for ChatGPT Projects, enterprise knowledge bases, or whatever memory system someone deploys next year. It establishes a smaller but important point: **retrieving an update does not guarantee that the update wins**.

When old and new state coexist, a system needs some way to resolve which one should control the answer.

## Four jobs that are easy to blur together

`The model had the information` can hide several different questions:

- **Availability:** could the system access the information at all?
- **Retrieval:** was the relevant item surfaced for this task?
- **Retention:** did it persist across time?
- **Resolution:** when state conflicts, which version actually controlled the decision?

A workflow can succeed at the first three and still fail at the fourth.

Our Cui miss was even simpler. The source was retained and discoverable, but it had not entered the reviewed-evidence path used for synthesis. Storage existed; workflow participation did not.

That distinction becomes increasingly useful as projects accumulate source versions, earlier conclusions, rejected ideas, human corrections, model-generated intermediates, and assumptions that were once true and later became stale.

The external studies above do not directly test a months-long research repository like this one. The repo supplies the project example; the literature supplies narrower failure modes that make the example less surprising.

## Provenance helps locate state problems; it does not solve them

Provenance can tell you which source, version, decision, or review state a conclusion depended on. If an old decision is superseded, that relationship can preserve the history without treating the old decision as current guidance.

Those are engineering choices in this project. The long-context and memory studies do not validate our exact ledger or invalidation rules.

That boundary matters because `we built provenance` can otherwise become another magical phrase.

When a result looks wrong, `did the correct information exist somewhere?` is often too weak a debugging question. Ask instead:

- Was the relevant information available?
- Was it surfaced for the task?
- What competed with it?
- Was newer state supposed to supersede something older?
- Which premise actually controlled the decision?

Maybe the fix is retrieval. Maybe it is less noisy context. Maybe it is explicit invalidation. Maybe the information was present and the model reasoned badly anyway.

Those are different failure classes.

The chapter's empirical boundary is correspondingly modest:

> **Information being available, retained, or retrieved is not equivalent to reliable use of the relevant and current information.**

For persistent work, `Can the model see it?` is only part of the state question. The more useful question is which state is actually in control, and whether the workflow can notice when that state has gone stale.

---

# 5. Verification is not a magic second opinion

There is a comforting ritual in AI-assisted work:

1. ask the AI to do something;
2. ask another AI to check it;
3. feel better.

Sometimes that second pass is useful. The useful part is the failure coverage it adds, not the fact that a second opinion exists.

A fresh chat creates procedural separation. A different model creates a different configuration. A human creates another kind of reviewer. A test creates an executable check. Those labels describe the checker; they do not establish what the checker can validly conclude.

## Another reviewer can help without being independent

A second model may catch a contradiction, bring stronger domain knowledge, see evidence the producer missed, or respond differently under an adversarial prompt. It may also reproduce the same mistake.

The reviewed evidence gives several reasons to keep `another observation` separate from `another independent line of defense`. Self-review can inherit bias toward a model's own output. Critique ability differs from generation ability. More debating agents do not automatically beat strong simple baselines. Reviewer effectiveness changes by failure type, and individual LLM-judge calls can be unstable.

There is positive evidence too. Adversarial review can surface objections the producer missed. Repeated sampling can be useful when variance matters. Automated reviewers can help when they are calibrated to abstain or escalate uncertain cases.

So the useful question is **marginal coverage**: what errors did the extra review catch, what did both reviewers miss, and what false positives or adjudication work did the extra pass create?

This project records fresh model calls as separate observations with separate provenance. It does not upgrade them into independent empirical confirmation merely because they happened in different windows.

## Deterministic checks are excellent when the oracle is good

Executable checks can be cheap, repeatable, scalable, and indifferent to persuasive prose.

A schema validator does not care how confident the model sounds. A checksum does not get talked into accepting a different file. A unit test can repeatedly check a behavior without getting tired.

The limit is the oracle.

One study in the reviewed corpus examined erroneous software patches that passed the original SWE-Bench tests. The tests executed correctly; the suite did not specify the issue completely enough to reject every bad patch.

A passing test therefore establishes what the test actually checked. The same boundary applies to human review: people can misunderstand the requirement, skim, anchor on framing, or inspect the wrong property.

`Human`, `AI reviewer`, and `deterministic test` are categories. Validity comes from the relationship between the check and the property being checked.

## Start with the property

The most useful verification question I have found is simple:

> **What are we trying to establish, and what can this check actually observe?**

Malformed JSON has a cheap oracle: parse it. A code path with well-specified expected behavior may have a test. A research claim that might misrepresent a paper needs comparison with the source. An architectural assumption that was never encoded may require targeted judgment.

Reviewer selection follows the same logic. One study in the corpus found that cross-model auditor effectiveness varied by failure category; a selector calibrated to known bias types outperformed the strongest fixed auditor in that setting. That result does not give us a universal reviewer router. It shows why `use the strongest reviewer` can be too coarse.

Agreement also needs care. Repeated judge calls can tell you that a judgment is becoming more stable. Stability tells you something about consistency, not factual correctness.

## Let uncertainty survive the check

Verification systems like PASS or FAIL because those outputs are easy to automate. Some cases deserve `uncertain`.

One reviewed evaluation approach calibrated LLM judges so uncertain preference judgments could be abstained on or escalated while maintaining a target human-agreement risk in that setting. The mechanism is specific to that evaluation design, but the engineering lesson is useful: a verifier does not need to pretend every case is equally decidable.

The next step might be source comparison, a stronger automated check, another critic, human judgment, or simply holding the claim. Which route makes sense depends on the property and the cost of escape.

## Verification is not outcome evaluation

Verification asks whether an artifact, claim, decision, or output satisfies some property or reference: does the JSON parse, does the code meet the test, does the claim match the source?

Outcome evaluation asks whether the deployed arrangement produced the result the decision actually cares about: faster work, better quality, durable capability, fewer escaped errors, or organization-level change.

Those are different jobs. Section 6 handles the second one.

## What we kept in practice

The project sometimes summarizes its policy as **verification is routing, not a staircase**. That is engineering shorthand, not a literature-proven architecture.

In practice, it means defining the failure first, using the cheapest valid check that can observe it, comparing with primary evidence when the property is evidentiary, using model critics as fallible detectors, and escalating ambiguity when cheaper checks cannot settle it.

If a simple oracle exists, use it. If another review pass mostly creates restatement and adjudication noise, stop buying the reassurance.

The empirical boundary underneath that policy is narrower:

> **Verifier type alone does not determine verifier validity.**

Everything beyond that is local workflow design.

---

# 6. Success can answer the wrong question

There is a simple way to make an AI project look successful: choose a metric the system improves, measure it while the assistance is present, and stop there.

The metric may be legitimate. The trouble comes when the claim grows larger than the measurement.

`Faster with AI` becomes `more productive`.

`Better while assisted` becomes `learned more`.

`Better individual output` becomes `better for the organization`.

Two recurring mistakes matter especially in the evidence reviewed here: performance **while assistance is present** is a different outcome from performance **after assistance is removed**, and improvement at the **individual or local level** does not by itself establish improvement at the **collective or organizational level**.

## Better with the tool can diverge from later unaided performance

A randomized high-school mathematics experiment by Bastani and colleagues gives one of the clearest examples.

During AI-assisted practice, students using an unrestricted GPT-based system performed substantially better than students without AI. Students using a teacher-designed, guardrailed tutor performed even better during assisted practice.

Then the AI was removed.

On the later unassisted exam, the unrestricted-GPT group performed significantly worse than control. The guardrailed tutor avoided that penalty, but it did not produce a positive unassisted-exam effect over control.

That experiment does not establish a general deskilling law. It shows that assisted-practice performance did not answer what students would do later without the system.

There is counter-pressure in workplace evidence. In a customer-support deployment studied by Brynjolfsson and colleagues, previously exposed workers remained above their pre-AI productivity baseline during periods when the assistant stopped supplying suggestions. The authors treated that pattern as suggestive evidence that some reusable behavior had been learned.

The designs are not directly comparable. Together they make the measurement rule clearer: if later unaided capability matters, measure it.

## A local win may not roll up

Doshi and Hauser provide a clean example because two outcomes moved differently in the same experiment. Writers who received GPT-4-generated story ideas produced stories that evaluators rated more highly. At the same time, the AI-assisted stories became more similar to one another than the human-only stories.

That similarity result is not a verdict on culture or long-run creativity. It shows that individual-quality and distribution-level diversity can move in different directions.

A Microsoft 365 Copilot field experiment gives a messier version of the same warning. Users spent roughly two fewer hours per week on email during the latter part of the experiment and reduced work outside normal hours. The researchers did not detect a broad change in measured task quantity or composition over the study horizon.

Those local benefits are real. They simply do not answer every organization-level question someone may want to attach to them.

If the decision concerns one worker's output, measure that. If it concerns diversity across a pool, measure the pool. If it concerns organizational change, define an organization-level outcome before a local proxy quietly becomes the answer.

## `AI productivity` needs coordinates

Across the reviewed studies, researchers measured completion time, throughput, evaluator-rated quality, correctness, diagnostic quality, assisted-practice performance, later unassisted performance, empathy, time spent on email, cross-output similarity, and more.

Those measures are not interchangeable.

A useful success statement usually makes six coordinates visible:

- **Outcome** — speed, quality, correctness, later capability, diversity, or something else;
- **Population** — who was actually studied;
- **Intervention** — the configuration and assistance design;
- **Comparator** — human alone, AI alone, the prior workflow, or another design;
- **Level** — individual, team, pool, organization, or another unit;
- **Horizon** — during the task, immediately after, after the tool is removed, or months later.

These are not stages. They are enough information for somebody else to know what the result applies to.

Compare:

> **Mushy:** `AI increased productivity.`

with:

> **Bounded:** `For this group, using this assistance design reduced time spent on this task over this measurement period compared with the prior workflow. We did not measure later unaided capability or organization-level output.`

The second sentence is less headline-friendly and much more useful.

## Population can reverse the story

Several studies in the corpus found larger gains among lower-experience, lower-baseline, or self-identified-difficulty groups in their settings. Another entrepreneurship experiment showed the opposite directional pattern: lower-baseline entrepreneurs did worse while higher-baseline entrepreneurs improved.

That does not produce a universal novice-versus-expert rule. Experience, baseline performance, skill, and self-identified difficulty are different measures, and effects can change by task and environment.

Keep the population inside the claim until transport to another group has evidence behind it.

The same discipline applies to negative findings. `AI made this metric worse` does not become `AI harms workers`, `AI harms learning`, or `AI harms organizations` without the same work on outcome, population, intervention, comparator, level, and horizon.

Nobody needs a giant evaluation matrix for every chatbot-assisted email. Expensive deployments, job redesigns, ROI claims, and claims about human capability deserve more than `the dashboard moved while the tool was on`.

A favorable metric can be completely real and still answer the wrong question.

Before celebrating or panicking, ask the smaller one first: **better at what, exactly?**

---

# 7. What survived the autopsy

The reviewed corpus and this project's failures kept returning to four distinctions:

- what arrangement is doing the work;
- what information and state are controlling it;
- what a check can actually establish;
- what outcome the deployment really improved.

For practice, I use those as a **provisional, non-exhaustive checklist**. They are the recurring distinctions that proved most useful in this reviewed corpus, not a complete map of AI-assisted work.

There is one cross-cutting question: **what would make us change the local decision?** Revision is not another stage. It is the decision policy that consumes changed state, verification findings, outcome evidence, and process cost.

## A compact field guide

### What arrangement are we actually testing?

Who drafts, decides, approves, routes, or handles uncertain cases? What does each actor see? What plausible alternative are we comparing against?

`Human + AI` is rarely precise enough to answer those questions.

### What state is actually controlling the work?

Which source, requirement, or decision is current? What is historical? What happens when two pieces of state conflict? Can an important result be traced to the material that influenced it?

The machinery should match the problem. A spreadsheet may be enough. A codebase may already have version control. Some research workflows need source versions and claim provenance. The goal is legible control state, not imitation of this repository.

### What does each check establish?

Start with the failure. Malformed output may need a parser. Known code behavior may need a test. A research claim may need source comparison. An architectural assumption may need judgment.

The check earns its place by observing a property you care about.

### What outcome are we calling success?

Name the population, intervention, comparator, outcome, level, and horizon closely enough that somebody else can tell what the result applies to.

If goals conflict, say which one governs the decision. Faster output and durable learning can point in different directions. So can individual quality and collective diversity. `Productivity` will not settle that argument for you.

### What would make us change the decision?

A local choice should have some idea of what counts against it. Maybe review time eats the drafting gain. Maybe unsupported claims escape too often. Maybe a simpler configuration performs just as well. Maybe a local speed improvement disappears at the team level.

No universal cutoff falls out of the current evidence. The useful part is keeping the local choice revisable.

## One worked example

Suppose the workflow is:

> Give an AI a folder of approved sources, ask it to draft a research summary, then have a human approve it.

The checklist exposes several hidden choices.

**Arrangement:** the AI synthesizes and the human approves. An alternative might have the AI extract source-bound evidence first and leave synthesis to the human.

**State:** which source versions are current, and what tells the workflow when one has been superseded?

**Verification:** human approval is a role, not an oracle. Citation existence may be checked automatically; factual support may require source comparison; ambiguous synthesis may still need judgment.

**Outcome:** if the goal is faster summaries, measure turnaround time. If the goal is fewer unsupported claims, measure that separately. If analyst learning matters, assisted speed will not answer it.

**Revision:** change the arrangement if review time erases the savings, unsupported-claim escapes become unacceptable, or a simpler process performs just as well.

Nothing there requires our exact research machinery. It requires the assumptions to be visible enough to test.

## Use as much process as the problem earns

This project repeatedly created work for itself, which makes it a useful warning against maximal process.

For disposable brainstorming, ordinary judgment may be enough. For a medium-stakes summary, source links plus a focused factual check may be sufficient. For a high-consequence decision that must survive handoffs and later revision, stronger provenance and targeted review can earn their cost.

Those are examples, not maturity levels.

The standard is proportionality: does the extra process buy error control, inspectability, or revisability against a failure expensive enough to care about?

If a cheap valid check settles the property, use the cheap check.

That is what survived the autopsy: a set of useful questions, plus permission to use fewer of them when the work does not justify the overhead.

---

# 8. Autopsying the autopsy

After arguing for inspectable, bounded, revisable AI-assisted work, the project owes the reader one uncomfortable question:

**Did all of this machinery actually earn its keep?**

Sometimes.

Some controls changed the project in useful ways. Others mostly discovered complexity the methodology had created for itself. The distinction matters more than the raw number of catches.

## The cheap boring parts were the easiest to justify

Separating sources, atomic evidence, claims, and manuscript prose made it harder for an appealing sentence to quietly become stronger than the paper underneath it. Keeping failed frameworks and superseded decisions preserved why the argument changed. Deterministic integrity checks caught broken references, impossible states, and ledger drift once the relevant invariant was clear.

Those checks never became truth machines. The validator can tell us that a reference resolves or a status rule is violated. It cannot decide whether a paper was interpreted fairly or whether a conclusion is substantively correct.

That boundary is part of why the machinery remained useful. A cheap check with a narrow oracle is often better than an elaborate check whose authority is mostly aesthetic.

## Kill criteria created a real exit

The original five-verb framework survived long enough to become attractive. The useful methodological move was writing down how it could lose before the project knew whether it would.

When collaboration stopped behaving like a stage, state crossed the Ground/Compound boundary, and verification refused to stay at the end of an arrow, retirement was available as a legitimate outcome rather than a branding embarrassment.

That is a kind of process control I would keep: explicit exit conditions for ideas the producer is likely to become attached to.

## Heavyweight challenge earned its keep at a synthesis boundary

The clearest example is EXP-0009, the framework-blind evidence-selection stress test.

An earlier adversarial review noticed that the project had become good at auditing reasoning **after evidence entered the corpus** without really testing how the framework might have shaped what entered the corpus in the first place.

So we scrubbed project categories from the reviewed evidence and asked one fresh condition to organize it without the framework. A separate condition searched outward from a neutral research question.

The clustering did not reveal a replacement framework. The discovery condition mattered more: it surfaced materially relevant studies absent from the reviewed evidence set, including one paper that the repository had already discovered but never progressed into reviewed evidence. Several newly surfaced papers survived primary-source checking and later changed the synthesis.

That was real value. It targeted an upstream failure the ordinary informed workflow was poorly positioned to see.

I would not run that machinery for every claim.

## The same machinery created its own defects

EXP-0009 also produced four setup problems before the live run: category leakage in the blind corpus, a discovery prompt that accidentally advertised the existence of a hidden framework, a reproducibility receipt tied to mutable Git state, and a validity rule that initially mixed JSON formatting with scientific usefulness.

The cost record classifies those as **self-induced methodology defects**.

That is the correct accounting. If a twenty-step process creates four new ways to fail and then catches all four, the project has not discovered four free units of epistemic value. It has discovered maintenance.

The source-state work told the same story at larger scale. A single overloaded source status looked too crude, so we tried replacing it with several cleaner dimensions. Testing the design across the live corpus showed that many of those properties did not even belong at one source-record scope. Review, mutability, supersession, publication manifestation, rights, custody, and current availability had different targets and time semantics.

The fix required a more scoped model, more tests, and more migration rules. Some of that was justified. Some of it was the price of choosing to model the problem at that resolution.

Methodology can become its own state-management problem.

## Failed runs stayed failed

One review run exhausted its output budget before producing a valid trial. We preserved that execution as failed provenance instead of silently increasing the budget, rerunning, and rewriting history as though Attempt #1 never happened.

A later replacement run was authorized separately.

That degree of fussiness is unnecessary for ordinary exploratory work. It matters when the run itself is part of the evidence about whether the method survived challenge.

The same rule applied to model reviewers more generally. Fresh blind and informed calls caught real problems, but same-family calls remained provenance-distinct observations rather than an independent committee. Once new passes mostly repeated the same criticism, reviewer count stopped being a useful proxy for epistemic strength.

## The API bill was tiny; the method was not

The first prospectively instrumented method-cost run made another problem visible: unmeasured labor had been easy to mistake for free labor.

The project adopted a simple rule: **unknown stays unknown**.

For EXP-0009, the two planned API conditions had a contemporaneous published-list-price estimate of about **$1.48 total**. The active command bridge around the live execution was measured at **4.5 seconds**.

That obviously was not the whole cost.

Human reading and adjudication time was not prospectively timed. Astra's preflight charge was unknown. ChatGPT product/tool use was not converted into a fake API-equivalent bill. Setup and synchronization created substantial mechanical work.

The useful economic lesson is qualitative: model calls can be cheap while the surrounding design, checking, synchronization, and interpretation are expensive.

## What I would keep

I would keep:

- cheap deterministic integrity checks once the invariant is clear;
- source/evidence/claim separation where wording and provenance matter;
- explicit kill criteria for ideas with strong producer attachment;
- blind discovery or reclustering **periodically**, at major synthesis transitions where selection closure is plausible;
- model critics with a defined job and observable marginal value;
- preserved failed executions when the run itself matters methodologically.

Everything else should justify its maintenance burden.

That includes the method described in this report.

Process can reduce uncertainty. It can also manufacture new state, interfaces, assumptions, and places to be wrong. For this project, the heavyweight machinery appears to have earned its burden at a few major synthesis boundaries. It did not earn the right to become the default procedure for everything.

That is the method result I trust most because it makes the method smaller, not larger.

---

# 9. What we still do not know

The project now has several conclusions it can defend more carefully than when it started.

It also has a better list of things it still cannot answer.

That second list is not a ceremonial `more research is needed` section. These are gaps that would change real decisions if they were resolved.

## Does AI build durable capability or only assisted performance?

We now have direct evidence that those outcomes can diverge.

Bastani and colleagues showed students improving substantially during AI-assisted practice while one unrestricted-GPT group later performed worse than control after the tool was removed. Customer-support evidence points in another direction, with previously exposed workers appearing to retain some improved behavior when suggestions were unavailable.

That is enough to reject `better with AI = durable learning` as a shortcut.

It does not tell us the long-run skill story for professional knowledge work.

What happens to analysts, developers, researchers, designers, lawyers, and other workers after months or years of systems that draft, critique, search, summarize, and increasingly perform the hard middle of the task? Which interaction patterns teach reusable structure? Which create dependency? Does attempting a task before seeing AI output improve retention? How does expertise change the answer?

The current corpus stops before those questions.

## What happens when local gains become organizational redesign?

Individual and local gains are well represented in the literature. Organization-level redesign is much thinner.

A worker can save time on email without a detectable broad change in measured task composition. Writers can produce higher-rated stories while the pool of stories becomes more similar. A human can improve with AI without the combined system beating the strongest standalone actor.

Those results tell us to keep levels of analysis separate. They do not tell us what happens when a company changes staffing, approval paths, handoffs, incentives, training, or job boundaries because AI is available.

Do local savings accumulate, disappear into more work, or move the bottleneck? Does one group's gain create review burden for another? What happens to coordination when humans and agents generate far more intermediate material than before?

Most `AI productivity` arguments become more interesting when the unit stops being one person completing one task.

## Can people learn to choose good configurations?

Section 3 treats configuration as part of the intervention. Somebody still has to choose it.

The current evidence shows a jagged frontier: routing or selective automation can outperform routine direct assistance in some structured settings, while direct assistance produces large gains elsewhere.

What we know much less about is whether users can predict those boundaries in advance and improve that calibration over time.

Can people learn to recognize tasks where a model is likely to help, mislead, or require strong review? Does experience transfer across changing models and tasks? How should uncertainty be surfaced without turning every workflow into a cockpit full of warning lights?

The literature gives local comparisons, not a universal router.

## How much verification is enough?

We know why several shortcuts fail: reviewer count is not independence, tests are limited by their oracle, humans can inspect the wrong property, and model critics vary by failure type.

That supports property-first verification. It does not tell us the optimal budget.

For a real workflow, I would like a cost curve: what does each additional deterministic check, model critic, selective escalation step, or human review catch? How many false positives does it generate? How much delay and adjudication work does it create? How do those tradeoffs change across failure classes and stakes?

Our own method-cost work is one project-specific datapoint. It mostly taught us how much cost we had failed to measure.

There is no general answer yet for `how much checking should this workflow buy?`

## When does externalized project memory earn its cost?

This repository makes a practical bet on keeping sources, evidence, decisions, revisions, provenance, and failures outside any one model conversation.

The first half gives failure-mode reasons to care: relevant information can be present without being used; memory can retrieve updates while stale premises survive; large contexts can contain distracting state.

Those results do not validate our particular remedy.

The comparison I still want is boring and important: months-long professional work using raw chat history versus rolling summaries versus retrieval over authoritative artifacts versus structured editable memory with explicit supersession. Which improves real project outcomes? Which costs more to maintain than it saves? At what scale does explicit state management become worthwhile?

The repo is a field case, not a randomized trial of itself.

## What happens when AI can produce more than humans can review?

This is already a practical supervision problem.

One person can orchestrate several coding, research, or writing agents that collectively generate more material than that person can read line by line. Automated review can then generate more findings than the person can adjudicate.

The bottleneck becomes recursive.

We have evidence weakening `more agents = more safety`, plus evidence about reviewer instability, failure-specific auditing, noisy agentic state, and long delegated artifact degradation.

What is missing is the supervision curve.

How many concurrent agents can one person oversee before review quality collapses? What should be sampled? Which exceptions deserve escalation? How do correlated errors move through handoffs? When does automated review reduce burden, and when does it replace a pile of generated work with a pile of generated warnings?

For persistent AI-assisted work, this may become one of the most important open questions.

## The field will keep moving

Exact task-performance numbers, reviewer rankings, interface comparisons, and allocation policies can age quickly as models, tools, prices, and workplace practices change. Broader reasoning boundaries may age better.

That means the report should be versioned, and readers should be able to tell which conclusions depend heavily on fast-moving capability assumptions.

It also means a future compact operating model may eventually earn stronger authority than the provisional checklist in Section 7. The current evidence does not force that choice, and this V1 does not need to manufacture one.

## What should trigger the next experiment?

Not boredom. Not an empty slot in the bibliography. Not the existence of another benchmark on arXiv.

The next serious research run should be pulled by one of these boundaries because a real decision needs a stronger answer.

Right now I do not know the long-run skill effect of persistent AI use, the organization-level consequences of broad deployment, the optimal verification budget, the best external-memory architecture, or the supervision capacity of one human managing many agents.

Those are useful unknowns because they tell us where the current manuscript has to stop.

---

# 10. Inspect the body

This report began with an awkward fact: AI helped make the argument you just read about using AI competently.

The process never escaped that circularity. It made more of it inspectable.

If you want to challenge the report, start at the layer you distrust instead of arguing with the finished prose.

Repository: **https://github.com/Artsen/ai-work-autopsy**  
Manuscript line: **V1 / EDIT-0003**

## Pick the layer you distrust

If a **claim is too broad**, start in `research/claims/`. The claim records show current wording, supporting evidence, caveats, and what the project says it is not claiming.

If the **evidence does not support the claim**, move down to `research/evidence/`.

If an **evidence record misrepresents the paper**, follow its `source_id` into `research/sources/` and then the primary source.

If you think the **project selected evidence to fit its story**, inspect `research/deep-research/`, `research/research-gaps.md`, and especially `experiments/EXP-0009/`. That experiment exists because the project eventually realized that auditing interpretation after evidence entered the corpus did not audit the upstream selection process.

If you think the **five-verb framework was killed for narrative convenience**, inspect `research/framework-kill-criteria.md`, `research/framework-autopsy-v1-final.md`, and `decisions/DEC-0009-retire-five-verb-framework.md`. The old model is still there.

If you think the **reviewers were AI models agreeing with themselves**, inspect `reviews/`. The repository records which calls were blind or informed, which model/configuration produced them, what failed, and where separate calls are explicitly treated as separate observations rather than independent evidence.

If you think the **methodology is absurdly overbuilt**, start with `experiments/EXP-0001/` and Section 8. The cost records preserve unknowns and self-induced defects rather than turning every catch into a victory.

If you think the **validator proves less than the prose implies**, inspect `tools/research_integrity.py` and `workflow/VERIFICATION.md`. The validator checks specified structural invariants. It does not decide whether a paper was interpreted fairly or whether a conclusion is true.

For a short summary of the current empirical claims, use `research/claims/README.md`. For ordinary publication-style source navigation, use the V1 references file next to this manuscript.

## The repository is not homework

Most work should not have 100-plus evidence records, controlled review harnesses, source-state migration dry runs, and a graveyard for murdered frameworks.

Use as much depth as the disagreement and stakes deserve.

A practitioner can stop with the field guide. A researcher can attack the evidence boundaries. Someone convinced the whole thing is AI-assisted epistemology cosplay can follow the receipts and produce a much more specific insult.

That would be progress.

## One rule survived better than the framework

The project repeatedly watched both models and humans produce plausible reasons to keep believing ideas they already liked.

That is why the final norm is still:

> **Question yourself as hard as you question the AI.**

It does not guarantee good work. It does make the human part of the failure surface harder to hide.

The rest is in the repo.

---

# References

See [`REFERENCES.md`](REFERENCES.md) for the reader-facing bibliography and links into the canonical source ledger.