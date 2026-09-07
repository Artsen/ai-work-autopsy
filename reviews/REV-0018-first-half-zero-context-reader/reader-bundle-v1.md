# REV-0018 first-half reader bundle

This packet contains the first eight contiguous drafted sections (0 through 7) of a larger practitioner report about AI-assisted knowledge work. Later methodology-autopsy, open-questions, and repository-navigation sections are not included because they have not been drafted yet.

Evaluate the argument actually visible below as a fresh reader. Do not assume later sections will repair substantive problems you notice. At the same time, do not punish the first half merely for not containing conclusions or appendix material that naturally belongs later.

The sections below are reproduced from the committed manuscript drafts in manuscript order.

---

# 0. We used AI to write a report about using AI

Status: **prose pilot V0 — reader-facing draft, not final manuscript**

We used AI to research, critique, structure, test, and help write a report about competent AI-assisted work.

This is, on its face, a credibility problem.

If the report concludes that AI is useful, maybe the AI talked us into it. If the report concludes that AI is dangerous, maybe we spent months building an elaborate machine for confirming our own anxiety. If the prose sounds suspiciously clean, maybe the model wrote the argument we wanted and I became the carbon-based approval button.

There is no clever sentence that makes that circularity disappear.

So we did something less elegant.

We kept the receipts.

---

## The finished argument is not enough

Most reports show you the cleaned-up version.

The dead ends are gone. Weak sources disappear. The first framework gets renamed or quietly replaced. The reviewer comment that forced a major rewrite becomes a smooth paragraph with no scar tissue. The final claim looks as though it emerged naturally from the literature because nobody can see the three stronger versions that failed review.

That makes the report easier to read.

It also removes the part of the process I most wanted to inspect.

AI made this worse in an interesting way. Models can generate plausible synthesis very quickly. They can also generate plausible justification for a synthesis you already like. A human can feed the model a bad premise, three examples that support it, and a twelve-paragraph explanation of why it is obviously correct, then act surprised when the model produces an elegant argument in the same direction.

I have done versions of this.

The model is not the only hallucination source in the room.

If the project was going to make claims about verification, context, review, evidence, and human judgment, the process that produced those claims needed to remain attackable.

---

## The repository became the lab notebook

The repository behind this report keeps more than drafts.

It contains source records, atomic evidence extractions, claims, review receipts, decision records, experiments, failed experiments, research gaps, integrity checks, method-cost notes, and the original framework after we stopped believing it should organize the report.

The basic chain is simple:

```text
source -> evidence -> claim -> manuscript
```

The surrounding machinery is there because each arrow can fail.

A source can be misread.

An evidence record can overstate what the source measured.

Several evidence records can come from one paper and look more independent than they are.

A claim can quietly become broader than its support.

A reviewer can sound persuasive and still be wrong.

A later paper can change the synthesis without invalidating the historical record of how we got there.

And, occasionally, the project can build so much methodology that the methodology becomes its own bug farm.

We preserved that too.

---

## AI did a lot of the work

There is no useful version of this story where I pretend the model was a fancy spellchecker.

AI helped search and organize research. It extracted evidence. It proposed claims. It attacked those claims. It wrote code for experiments and integrity tooling. It drafted prose. It reviewed prose. It suggested frameworks, then helped explain why those frameworks should die.

Sometimes the same model family appeared on both sides of an argument.

That is not independent confirmation. It is one of the things the repository records explicitly.

The human role is not cleaner.

I chose questions, supplied context, accepted and rejected model suggestions, changed priorities, decided what counted as a serious objection, and repeatedly influenced the model before later asking another model to critique the result. I also liked some ideas more than others and therefore had incentives to preserve them.

The work is mixed enough that `AI wrote this` and `a human wrote this` are both bad descriptions.

The interesting object is the process that produced the artifact.

---

## We killed the framework instead of fixing the story

The project originally had a neat five-part framework:

> Choose -> Ground -> Collaborate -> Verify -> Compound

It was useful, memorable, and increasingly wrong as an organizing model.

We had written kill criteria in advance. When the evidence and later stress tests triggered them, we retired the framework rather than stretching the definitions until the diagram survived.

It is still in the repository.

Not because failed ideas deserve ceremonial respect. Because deleting it would make the final argument look more inevitable than it was.

The same principle applies throughout the project. Rejected claims, invalid experiments, model outputs that exhausted their token budget, awkward source-state designs, and review objections remain visible when they help explain what changed.

A polished narrative can still emerge later.

It just should not be allowed to rewrite its own history.

---

## The receipts do not prove the report is right

This distinction matters enough to put near the front.

A large repository can be an elaborate monument to being wrong.

Version control proves that bytes changed. A provenance record tells you where an assertion came from. A deterministic validator can tell you whether a reference exists or a schema matches. A blind reviewer can expose a problem the producer missed.

None of those facts makes the substantive conclusion true by itself.

Inspectability is a property of the process, not a certificate of correctness.

The wager is smaller:

> If the report is wrong, preserving the process should make more kinds of wrongness visible and easier to locate.

Maybe the source does not support the evidence record. Maybe several reviewers shared the same blind spot. Maybe the supposedly independent evidence came from one study. Maybe the framework shaped the search before the blind test ever happened. Maybe a recommendation is project engineering policy dressed up as empirical law.

The repository gives a skeptical reader somewhere to look.

That is all it can honestly promise.

---

## This is not a prompt guide

You will not find a magic incantation in the next chapter.

Prompt quality matters, but this project stopped treating the prompt as the main unit of competence once the work became larger than one exchange.

The questions that survived were messier.

Who should do which part of the work?

What information is actually controlling the decision?

What check can observe the failure we care about?

What outcome are we calling success?

What changed, and can we tell why?

Those questions led to a five-part framework, then killed it, then survived the funeral in different forms.

The rest of this report is the autopsy.

Some of the body is AI.

Some of it is human.

Most of the interesting damage happened in the interaction between the two.

---

# 1. The prompt is the wrong unit of analysis

Status: **prose pilot V0 — reader-facing draft, not final manuscript**

Prompting matters.

A vague instruction can produce vague work. Missing context can send a model in the wrong direction. A carefully structured request can make a task easier to perform and easier to inspect.

The problem begins when we use prompt quality as a proxy for work quality.

A prompt is usually one input to a much larger process. It can be excellent while the surrounding work is still wrong.

The model can follow the instruction perfectly and use stale evidence. It can produce a clean answer that nobody checks against the property that matters. It can improve a metric that turns out to be the wrong success metric. A second model can bless the result without adding much new failure coverage. The information you needed can already exist in the project and never make it into the synthesis.

At that point, asking `Was this a good prompt?` is like debugging a production outage by rating the quality of the ticket that started the work.

The prompt may matter. It is just no longer the whole object.

---

## A prompt is a unit of interaction

For small tasks, that can be enough.

If I ask a model to rewrite a paragraph, convert a date format, explain a function, or brainstorm ten names, the interaction may begin and end in one sitting. I can often judge the output directly. Most of the relevant state fits in front of me.

Building a provenance graph and an adversarial review harness for that would be deranged.

The problem changes when the work persists.

Now the model may be acting on decisions made yesterday, sources added last week, assumptions that have since changed, artifacts produced by earlier model calls, and review findings that only apply to one version of one claim.

The current prompt is still part of the system. It is no longer a complete description of the system.

This project eventually became an accidental demonstration of that difference. Research started as conversations and source collection. Then the work gained source records, evidence units, claims, decisions, experiments, review receipts, integrity checks, supersession questions, failed frameworks, and manuscript drafts.

No single prompt contains the project.

More importantly, no single prompt can tell you whether the project is currently using the right state.

---

## The failure can live outside the model response

Several of the claims in this report point to failures that prompt advice does not naturally capture.

Section 3 shows that the arrangement between human and AI is part of the intervention. A beautifully written prompt does not tell you whether direct assistance was the right configuration in the first place.

Section 4 shows that information can be available, retrieved, or retained without reliably controlling the decision. Better prompt wording does not automatically resolve stale memory or competing context.

Section 5 shows that adding another reviewer does not establish independent scrutiny, and checker type does not establish checker validity. `Ask another AI to verify it` is itself just another prompt unless the review is tied to a failure it can actually detect.

Section 6 shows that a real improvement can answer a narrower question than the one people later claim it answered. No prompt trick fixes a measurement problem that occurs after the output is generated.

These are different failures. They share one annoying feature: the final model response can look fine while the work around it is poorly controlled.

---

## The work becomes a state problem

Persistence changes what has to be managed.

A one-shot prompt has an obvious present tense. A long-running project accumulates history.

Some of that history should remain active. Some should be superseded. Some is evidence. Some is commentary. Some is a rejected idea that should stay visible without continuing to influence the current answer.

This distinction mattered enough in our own repository that a seemingly simple source `status` field eventually collapsed under scrutiny. `Reviewed`, `available`, `retained`, `current`, `redistributable`, and `authoritative for this decision` were not the same property. Trying to compress them into one lifecycle label created false clarity.

That source-state mess was a methodology problem we created for ourselves, not a general empirical finding about AI projects. It still taught us something useful about the scale of the work: once state persists, you need to know what kind of state you are looking at before you decide what it should do.

This is also why giant context windows do not magically reduce a long-running project to one prompt. Even if every artifact technically fits, Section 4 gives us reasons to care about position, distractors, noisy intermediate state, and stale conflicts.

`It fits` is a capacity statement.

`It is the right thing to use now` is a state judgment.

---

## The work becomes a provenance problem

When an answer changes, you eventually need to know why.

Was the source updated?

Did a reviewer catch a wording problem?

Did the claim narrow because the evidence was weaker than we thought?

Did a later experiment contradict the earlier framework?

Did the model simply produce a different answer on another run?

Without provenance, all of those changes can collapse into `the AI changed its mind`.

That is not very useful for debugging.

This project records source versions, evidence links, review conditions, experiment runs, decisions, and manuscript changes because we wanted to make those transitions inspectable. That architecture is a project choice, not something the literature uniquely derived for us.

The practical point is more general and less glamorous: if work is going to survive across sessions and revisions, the artifact needs enough history that a later reader can distinguish `new evidence` from `new wording` from `new model behavior`.

Otherwise revision becomes amnesia with timestamps.

---

## The work becomes a verification problem

AI can generate faster than a person can carefully inspect.

That sounds like a productivity advantage until the generated surface becomes larger than the available review surface.

Then the bottleneck moves.

The important question is no longer only whether the model can produce the artifact. It is whether the workflow has checks that can validly inspect the important parts of the artifact without pretending every check sees everything.

A test may settle a deterministic property. A primary-source comparison may settle an evidentiary question. A model critic may cheaply flag suspicious reasoning. A human may be needed where intent or ambiguity still matters.

None of those is a universal final verifier.

Section 5 handles that in detail. The connection here is that verification belongs to the work system, not merely to the wording of the producing prompt.

The prompt can request `be accurate` all day. Accuracy still needs an observable reference somewhere.

---

## The work becomes an outcome problem

The system can also succeed locally and fail at the level you actually care about.

A worker can finish faster without an organization measurably reorganizing its work. A student can perform better during assisted practice without showing better later unaided performance. A human can improve with AI while the combined human-AI system still fails to beat the stronger standalone actor.

Those are not prompt failures.

They are failures to define the object of success.

That matters because serious AI work often ends with a claim about something larger than the response itself: productivity, learning, quality, decision support, organizational performance, reliability.

Once the claim expands beyond `did the model answer this request?`, the evaluation has expanded too.

---

## The emerging thesis is about the environment around the work

After the framework failed and the claims survived, the project needed a way to describe what seemed to be common across these problems without pretending we had discovered another universal workflow.

The current working thesis is:

> **When AI-assisted work becomes too large, fast, or persistent for one human to casually hold, inspect, and remember, competence increasingly depends on the epistemic environment around the work.**

That sentence is **project synthesis**.

There is no single paper in the evidence ledger that measured `epistemic environment quality` and produced this law. The reviewed studies support pieces of the argument: configuration matters, information availability is not reliable use, verifier labels do not establish validity, and effects do not transfer uniformly across tasks, populations, designs, outcomes, or time horizons.

The repository supplies the rest of the synthesis by forcing us to deal with those problems at the same time.

By `epistemic environment`, I mean the conditions that determine what the work is allowed to treat as known, current, checked, relevant, and good enough to act on.

That includes things such as allocation, state, provenance, verification, challenge, revision, and measurement. The list is descriptive, not a new stage model. Different projects will need different amounts of each.

---

## There is no measured threshold where prompting stops working

The words `large`, `fast`, and `persistent` are intentionally qualitative here.

We have not measured a magic project size at which prompt engineering expires and epistemic engineering begins.

The useful distinction is operational.

If a task can be understood, checked, and safely discarded in one sitting, prompt-level techniques may be enough.

If the work persists across sessions, accumulates conflicting state, feeds downstream decisions, produces more output than one person can casually inspect, or needs to remain explainable after the model context is gone, the surrounding system starts doing more of the reliability work.

That does not mean every serious task needs this repository's machinery. Our own methodology has repeatedly demonstrated how easy it is to overbuild controls and then spend time fixing problems the controls created.

The amount of machinery should match the stakes and the failure surface.

---

## Judge the work, not the prompt

A prompt can be brilliant and sit inside a terrible process.

A mediocre prompt can sometimes sit inside a well-controlled process that catches its failures quickly.

So when the work matters, the better questions move outward:

What arrangement produced this?

What information actually controlled the decision?

What check established the important properties?

What changed since the previous version?

What outcome are we calling success?

What would make us revise the result?

Those questions are not a replacement framework. They are examples of what becomes visible when the object of analysis shifts from the message sent to the model to the work produced around it.

Prompting is still part of AI-assisted work.

It is just a very small place to stand if you are trying to see the whole thing.

---

# 2. The framework we wanted to be true

Status: **prose pilot V2 — reader-facing draft, not final manuscript**

At one point, this project had a very nice framework:

> **Choose -> Ground -> Collaborate -> Verify -> Compound**

It was memorable, easy to diagram, and built from concerns that still matter.

`Choose` asked whether AI should do the task at all, or whether the work belonged with a human, the model, or some mixture of delegation and interaction.

`Ground` focused on context, evidence, freshness, source quality, and what information the model was actually using.

`Collaborate` captured iterative human-AI work instead of one-shot prompting.

`Verify` made checking the output part of the workflow.

`Compound` tried to preserve useful state: decisions, memory, provenance, lessons, and intermediate work.

The framework was useful. It was also tidy enough that we needed a way to kill it before we became too attached to the diagram.

---

## We wrote the kill criteria before the autopsy

Early in the project, we wrote explicit conditions under which the five-verb model should be abandoned.

The point was practical: frameworks are very easy to save after the fact. A counterexample appears, the definition gets broader, and suddenly the framework explains everything again because its categories no longer have sharp jobs.

If `Collaborate` failed, we were not allowed to redefine collaboration as any situation where both a human and AI existed somewhere in the system. If `Compound` turned out to contain unrelated ideas, we were not allowed to keep the box because the word was convenient.

The framework was supposed to lose if a simpler representation explained the evidence just as well, if the evidence clustered around different boundaries, if the boxes stopped producing distinct operational decisions, or if the project's own experiments repeatedly contradicted the sequence.

That anti-loophole rule ended up doing real work.

---

## Collaboration stopped behaving like a stage

The allocation evidence was the first major problem.

Sometimes sustained human-AI interaction worked well. In other settings, selective automation or routing was competitive with routine direct assistance. Later meta-analytic evidence also showed that human+AI combinations could improve on humans alone without reliably beating whichever standalone actor was already stronger.

Once the configuration can legitimately be human-only, AI-only, routed, selectively automated, or deeply interactive depending on the task, `Collaborate` no longer looks like one universal stage in competent AI use.

The more useful question is:

> Who or what should do this part of the work, under what arrangement, and what result would make us change that arrangement?

Collaboration still matters. It just stopped earning a peer box of its own.

---

## Ground and Compound started leaking into each other

The next problem was state.

`Ground` was about giving the model the right information. `Compound` was about preserving useful information and lessons across time. That distinction looked cleaner on paper than it did inside a growing project.

A decision from three weeks ago can be durable project memory and current task context at the same time. A source can be correctly retained and still be stale. Relevant evidence can exist in the repository while the current workflow fails to use it.

Prompt context, retrieved evidence, durable memory, source provenance, freshness, supersession, and intermediate artifacts are not one thing. But the old Ground/Compound split was no longer helping us reason about the problem.

A better description was emerging:

> What information and state are conditioning the work now, and how do we detect when that state is missing, stale, conflicting, or wrong?

`Compound` also carried another concern: changing the workflow based on what happened after deployment. That is feedback and adaptation, not merely retained memory.

One box had started carrying two different jobs.

---

## Verification refused to stay at the end

The arrow caused its own trouble.

Putting `Verify` late in the sequence implies something like: do the work, then check it.

Real verification did not behave that way. A source may need checking before it enters context. A failed check may change task allocation. A deterministic test may settle one property before a model is involved. An AI reviewer may surface a useful objection without establishing that the objection is correct.

The evidence also made a second distinction unavoidable: having a verifier is not the same as having a valid verification process. A second model can share the first model's failure. A human can inspect the wrong property. A deterministic test can execute perfectly while specifying too little.

The useful question became:

> What failure are we trying to detect, and what does this particular check actually establish?

Verification survived. Its place in a five-step arrow did not.

---

## The arrow became harder to defend than the boxes

By this point, allocation could change after measurement, information/state mattered throughout the work, verification could happen almost anywhere, and deployment outcomes could change future configuration.

The system looked less like a sequence and more like work with feedback loops, changing state, checks, and revisions.

You can always rescue a sequential diagram by saying the arrows are only conceptual. That move has a cost. If the boxes overlap, the order is not really an order, and the categories need increasingly broad definitions to survive, the diagram may still be memorable while explaining less and less.

Our five verbs reached that point.

---

## The framework autopsy

After the first five supported claims were synthesized, we compared the five-part model with what those claims were actually saying. A separate blind critique saw the same frozen problem without seeing the producer's proposed replacement.

Both analyses identified the same broad structural pressures: collaboration no longer deserved peer-stage status, `Compound` mixed state with feedback, verification was cross-cutting, and the arrow-chain no longer matched the work.

Those were two model-mediated analyses inside one project. Separate runs gave us separate receipts, not magical epistemic independence.

The important result was simpler: the old framework triggered the kill criteria we had written before the autopsy.

So we retired it.

The underlying topics stayed. The five-box organizing model did not.

---

## We nearly replaced it immediately

Once the five verbs were dead, cleaner replacements were easy to invent.

One synthesis suggested something like Allocate / State / Evaluate / Adapt. A blind critic preferred a smaller Allocate / Condition / Evaluate compression with feedback nested elsewhere.

Either would have made the report easier to package. Neither had earned authority just because it was neater than what came before.

Choosing between them at that point would have been framework design by aesthetic vote.

So we left the replacement provisional and built a harder test.

---

## We hid the framework from the evidence

EXP-0009 asked whether our own categories had already shaped the research so strongly that later synthesis would merely rediscover them.

We built a framework-scrubbed version of the reviewed corpus. The blind clustering condition did not see the five verbs, our claim IDs, source slugs, project-written titles, tags, caveats, `our_use` notes, claim links, or review prose.

The model produced fifteen overlapping clusters and judged a compact ontology ambiguous. Several existing claim boundaries reappeared cleanly or partially; other clusters cut across them, and one coherent area around critical thinking, trust, and metacognition did not map neatly to a single canonical claim.

That clustering is not a periodic table of AI work. It came from one model examining a mixed corpus that included both workplace evidence and methodological infrastructure. Its value was narrower: the evidence did not collapse back into one obvious little staircase, and the run gave us no warrant to canonize another compact replacement.

That was enough for the decision we actually needed to make.

---

## The failed diagram was still useful

The original framework was not wasted work.

It gave the project something concrete enough to challenge. It generated hypotheses and boundaries. Because the categories were explicit, we could see where they stopped fitting instead of quietly rewriting our worldview and pretending nothing had changed.

The old framework remains in the repository for that reason. It documents the project's intellectual history and the fact that the current conclusions were not obvious from the start. It is a process record, not empirical evidence for the substantive claims in this report.

It also records a human problem that matters in AI-assisted work: the model is not the only participant with an incentive to preserve a good story. I liked the five verbs. They made the project easier to explain. Every new result therefore arrived with a tempting secondary question: can this still fit what I already built?

Sometimes the useful answer is no.

---

## What survived

The report still needs structure, but editorial structure and empirical ontology are different things.

For exposition, several recurring questions now organize the material: how work is configured between humans and AI, what information/state conditions the work, what a check can actually establish, and whether the outcome being measured is the one the decision really depends on.

Those are current, non-exhaustive organizing questions. They are not presented as universal stages, a mandatory sequence, or the final taxonomy of human-AI work.

That distinction only needs to be made once.

The five-verb framework did useful work. Then it failed the test we built for it, and we kept the failure instead of quietly repainting the diagram.

---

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

---

# 4. Having the information is not the same as using it

Status: **prose pilot V0 — reader-facing draft, not final manuscript**

One of the stranger failures in this project happened after we had already built a source ledger, evidence records, review states, and a fairly obsessive trail of receipts.

A later framework-blind discovery run surfaced a useful paper by Cui and colleagues on generative AI and software developers.

We checked the repository.

The paper was already there.

It had a source record. We had found it earlier. We had simply never turned it into reviewed evidence.

Nothing was missing in the ordinary sense. The information existed inside the project and still failed to affect the synthesis when it mattered.

That is only a project anecdote, not external proof of a general law. It was useful because it made a distinction painfully concrete:

> **Available is not the same as used.**

The same distinction appears in several external benchmarks, although under different experimental objects: long prompt context, controlled distractors, agentic workflows, and persistent memory.

Those are not one thing. The common failure is narrower. A system can possess relevant information and still fail to let the relevant, current information control the decision.

---

## A large context window does not guarantee attention to everything inside it

The easiest version of the problem is context capacity.

Modern models can accept very large inputs, which makes a tempting mental shortcut possible:

> If it fits in the context window, the model can use it.

A long-context study by Liu and colleagues showed why those statements should stay separate.

Across multi-document question answering and key-value retrieval experiments, model performance often changed depending on where the relevant information appeared. Information near the beginning or end of a long context was often used more effectively than the same information placed in the middle. In one open-domain retrieval case, adding substantially more retrieved documents produced only marginal gains after performance had already saturated.

The evaluated models included older generations such as GPT-3.5-Turbo and Claude 1.3, so the exact positional pattern should not be projected unchanged onto current frontier systems.

The durable point is simpler: **capacity is not evidence of uniform use**.

A context window tells you how much material can be supplied. It does not certify that every relevant fact inside that material will receive equal weight or survive competition with everything around it.

That matters because `just put more context in` is often presented as the end of context engineering.

It is really the beginning of an information-selection problem.

---

## Irrelevant information can be worse than dead weight

Extra context does not merely consume tokens.

NoisyBench tested modern reasoning systems across eleven datasets using several kinds of controlled contextual noise: random documents, irrelevant chat history, and hard-negative distractors that were plausible enough to pull reasoning in the wrong direction.

The authors reported substantial degradation, with drops reaching as high as 80% in evaluated conditions.

That number is benchmark-specific and version-sensitive. Constructed distractors are also not the same thing as the weird sediment that accumulates in a real workplace project.

Still, the result kills another easy assumption:

> Irrelevant context is not always harmless context.

Plausible noise can compete with the useful information and misdirect the reasoning process.

The engineering consequence is not `use less context` as a universal rule. More context can be valuable when it adds relevant information the system can use. The safer conclusion is that **context composition matters**, and token capacity does not remove the need to decide what belongs in the working state.

---

## Agentic scaffolding does not automatically clean up the mess

NoisyBench also tested agentic workflows.

Several of the tool-using or scaffolded workflows that improved performance under clean conditions performed worse than their underlying reasoning-model baselines when the context became noisy.

That observation is important because `agent` can sound like a cure for model weakness. Give the model tools, decomposition, intermediate steps, and retrieval, and surely the extra structure will help it sort good information from bad.

Sometimes it does.

In the represented noisy conditions, several workflows degraded instead.

The paper discusses mechanisms such as error propagation, overtrust, and contaminated routing, but our claim does not pretend one of those mechanisms was experimentally isolated as the universal cause. The direct result is the performance degradation under noisy conditions.

Also, the noisy-context and agentic findings come from the same NoisyBench source. They are two useful observations, not two independent replications.

The practical warning is enough:

> Adding workflow machinery does not guarantee that bad state gets corrected before it spreads through the workflow.

That makes intermediate state worth inspecting on its own terms.

---

## Retrieval is not resolution

Persistent memory creates a different failure mode.

A system can retrieve the new information and still behave as though the old information is true.

The STALE benchmark evaluated long-term-memory systems on 400 expert-validated conflict scenarios and 1,200 queries. Later observations implicitly invalidated earlier memories, and downstream questions tested whether the system could resist stale premises and adapt to the newer state.

The paper reports a persistent gap between finding the updated evidence and acting on it. Evaluated systems often accepted outdated premises embedded in later queries even when newer evidence had been retrieved. The best evaluated model reached 55.2% overall accuracy on the benchmark.

That is a benchmark result, not a production failure rate for ChatGPT Projects, Git repositories, company knowledge bases, or whatever memory system someone deploys next year.

It establishes a narrower point with ugly practical consequences:

> **Retrieving an update does not guarantee that the update wins.**

If old and new state coexist, the system may still need some way to determine which one should control the answer.

That problem is different from long-context position sensitivity and different from noisy distractors. It is about state conflict and supersession.

---

## Availability, retrieval, retention, and resolution are different jobs

A lot of AI systems blur these together because they can all look like `the model had the information`.

They answer different questions.

**Availability:** does the system have access to the information at all?

**Retrieval:** did the relevant item get surfaced for this task?

**Retention:** is the information preserved across time rather than disappearing with the session?

**Resolution:** when multiple pieces of state conflict, which one actually controls the decision?

A system can succeed at the first three and still fail at the fourth.

Our own Cui miss was even more basic. The source was retained and discoverable in the repository, but it had not been converted into reviewed evidence and therefore did not participate in the synthesis path we were using.

Again, that project miss does not prove the external claim. It shows why the external distinction matters inside real work: storage is not workflow participation.

This is why I no longer find `we put everything in the knowledge base` especially reassuring by itself.

The next question is what the system does with that knowledge when facts compete, change, or become irrelevant.

---

## Long-running work turns state into a first-class problem

Short prompts hide a lot of this.

If a task begins and ends inside one small exchange, the current input is usually obvious. As work becomes persistent, more kinds of state appear:

- source material;
- earlier conclusions;
- rejected ideas;
- decisions that have been superseded;
- model-generated intermediate artifacts;
- human corrections;
- retrieved external evidence;
- assumptions that were once true and are not true anymore.

The external studies reviewed for CLM-0003 do **not** directly study a months-long research repository like this one. That transfer would be too strong.

The repo's own experience supplies the project-level examples, while the external evidence gives us narrower failure modes that make those examples less surprising.

Once the work persists, `memory` stops meaning `remember more stuff`.

It starts raising questions about currentness, conflict, provenance, and which state is authorized to control later decisions.

---

## Provenance helps with a different question

Provenance does not make an answer true.

What it can do is tell you what object, version, source, decision, or review state a later conclusion depended on.

That matters when the problem is stale state.

If a claim was synthesized from source version A and version B later changes the relevant fact, provenance gives you a path for asking what needs to be revisited. If two decisions conflict, a supersession relationship can tell the workflow that the older one remains part of the historical record without remaining authoritative for current work.

Those are project engineering choices. The context and memory studies above did not collectively validate our exact source ledger, decision records, invalidation rules, or provenance architecture.

The evidence supports the failure modes more directly than the remedies.

Our implementation choices are attempts to make those failures inspectable and correctable.

That distinction matters because it keeps `we built provenance` from becoming another magical phrase like `we added a reviewer`.

---

## The useful question is which state actually controls the decision

When a model gives a wrong answer, asking whether the correct information existed somewhere is often too weak.

A better debugging sequence is:

- Was the relevant information available?
- Was it retrieved or placed in the working context?
- What other information competed with it?
- Was there newer state that should have superseded something older?
- Which version or premise actually controlled the resulting decision?

That is not one experimentally validated context-management recipe. It is a way to separate failure types before choosing a remedy.

Maybe the fix is better retrieval. Maybe it is less noisy context. Maybe the answer needs explicit state invalidation. Maybe the information was present and the model simply reasoned badly anyway.

Those are different problems and should remain different problems.

The chapter's core claim is therefore deliberately modest:

> **Information being available, retained, or retrieved is not equivalent to reliable use of the relevant and current information.**

For long-running AI-assisted work, `Can the model see it?` is only the first question.

The nastier one is:

> **Which state is actually controlling this decision, and can we tell when that state is stale?**

---

# 5. Verification is not a magic second opinion

Status: **prose pilot V2 — reader-facing draft, not final manuscript**

There is a comforting ritual in AI-assisted work:

1. ask the AI to do something;
2. ask another AI to check it;
3. feel better.

Sometimes the second pass is useful. The extra confidence is only justified if the check actually covers a failure that matters.

A fresh chat window creates procedural separation. A different model creates a different configuration. A human creates a different kind of reviewer. A test creates an executable check.

Those labels tell you what the checker is. They do not tell you what the checker can establish.

---

## Another reviewer is not automatically another line of defense

A second model may catch a contradiction, bring stronger domain knowledge, see evidence the producer never saw, or respond differently under an adversarial prompt. It may also reproduce the same mistake.

A separate call gives you another observation. It does not, by itself, establish independent scrutiny.

The reviewed evidence gives us several reasons to keep those ideas separate. Self-review can inherit bias toward a model's own output. Critique ability is not identical to generation ability. More debating agents do not automatically beat strong simpler baselines. Reviewer effectiveness can vary by failure type, and individual LLM-judge calls can be unstable.

There is positive counter-pressure too. Adversarial review can help when critics expose useful evidence or perspectives. Repeated sampling can add value even without formal independence. Calibrated automated reviewers can be useful when they are allowed to abstain rather than forcing every case into a verdict.

The useful measurement target is therefore not reviewer count, model count, provider count, or session count. It is marginal coverage:

> What new errors did this reviewer catch, what did both reviewers miss, and what false positives did the extra review add?

That is a much harder question than `how many agents checked it?`, but it is also the one that matters.

This project now treats its own blind and informed model reviews that way. Separate runs create separate provenance. They do not become independent empirical confirmations simply because they happened in different windows.

---

## Deterministic checks are excellent, and still bounded

If model reviewers are fallible, executable checks are attractive for good reasons. They can be cheap, repeatable, scalable, and indifferent to persuasive prose.

A schema validator does not care how confident the model sounds. A checksum does not get talked into accepting a different file. A unit test can rerun the same property all day without getting bored.

The limit is the oracle.

One study in the reviewed evidence examined erroneous software patches that passed the original SWE-Bench tests. The tests executed correctly. The problem was that the test suite did not specify the issue completely enough to reject all bad patches.

So a test pass establishes what that test actually checked. It does not automatically certify every property implied by the human requirement.

That is not a criticism of deterministic verification. It is a reason to ask whether the oracle can observe the failure you care about.

---

## Human review has the same basic constraint

Human judgment is often exactly what a workflow needs, especially when requirements are ambiguous, architecture matters, evidence is incomplete, or a failure is expensive enough to justify more attention.

But `human` is still a verifier type, not a certificate of validity.

A person can misunderstand the requirement, skim, anchor on the model's framing, check the wrong property, or assume an executable test established more than it really did.

The practical question is the same as before: what is the human being asked to determine, and what information would let them determine it?

Human attention is valuable where judgment is actually doing work. It should not be used as a ritual final stamp simply because every cheaper checker feels less authoritative.

The human can be the original hallucination source. I have found this to be an inconvenient but durable design constraint.

---

## Start with the property, not the checker

A better verification question is:

> **What are we trying to establish, and what can this check actually observe?**

If the failure is malformed JSON, use a parser or schema validator.

If the failure is a broken code path with a well-specified expected behavior, use an executable test.

If the failure is that a research claim misrepresents a paper, compare the claim with the primary evidence.

If the failure is a subtle architectural problem not captured by existing invariants, use targeted judgment from something capable of reasoning about the architecture.

If the reviewer is uncertain, uncertainty can become a routing signal rather than being converted into a confident PASS.

The checker comes after the failure definition.

---

## A strong reviewer can still be the wrong reviewer

One study in the reviewed corpus found that cross-model auditor effectiveness varied with the failure category being tested. A selector calibrated to known bias types beat the strongest fixed auditor in that setting.

That result does not give us a universal reviewer router. It gives us something more modest: reviewer quality can depend on the thing being checked.

The same principle applies across tests, models, and humans. A verifier may be objective but incomplete, capable but failure-specific, stable but wrong, or useful only when allowed to abstain.

This is the empirical core of the chapter:

> **Verifier type alone does not determine verifier validity.**

---

## Stability is not correctness

Repeated judge calls can be useful when variance is the problem. More agreement can tell you that a judge is becoming more stable.

It still does not establish that the judgment is correct.

One reviewed study separates judge stability from factual correctness. That distinction is easy to lose because agreement feels like evidence of truth. It is evidence about consistency.

The same family of mistake appears elsewhere in verification:

- another call is not automatically independent scrutiny;
- a test pass is not complete specification;
- a human signature is not infallibility;
- repeated agreement is not correctness.

Each measure can be useful. Trouble starts when it is allowed to impersonate a stronger one.

---

## Let uncertainty survive the check

Verification systems often prefer PASS or FAIL because those outputs are convenient for automation.

One reviewed evaluation approach instead calibrated LLM judges so they could handle cases they were sufficiently confident about and abstain or escalate uncertain preference judgments while maintaining a target human-agreement risk in that setting.

That mechanism is not a universal recipe for every domain. It does show that a verifier does not have to pretend every case is equally decidable.

`I don't know` can be an operational result.

The next step might be primary-evidence comparison, a stronger automated check, repeated evaluation, an adversarial reviewer, a human, or holding the claim until better evidence exists. The right route depends on the property and the cost of getting it wrong.

---

## Verification and evaluation are different jobs

This distinction becomes important in the next chapter.

**Verification** asks whether an artifact, claim, decision, or output satisfies some property or reference: does the JSON parse, does the code meet the test, does the claim match the source, does the reviewer find a specific failure?

**Outcome evaluation** asks whether the deployed arrangement produced the result the decision actually cares about: faster work, better quality, durable capability, fewer escaped errors, organization-level change, or something else.

A workflow can pass every production check and still be ineffective in deployment. A deployment can improve one outcome while leaving another unchanged.

Keeping those jobs separate prevents `verified` from becoming a synonym for `effective`.

---

## Verification is routing, not a staircase

The project uses this as an operating rule:

> **Verification is routing, not a staircase.**

The evidence supports a narrower proposition: checker category alone does not determine checker validity. The broader routing architecture is an engineering choice informed by that evidence.

In practice, the project tries to define the property first, use the cheapest valid check that can observe it, compare against primary evidence when the property is evidentiary, use model critics as fallible detectors, escalate unresolved uncertainty, and spend human judgment where ambiguity still matters.

That is an implementation policy, not a literature-proven universal sequence. If a simpler valid oracle exists, use it. If the policy creates more review theater than useful error detection, change it.

---

## What an extra reviewer should have to earn

Before adding another review pass, ask what new coverage you expect to buy.

A useful extra reviewer may contribute different evidence, different failure sensitivity, different domain capability, a more adversarial framing, or useful repetition when variance itself is the problem.

Then measure the marginal value where the stakes justify it:

- new errors found;
- shared misses;
- false positives added;
- human adjudication created;
- cost relative to the catch.

That is less impressive than a diagram full of agents. It is also the difference between a review process and a reviewer collection.

Second opinions still matter. This project has used them repeatedly to catch wording problems, scope errors, hidden assumptions, and methodology bugs.

Their usefulness does not come from the magic property of `more review`.

The job of verification is to reduce uncertainty about the property that matters. Start there.

---

# 6. Success can answer the wrong question

Status: **prose pilot V2 — reader-facing draft, not final manuscript**

There is a simple way to make an AI project look successful: choose a metric the system improves, measure it while the assistance is present, and stop there.

The metric may be perfectly legitimate. The slippage happens afterward.

`Faster with AI` becomes `more productive`.

`Better while assisted` becomes `learned more`.

`Better individual output` becomes `better for the organization`.

The measurement did not necessarily fail. The claim grew larger than the measurement.

Two recurring mistakes matter especially in the evidence reviewed here:

- performance **while assistance is present** is not the same outcome as performance **after the assistance is removed**;
- improvement at the **individual or local level** does not automatically establish improvement at the **collective or organizational level**.

Both mistakes are obvious when stated plainly. A favorable percentage can make them much harder to notice.

---

## Better with the tool is not the same as better after the tool is gone

A randomized high-school mathematics experiment by Bastani and colleagues gives us one of the clearest examples.

During AI-assisted practice, students using an unrestricted GPT-based system performed substantially better than students without the AI. Students using a teacher-designed, guardrailed GPT tutor performed even better during assisted practice.

If the evaluation had ended there, `generative AI improves student math performance` would have described the assisted-practice result reasonably well.

Then the AI was removed.

On the later unassisted exam, students from the unrestricted-GPT condition performed significantly worse than control.

That finding is narrow but important. It does not establish a general deskilling law or show that AI makes students worse at mathematics. It establishes that the large assisted-practice gain did not tell us what those students would do later without the system.

The guardrailed tutor adds another useful boundary. It preserved large assisted-practice gains and avoided the same later penalty, but it also did not produce a positive unassisted-exam effect over control.

Assisted performance and later unaided capability therefore need separate measurement when both matter.

There is counter-pressure in the reviewed evidence. In a customer-support deployment studied by Brynjolfsson and colleagues, previously exposed workers remained above their pre-AI productivity baseline during periods when the assistant stopped supplying suggestions. The authors treated that pattern as suggestive evidence that workers had learned reusable behavior from the system.

The designs are not directly comparable. One is a randomized education experiment with a later unassisted exam; the other is a workplace rollout with outage behavior. Together they make the measurement rule more useful, not less:

> **If later unaided capability matters, measure it directly.**

Do not infer it from assisted performance alone.

---

## A local win is not a roll-up

The second problem is about level of analysis.

Suppose an individual worker saves time or produces a better artifact. That can be a meaningful success.

The broader claim requires broader evidence.

Doshi and Hauser give us a clean example because two outcomes moved differently in the same experiment. Writers who received GPT-4-generated story ideas produced stories that evaluators rated more highly. At the same time, the AI-assisted stories became more similar to one another than the human-only stories.

The similarity result is not a verdict on culture, artistic welfare, or long-run creativity. It shows that an individual-quality measure and a distribution-level diversity measure can move differently.

If the decision concerns the quality of one writer's output, individual ratings matter. If the decision concerns diversity across a pool of outputs, measure the pool.

A Microsoft 365 Copilot field experiment gives us a messier version of the same warning. Users spent roughly two fewer hours per week on email during the latter part of the experiment and reduced work outside normal hours. Those are real local benefits. The researchers did not detect a broad change in measured task quantity or composition over the study horizon.

Email time, task quantity, and task composition are different outcomes, and the telemetry captured only part of what an organization might care about. The result matters because it shows how quickly a local time-saving number can be asked to support a much broader organizational-productivity story.

A favorable local result can contribute to that broader case. It does not complete it.

---

## `AI productivity` is usually underspecified

The phrase `AI improves productivity` hides several choices.

Across the reviewed studies, researchers measured completion time, throughput, evaluator-rated quality, correctness, diagnostic quality, tasks completed, assisted-practice performance, later unassisted performance, empathy, time spent on email, work outside normal hours, cross-output similarity, and performance under different allocation policies.

Those measures are not interchangeable.

A system can improve one while leaving another unchanged. It can help now and fail to transfer later. It can improve an individual's output while changing a group-level property in another direction.

So a sentence such as `AI increased productivity by 30%` is incomplete until the reader knows 30% of what, for whom, under which intervention, against which comparator, over what horizon, and at what level of analysis.

Section 3 made the same point on the input side: `used AI` is too coarse when highlighting, generation, routing, feedback, tutoring, and automation are materially different interventions. This chapter owns the output side of that distinction. Once the intervention is named, the success claim still has to name what changed.

---

## Population is part of the claim

Results also vary across populations.

Several reviewed studies found larger gains among lower-experience, lower-baseline, or self-identified-difficulty groups in their own settings. Another entrepreneurship experiment showed the opposite directional pattern: lower-baseline entrepreneurs did worse while higher-baseline entrepreneurs improved.

That does not give us a universal rule about novices or experts. The underlying labels are not even interchangeable. Experience, baseline performance, skill, and self-identified difficulty measure different things.

The practical consequence is narrower: a result for one population should remain a result for that population until transport to another group has evidence behind it.

---

## Verification is not outcome evaluation

The previous chapter asked a different question:

> Does this artifact, claim, output, or decision satisfy the property we intended to check?

This chapter asks:

> Did the deployed arrangement produce the outcome the decision actually cares about?

A workflow can pass every production check and still fail to improve the relevant outcome. A deployment can improve the outcome while containing poorly verified artifacts. `Verified` and `effective` are different claims.

That distinction matters because the measurement systems are different. Verification can often use schemas, tests, source comparison, targeted review, or other property-specific checks. Outcome evaluation may require baselines, comparison groups, repeated observation, later follow-up, or measurement at a broader level of analysis.

The exact design depends on the stakes and setting. The conceptual boundary does not.

---

## Write the success claim before choosing the flattering metric

Start with the decision question.

If the question is `Does this make people faster while the tool is available?`, measure that.

If the question is `Does this build capability people retain without the tool?`, include a later unaided measure.

If the question is organizational, decide what organization-level outcome would actually count before a local proxy becomes the de facto answer.

A useful success claim names at least these pieces:

**Outcome.** Speed, quality, correctness, later capability, diversity, and organization-level effects are different claims.

**Population.** Expert radiologists, high-school students, microentrepreneurs, developers, and short-form professional writers are bounded groups before they become `knowledge workers` in the abstract.

**Intervention.** The exact configuration and assistance design belong in the claim. Section 3 handles that design problem in detail.

**Comparator.** Human alone, AI alone, the prior workflow, no tool, or another AI-assisted design can answer different questions.

**Level.** Individual, team, pool, organization, or some other unit relevant to the decision.

**Horizon.** During the task, immediately after, after the tool is removed, or months later may produce different answers.

These are not six stages of an evaluation framework. They are the nouns a success statement needs if you want someone else to know what the result applies to.

---

## A bounded claim is less exciting and more useful

Compare these two statements:

> **Mushy:** `AI increased productivity.`

> **Bounded:** `For this group, using this assistance design reduced time spent on this task over this measurement period compared with the prior workflow. We did not measure later unaided capability or organization-level output.`

The second sentence is harder to turn into a universal headline. That is the feature.

Scope discipline applies to negative results too. `AI made this metric worse` does not become `AI harms workers`, `AI harms learning`, or `AI harms organizations` without the same work on outcome, population, intervention, comparator, level, and horizon.

The amount of measurement should match the stakes. Nobody needs a forty-seven-cell evaluation matrix for every chatbot-assisted email. Expensive deployments, job redesigns, ROI claims, and assertions about human capability deserve more than `the dashboard moved while the tool was on`.

The deeper pattern is anti-slippage, not anti-AI.

A deployment can produce a genuine improvement and still be misunderstood. The useful question remains:

> Better at what, exactly?

---

# 7. What survived the autopsy

Status: **prose pilot V0 — reader-facing synthesis, not final manuscript**

By this point the report has killed a framework, complicated the phrase `human + AI`, made context windows less comforting, demoted the second opinion from magic, and spent an entire chapter asking what the word `success` is hiding.

A practitioner is allowed to want something useful at the end of that.

The uncomfortable part is that the evidence did not hand us a clean replacement diagram.

What survived is closer to a set of questions I now ask when AI-assisted work gets complicated enough that a good prompt is no longer the main reliability mechanism.

They are not exhaustive. They do not have a required order. A two-minute chatbot task may need none of them beyond ordinary judgment. A long-running research, coding, analysis, or decision workflow may need all of them in different forms.

The point is to make important assumptions visible before they quietly turn into the result.

---

## What arrangement are we actually testing?

Start by describing what `human + AI` means in the workflow in front of you.

Who drafts? Who decides? What gets automated? What gets routed? What information does the human see? What does the model see? Does the human approve AI output, critique it, supply private information, or only handle uncertain cases?

This sounds like implementation detail until two configurations with the same model produce different outcomes.

The evidence gives us several versions of that problem. Direct assistance worked very well in some bounded professional tasks. In other settings, selective automation or conditional routing matched or beat more interactive arrangements. Across the Vaccaro meta-analysis, human+AI combinations improved humans on average without reliably outperforming the stronger standalone actor.

So do not compare `AI` with `no AI` if the real intervention is more specific.

Write down the arrangement.

Then name at least one plausible alternative when the stakes justify comparison.

The practical value is not that every project must run an allocation experiment. It is that a result from one arrangement should remain a result about that arrangement until you have evidence for something broader.

---

## What information is actually controlling the work?

A system can have the right information and still use the wrong state.

Section 4 showed several ways this happens: relevant information can be used unevenly inside long context, plausible distractors can degrade reasoning, agentic workflows can struggle under noisy conditions, and memory systems can retrieve newer evidence while still accepting stale premises.

The repository produced its own stupidly perfect example when EXP-0009 surfaced a paper that was already in the source ledger but had never progressed into reviewed evidence.

So `the model had access to it` is a weak debugging statement.

For persistent work, ask what should be current and what should be historical. If two sources or decisions conflict, can the workflow tell which one has authority for the present task? If a conclusion changes, can you trace what changed underneath it?

You do not need our exact source ledger to care about those questions.

A spreadsheet with a current-version column may be enough. A codebase may already have version control and tests. A research workflow may need explicit source versions and claim provenance. The machinery should fit the failure surface.

The important thing is knowing whether state is merely present or actually in control.

---

## What does each check really establish?

Adding checks feels like safety because it creates visible activity.

A second model reviews the draft. Tests go green. A human signs off. The workflow now has three layers of reassurance.

That description says almost nothing about failure coverage.

A useful check needs an observable target.

If the risk is malformed output, use a parser or schema.

If the risk is a broken behavior with a known oracle, use an executable test.

If the risk is a research claim drifting away from its source, compare the claim with the source.

If the risk is an architectural assumption nobody encoded in a test, use judgment capable of inspecting that assumption.

AI reviewers are useful here as cheap detectors, especially when they bring different evidence, framing, or failure sensitivity. They are still detectors. Reviewer count and model count do not tell you how much new coverage you gained.

This is why the question is about what the check establishes rather than which verifier category sounds most authoritative.

---

## What outcome are we calling success?

The easiest AI win to oversell is a real one.

A worker becomes faster. A student performs better while assisted. A writer produces higher-rated output. An employee spends less time in email.

Those results can matter a great deal.

They also have boundaries.

If you care about later unaided capability, measure later unaided capability.

If you care about organization-level change, measure something at the organization level rather than promoting a local time saving into transformation by grammar.

If you care about the best-performing system, compare against plausible alternative configurations rather than only against the unaided human.

And if you say `productivity`, specify the outcome hiding inside the word.

A useful success statement usually makes the population, intervention, comparator, outcome, level, and time horizon visible enough that someone else can tell what the result applies to.

That discipline works in both directions. Negative AI results need the same boundaries. A bad metric does not become a theory of harm any more easily than a good metric becomes a theory of transformation.

---

## What would make us change the local result?

This may be the most important question because it keeps `it depends` from becoming an excuse.

The evidence in this report is full of conditionality. Task matters. Population matters. Assistance design matters. Outcome matters. Time horizon matters.

A lazy version of that conclusion is:

> everything depends on context, therefore nobody can say anything.

That is useless.

A better use of conditionality is to make the local claim falsifiable.

If you deploy one configuration because it is faster, what result would make you switch?

If a model reviewer is supposed to catch unsupported claims, how many useful catches does it add, and how much adjudication noise does it create?

If a memory system is supposed to preserve current state, what kind of stale-state failure tells you the process needs revision?

If the workflow saves time but produces more defects later, which outcome wins?

A local result becomes more useful when it carries its own revision conditions.

---

## A small worked example

Take a hypothetical research-summary workflow. This is an illustration, not evidence that the workflow below is best.

Suppose the initial plan is:

> Give an AI a folder of approved sources, ask it to write a summary, then have a human approve the final draft.

That is already more specific than `use AI for research`, but the surviving questions expose several hidden choices.

**Arrangement.** The AI is doing synthesis and the human is doing final approval. An alternative might have the AI extract source-bound evidence first and leave synthesis to the human, or route only disputed sections to a reviewer.

**State.** Which source versions are current? If a paper was replaced or a requirement changed, does the workflow know which version should control the answer? Can the final paragraph be traced to the material it used?

**Verification.** Human approval is a role, not an oracle. Maybe citation existence can be checked automatically, factual support requires source comparison, and ambiguous synthesis still needs human judgment. Another model review is useful only if it adds coverage worth its cost.

**Outcome.** If the goal is faster summaries, measure turnaround time. If the goal is fewer unsupported claims, measure that separately. If the organization cares about whether analysts retain domain understanding, a speed metric while AI is present will not answer the question.

**Revision.** Decide in advance what would make the workflow change. Perhaps unsupported-claim escapes exceed an acceptable rate. Perhaps review time erases the drafting savings. Perhaps a simpler configuration performs just as well.

Nothing in that example requires our repository's exact machinery.

The value comes from making the hidden assumptions testable.

---

## Use as much machinery as the problem earns

This project is an unusually bad advertisement for maximal process because we kept discovering new ways to create work for ourselves.

Provenance helped. Atomic evidence helped. Blind reviews helped. Deterministic integrity checks helped.

We also built source-state machinery that became overcomplicated, created historical-audit bugs because our own tests confused frozen and live state, and spent time validating controls that would be ridiculous for a disposable task.

That history matters because the practitioner advice can otherwise slide toward `serious AI work requires an elaborate research operating system`.

It does not.

The machinery earns its keep when it resolves a failure expensive enough to care about.

If a valid cheap check settles the property, use the cheap check.

If the task is low-stakes and disposable, let it be disposable.

If direct assistance works well and the relevant outcome is clear, you do not need to route around it just to demonstrate methodological sophistication.

Process should buy error control, inspectability, or revisability. Otherwise it is paperwork with excellent branding.

---

## What survived is a discipline of explicitness

The original framework promised a memorable sequence.

The surviving material offers something less tidy: make the arrangement explicit, make relevant state inspectable, make checks accountable to the failures they can observe, make success claims bounded, and make local conclusions revisable.

That sentence is practitioner synthesis built from the seven supported claims. It is not a new empirical claim that these concerns are exhaustive or sufficient.

I am comfortable leaving it there for now.

The project became more useful when it stopped trying to make the evidence fit a diagram.

The practical replacement for the diagram is not another diagram.

It is knowing what you need to make explicit before the work becomes too complicated to remember why you trusted it in the first place.
