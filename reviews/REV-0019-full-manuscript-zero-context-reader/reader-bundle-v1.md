# REV-0019 full-manuscript reader bundle

This packet contains the complete current reader-facing draft (Sections 0 through 10) of a practitioner report about AI-assisted knowledge work.

Evaluate the manuscript actually visible below as a fresh reader. Do not assume hidden appendices, claim ledgers, repository history, producer notes, or later chapters will repair problems. The manuscript may point to repository receipts, but those receipts are not included in this zero-context reading condition.

The sections below are reproduced from the committed manuscript drafts in manuscript order.

---

# 0. We used AI to write a report about using AI

Status: **prose pilot V1 — reader-facing draft, not final manuscript**

We used AI to research, critique, structure, test, and help write a report about competent AI-assisted work.

That is an obvious credibility problem.

If the report concludes that AI is useful, maybe the models talked us into it. If it concludes that AI is dangerous, maybe I spent months building an elaborate machine for confirming my own anxiety. If the prose sounds suspiciously clean, maybe a model wrote the argument I wanted and I became the carbon-based approval button.

There is no clever sentence that makes the circularity disappear. So the project kept enough of its working history to let a skeptical reader inspect how the conclusions changed.

A quick pronoun note before this gets confusing: **I** means the human author. **We** means the mixed project process when my decisions and model work are too entangled for either `the human did it` or `the AI did it` to be an accurate description.

## The finished argument is not enough

Most reports show the cleaned-up version. Dead ends vanish. Weak sources disappear. A framework gets renamed or quietly replaced. A reviewer comment that forced a major rewrite becomes a smooth paragraph with no scar tissue.

AI makes that cleanup unusually easy. A model can generate plausible synthesis quickly, including plausible justification for a synthesis I already like. Feed it a bad premise, three supportive examples, and enough confident context, and it may return a very elegant version of the mistake.

I have done versions of this. The model is not the only hallucination source in the room.

So the repository behind this report keeps a simple evidence chain visible:

```text
source -> evidence -> claim -> manuscript
```

It also keeps enough decisions, reviews, experiments, corrections, and failed ideas to explain why those links changed. The original five-part framework is still there even though the report no longer uses it as the organizing model. Later sections explain why it died; the important point here is that we did not delete the body after the autopsy.

## AI did real work here

There is no useful version of this story where I pretend the model was a fancy spellchecker.

AI helped search and organize research, extract evidence, propose and attack claims, write experiment and integrity tooling, draft prose, and review prose. Sometimes the same model family appeared on both sides of an argument. Those are separate observations, not magically independent confirmation.

My role was just as capable of contaminating the result. I chose the questions, supplied context, accepted and rejected suggestions, changed priorities, decided which objections mattered, and had preferences about which ideas I wanted to survive.

That mixed authorship is part of the reason the process matters. The interesting failure is often not `the model was wrong` or `the human was wrong`. It is that a human premise, model capability, accumulated state, and review process combined into something persuasive enough to keep moving.

## Receipts are not proof

A large repository can be an elaborate monument to being wrong.

Version control proves that bytes changed. Provenance tells you where an assertion came from. A validator can tell you whether a reference exists or a schema matches. A reviewer can expose a problem the producer missed. None of those facts makes the substantive conclusion true by itself.

Inspectability is a property of the process, not a certificate of correctness.

The wager is smaller: if the report is wrong, preserving the process should make more kinds of wrongness easier to locate. A reader can ask whether a source supports an evidence record, whether several apparently separate findings came from one study, whether a model review added genuinely different scrutiny, whether a recommendation is project policy dressed up as empirical law, or whether an appealing framework shaped what we searched for in the first place.

The repository gives those questions somewhere to land.

## Who this report is for

The main object here is **persistent or consequential AI-assisted knowledge work**: research, analysis, coding, writing, decision support, and other work that survives across sessions, accumulates state, feeds downstream decisions, or produces enough output that one person can no longer casually hold and inspect the whole thing.

A two-minute chatbot task usually does not need a provenance ledger, a blind review harness, or an epistemology seminar. Sometimes a decent prompt and ordinary judgment are enough.

The interesting problems begin when the work outlives the interaction that produced it.

That is why the next section moves outward from prompt craft toward the system around the prompt: what is doing the work, what information is controlling it, what can actually check it, and what outcome counts as success.

This is not a prompt guide. It is a report about what starts to matter after the prompt stops being a complete description of the work.

---

# 1. The prompt is too small a unit for persistent work

Status: **prose pilot V1 — reader-facing draft, not final manuscript**

Prompting matters.

A vague instruction can produce vague work. Missing context can send a model in the wrong direction. A carefully structured request can make a task easier to perform and easier to inspect.

The trouble starts when prompt quality becomes a proxy for work quality.

A model can follow an excellent instruction and still use stale evidence. It can produce a clean answer that nobody checks against the property that matters. It can improve a metric that turns out not to be the decision-relevant outcome. A second model can bless the result without adding much new failure coverage.

Those failures live partly outside the prompt and sometimes outside the model response entirely.

For a small task, that distinction may not matter. If I ask for ten names, a date conversion, or a rewrite I can judge immediately, the interaction may begin and end in one sitting. Most relevant state is visible. The output is cheap to discard.

Persistent work behaves differently.

It survives across sessions. It accumulates sources, decisions, intermediate artifacts, requirements, corrections, and assumptions. Yesterday's output becomes today's input. A result gets handed to another person or system. The amount of generated material can exceed what one person can casually inspect. At that point, the current prompt is still important, but it is no longer a complete description of what determines the result.

## Four places the problem kept showing up

The evidence in this report comes from heterogeneous settings: writing, software, education, radiology, fact-checking, legal work, workplace deployments, model evaluation, and others. Those studies are not one homogeneous experiment and I do not treat them as though they estimate one universal effect of `AI`.

Many of them are more useful here as **bounded counterexamples to broad shortcuts**.

One credible case where direct assistance loses to another arrangement is enough to kill the universal rule that `human + AI` is always the best configuration. One case where newer evidence is retrieved but stale state still controls the answer is enough to separate retrieval from reliable use. One case where a verifier runs correctly but misses the required behavior is enough to separate checker type from checker adequacy. One case where assisted performance improves while later unaided performance does not is enough to show that those outcomes are different measurements.

Across the current claim ledger, those failures keep landing in four practical places:

- **configuration** — who or what is doing the work, under what arrangement;
- **information and state** — what is actually current, relevant, and controlling the work;
- **verification** — what a check can validly establish about the artifact or claim;
- **outcome evaluation** — what effect the deployment actually produced, for whom, compared with what, and over what horizon.

These are the four domains that earned sustained treatment in the first half because the reviewed claims repeatedly landed there. They are not offered as a complete taxonomy of AI-assisted work.

## Persistence turns interaction into a work-system problem

A one-shot prompt has an obvious present tense. A long-running project has history, and history creates state-management questions even when every artifact technically fits inside a giant context window.

Which decision is current? Which source version should control this task? Which earlier conclusion has been superseded? Is a rejected idea being kept for provenance or accidentally treated as live guidance? Did the latest answer change because the evidence changed, the prompt changed, or the model simply behaved differently on another run?

This project ran into all of those problems in increasingly elaborate forms. Some of the machinery we built helped; some of it became its own bug farm. Those are project observations, not proof that every serious workflow needs our source ledger or integrity engine.

The more general point is smaller. Once work persists, **presence is not enough**. You need some way to distinguish state that exists from state that should currently influence the work, and some way to tell why an important result changed.

The same expansion happens with verification. `Be accurate` is an instruction. It is not an oracle. If the workflow produces more surface than a human can carefully inspect, the reliability question becomes which properties can be checked cheaply and directly, which require comparison with primary evidence, and which still require judgment.

Outcome claims expand the object again. A fast answer, a better draft, a higher practice score, and an organization-level improvement are different things. Once the claim moves beyond `did the model answer this request?`, evaluation has moved beyond the prompt too.

## The working thesis: the epistemic environment

I use **epistemic environment** as a project-level umbrella for these surrounding conditions:

> **When AI-assisted work becomes too large, fast, or persistent for one human to casually hold, inspect, and remember, competence increasingly depends on the epistemic environment around the work.**

That is project synthesis, not a literature-established law. No study in the evidence ledger measured an `epistemic environment score`, and I am not claiming to have discovered a new scientific construct.

The phrase is useful to me because ordinary `workflow design` can describe almost any sequence of actions, while this report keeps returning to a narrower concern: **what the work is permitted to treat as known, current, relevant, checked, and good enough to act on**.

Depending on the task, the answer may involve allocation, source state, provenance, tests, model critics, human review, measurement, or almost none of those things. Governance and quality-control practices may cover much of the same territory. I am not asking the terminology to do more work than that.

## Stakes and failure surface

There is no measured threshold where prompt engineering expires and some grander discipline begins.

The practical threshold depends on what can go wrong and how expensive that wrongness is.

By **stakes**, I mean the consequence and downstream reach of an error: how costly it is, how hard it is to reverse, and how many later decisions may inherit it.

By **failure surface**, I mean the places an error can enter, survive, or escape detection. A disposable brainstorming prompt has a small surface. A months-long research project with changing sources, several model calls, downstream publication, and multiple reviewers has more places for a plausible mistake to persist.

That does not imply `high stakes = maximum process`. A cheap valid check is better than an elaborate ritual that does not observe the failure. The amount of machinery should earn its keep against a real risk.

## Judge the work at the scale where it can fail

For persistent AI-assisted work, the prompt is best understood as one control surface inside a larger system.

If the work can be understood, checked, and safely discarded in one sitting, prompt-level techniques may be enough. If it persists across sessions, accumulates conflicting state, feeds downstream decisions, or produces more output than one person can comfortably inspect, the surrounding system starts carrying more of the reliability burden.

That shift is what the rest of the first half examines. The point is not to demote prompting. It is to stop asking one message to explain failures that now live in configuration, state, verification, and evaluation.

A good prompt can improve the interaction. Persistent work eventually asks a larger question: **what made this result trustworthy enough to keep using after the interaction ended?**

---

# 2. The framework we wanted to be true

Status: **prose pilot V3 — reader-facing draft, not final manuscript**

At one point, this project had a very nice framework:

> **Choose -> Ground -> Collaborate -> Verify -> Compound**

It was memorable, easy to diagram, and built from concerns that still matter.

`Choose` asked whether AI should do the task at all. `Ground` covered context and evidence. `Collaborate` captured iterative human-AI work. `Verify` made checking explicit. `Compound` tried to preserve useful state, decisions, and lessons across time.

The problem was not that those topics became irrelevant. The problem was that the evidence stopped behaving as though they were five peer stages in one sequence.

Fortunately, we had written rules for killing the framework before we became too attached to it.

## The kill criteria mattered more than the diagram

Frameworks are very easy to save after the fact. A counterexample appears, a definition gets broader, and suddenly the model explains everything again because its categories no longer have sharp jobs.

We tried to block that escape route in advance. The five-verb model was supposed to lose if a simpler representation explained the evidence just as well, if the evidence clustered around different boundaries, if the boxes stopped producing distinct operational decisions, or if the sequence repeatedly contradicted the work we were observing.

That rule eventually forced a decision we probably would have avoided if the framework had remained a branding exercise.

## Collaboration stopped behaving like a stage

The allocation evidence was the first major problem.

Sustained human-AI interaction worked very well in some settings. In others, selective automation or routing was competitive with routine direct assistance. Later meta-analytic evidence also showed that human+AI combinations could improve on humans alone without reliably beating whichever standalone actor was already stronger.

Once competent configurations can legitimately be human-only, AI-only, routed, selectively automated, or deeply interactive depending on the task, `Collaborate` no longer looks like a universal stage.

The more useful question became: who or what should do this part of the work, under what arrangement, and what result would make us change it?

Collaboration remained important. It stopped deserving a mandatory box.

## Ground and Compound leaked into each other

The next problem was state.

`Ground` was supposed to give the model the right information. `Compound` was supposed to preserve useful information and lessons across time. In a persistent project, those concerns overlap constantly.

A decision from three weeks ago can be both durable memory and current task context. A source can be correctly retained and still be stale. Relevant evidence can exist in the repository while the current workflow fails to use it. Prompt context, retrieved evidence, durable memory, source provenance, freshness, supersession, and intermediate artifacts are related without being one measured thing.

The old split was making that mess look cleaner than it was.

`Compound` also carried a second job: changing the workflow based on later outcomes. That is feedback and adaptation, not merely memory. One convenient box had accumulated two different ideas.

## Verification refused to stay at the end

The arrow created another problem.

Putting `Verify` late in a sequence implies something like: do the work, then check it.

Actual verification appeared throughout the process. A source may need checking before it enters context. A failed check may change allocation. A deterministic test may settle one property before a model is involved. A reviewer can surface a useful objection without establishing that the objection is correct.

The evidence also forced a separate distinction: **having a verifier is not the same as having a valid check for the property that matters**. A second model can share the first model's failure. A human can inspect the wrong thing. A deterministic test can execute perfectly while specifying too little.

Verification survived the autopsy. Its position at the end of a five-step arrow did not.

## The sequence stopped describing the work

By then, allocation could change after measurement, information and state mattered throughout the process, verification could happen almost anywhere, and deployment outcomes could change future configuration.

The work looked increasingly like feedback, changing state, checks, and revision rather than a clean march from left to right.

A sequential diagram can survive almost anything if the arrows are declared `conceptual`. At some point that defense becomes a warning: if the categories overlap and the order is not really an order, the diagram may still be memorable while explaining less.

Our framework reached that point.

## We retired it, then resisted the urge to replace it immediately

After the first supported claims were synthesized, we compared the five-part model with what those claims were actually saying. A separate blind critique saw the same frozen problem without the producer's proposed replacement. Both analyses found the same broad pressures: collaboration no longer deserved peer-stage status, `Compound` mixed state with feedback, verification was cross-cutting, and the sequence no longer matched the work.

Those were model-mediated analyses inside one project, so separate runs meant separate receipts rather than independent empirical confirmation. Their main value was procedural: the old framework had triggered the kill criteria we had already written.

So we retired it.

That created an immediate temptation to invent something cleaner. Allocate / State / Evaluate / Adapt sounded plausible. Allocate / Condition / Evaluate sounded plausible too. Choosing between them at that point would mostly have been framework design by aesthetic vote.

We left the replacement unsettled and later ran a framework-blind clustering test over a scrubbed version of the reviewed corpus. The technical mechanics belong in the methodology chapter. For the argument here, the important result is simple: the evidence did **not** regenerate the old five-verb chain or reveal one uniquely obvious compact replacement. It produced overlapping clusters, and the model judged a compact ontology ambiguous.

That did not prove that no useful framework can exist. It gave us no reason to canonize a new one yet.

## The failed diagram was still useful

The original framework was not wasted work.

It made our assumptions explicit enough to challenge. It generated hypotheses. It gave us something concrete to compare against new evidence. Because the categories were visible, we could tell when they stopped fitting instead of quietly rewriting them until they survived.

It also exposed a very human failure mode. I liked the five verbs. They made the project easier to explain. Every new result therefore arrived with a tempting secondary question: can I still fit this into what I already built?

The framework remains in the repository because that preference is part of the project's history. The current manuscript does not need the old diagram to have been foolish. It only needs to be honest about the point where the diagram stopped earning its authority.

The report still has editorial structure. That is unavoidable. What we stopped claiming is that the structure of the book is the natural ontology of AI-assisted work.

For now, that is enough.

---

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

Status: **prose pilot V3 — reader-facing draft, not final manuscript**

There is a comforting ritual in AI-assisted work:

1. ask the AI to do something;
2. ask another AI to check it;
3. feel better.

Sometimes the second pass is useful. The extra confidence is justified only to the extent that the check covers a failure that matters.

A fresh chat window creates procedural separation. A different model creates a different configuration. A human creates a different kind of reviewer. A test creates an executable check. Those labels tell you what the checker is. They do not tell you what it can establish.

## Another reviewer can help without being independent

A second model may catch a contradiction, bring stronger domain knowledge, see evidence the producer never saw, or respond differently under an adversarial prompt. It may also reproduce the same mistake.

The reviewed evidence gives us several reasons to keep `another observation` separate from `another independent line of defense`. Self-review can inherit bias toward a model's own output. Critique ability is not identical to generation ability. More debating agents do not automatically beat strong simpler baselines. Reviewer effectiveness can vary by failure type, and individual LLM-judge calls can be unstable.

There is useful positive evidence too. Adversarial review can surface objections the producer missed. Repeated sampling can add value when variance matters. Automated reviewers can be useful when they are calibrated to abstain or escalate uncertain cases.

The practical question is therefore about **marginal coverage**. What new errors did the extra review catch? What did both reviewers miss? What false positives and adjudication work did the extra pass create?

This project treats its own model reviews that way. Separate runs get separate provenance. They do not become independent empirical confirmations because they happened in different windows.

## Deterministic checks are excellent when the oracle is good

Executable checks are attractive for good reasons. They can be cheap, repeatable, scalable, and indifferent to persuasive prose.

A schema validator does not care how confident the model sounds. A checksum does not get talked into accepting a different file. A unit test can rerun the same property all day without getting bored.

The limit is the oracle.

One study in the reviewed evidence examined erroneous software patches that passed the original SWE-Bench tests. The tests executed correctly. The problem was that the test suite did not specify the issue completely enough to reject every bad patch.

A passing test therefore establishes what the test actually checked. It does not certify every property implied by the human requirement.

Human review has the same basic constraint. A person may be exactly what the workflow needs when intent, architecture, incomplete evidence, or expensive ambiguity matter. A person can also misunderstand the requirement, skim, anchor on the model's framing, or inspect the wrong property.

`Human`, `AI reviewer`, and `deterministic test` are categories. Validity comes from the relationship between the check and the property being checked.

## Start with the property

A more useful verification question is:

> **What are we trying to establish, and what can this check actually observe?**

Malformed JSON has a cheap oracle: parse it. A code path with well-specified expected behavior may have an executable test. A research claim that might misrepresent a paper needs comparison with the primary source. An architectural assumption that was never encoded in a test may require targeted judgment.

The same logic applies to reviewer selection. One study in the corpus found that cross-model auditor effectiveness varied by the failure category being tested; a selector calibrated to known bias types outperformed the strongest fixed auditor in that setting. That result does not give us a universal reviewer router. It does show why `use the strongest reviewer` can be too coarse a rule.

Agreement needs the same care. Repeated judge calls can tell you that a judgment is becoming more stable. Stability is useful information about consistency; it is not the same thing as factual correctness.

## Let uncertainty survive the check

Verification systems often prefer PASS or FAIL because those outputs are convenient for automation. Reality is frequently less cooperative.

One reviewed evaluation approach calibrated LLM judges so uncertain preference judgments could be abstained on or escalated while maintaining a target human-agreement risk in that setting. The mechanism is domain-specific, but the design lesson is straightforward: a verifier does not have to pretend every case is equally decidable.

`I don't know` can be operationally useful.

The next step might be primary-evidence comparison, a stronger automated check, repeated evaluation, a different critic, human judgment, or simply holding the claim until better evidence exists. Which route makes sense depends on the property and the cost of being wrong.

## Verification is not outcome evaluation

This distinction matters for the next chapter.

**Verification** asks whether an artifact, claim, decision, or output satisfies some property or reference: does the JSON parse, does the code meet the test, does the claim match the source, did the reviewer detect a specified failure?

**Outcome evaluation** asks whether the deployed arrangement produced the result the decision actually cares about: faster work, better quality, durable capability, fewer escaped errors, organization-level change, or something else.

A workflow can pass every production check and still be ineffective in deployment. A deployment can improve one outcome while leaving another unchanged. `Verified` and `effective` are different judgments.

## How this project handles verification

The project sometimes summarizes its own policy as **verification is routing, not a staircase**. That is engineering shorthand, not a literature-proven architecture.

In practice, it means we try to define the failure or property first, use the cheapest valid check that can observe it, compare with primary evidence when the property is evidentiary, use model critics as fallible detectors, and escalate ambiguity when cheaper checks cannot settle it.

If a simpler oracle exists, use it. If another review pass mostly creates false positives and adjudication work, stop buying the reassurance.

That policy is allowed to change because the empirical boundary underneath it is narrower and more durable:

> **Verifier type alone does not determine verifier validity.**

That is the part the evidence needs to carry. Everything else is workflow design.

---

# 6. Success can answer the wrong question

Status: **prose pilot V3 — reader-facing draft, not final manuscript**

There is a simple way to make an AI project look successful: choose a metric the system improves, measure it while the assistance is present, and stop there.

The metric may be perfectly legitimate. The slippage happens afterward.

`Faster with AI` becomes `more productive`.

`Better while assisted` becomes `learned more`.

`Better individual output` becomes `better for the organization`.

The measurement did not necessarily fail. The claim grew larger than the measurement.

Two recurring mistakes matter especially in the evidence reviewed here: performance **while assistance is present** is a different outcome from performance **after assistance is removed**, and improvement at the **individual or local level** does not by itself establish improvement at the **collective or organizational level**.

## Better with the tool can diverge from later unaided performance

A randomized high-school mathematics experiment by Bastani and colleagues gives one of the clearest examples.

During AI-assisted practice, students using an unrestricted GPT-based system performed substantially better than students without the AI. Students using a teacher-designed, guardrailed GPT tutor performed even better during assisted practice.

Then the AI was removed.

On the later unassisted exam, students from the unrestricted-GPT condition performed significantly worse than control. The guardrailed tutor avoided that same later penalty, but it also did not produce a positive unassisted-exam effect over control.

The experiment does not establish a general deskilling law. It establishes a narrower and more useful point: the assisted-practice result did not tell us what those students would do later without the system.

There is counter-pressure in the workplace evidence. In a customer-support deployment studied by Brynjolfsson and colleagues, previously exposed workers remained above their pre-AI productivity baseline during periods when the assistant stopped supplying suggestions. The authors treated that pattern as suggestive evidence that workers had learned reusable behavior from the system.

The designs are not directly comparable. Together they make the measurement rule clearer: if later unaided capability matters, measure it directly rather than inferring it from assisted performance.

## A local win does not automatically roll up

Doshi and Hauser give a clean example because two outcomes moved differently in the same experiment. Writers who received GPT-4-generated story ideas produced stories that evaluators rated more highly. At the same time, the AI-assisted stories became more similar to one another than the human-only stories.

The similarity result is not a verdict on culture or long-run creativity. It shows that individual-quality and distribution-level diversity can move in different directions.

A Microsoft 365 Copilot field experiment gives a messier version of the same warning. Users spent roughly two fewer hours per week on email during the latter part of the experiment and reduced work outside normal hours. The researchers did not detect a broad change in measured task quantity or composition over the study horizon.

Those local benefits are real. They simply do not answer every organization-level question someone might want to attach to them.

If the decision concerns one worker's output, measure that. If it concerns diversity across a pool, measure the pool. If it concerns organizational change, define an organization-level outcome before a local proxy quietly becomes the answer.

## `AI productivity` is usually underspecified

Across the reviewed studies, researchers measured completion time, throughput, evaluator-rated quality, correctness, diagnostic quality, tasks completed, assisted-practice performance, later unassisted performance, empathy, time spent on email, work outside normal hours, cross-output similarity, and performance under different allocation policies.

Those measures are not interchangeable.

So `AI increased productivity by 30%` is incomplete until the reader knows 30% of what, for whom, under which intervention, against which comparator, over what horizon, and at what level of analysis.

Section 3 handled the intervention side of that problem. `Used AI` can hide materially different configurations. This chapter owns the other side: once the intervention is named, the success claim still has to say what changed.

## Population belongs inside the claim

Several reviewed studies found larger gains among lower-experience, lower-baseline, or self-identified-difficulty groups in their own settings. Another entrepreneurship experiment showed the opposite directional pattern: lower-baseline entrepreneurs did worse while higher-baseline entrepreneurs improved.

That does not produce a universal novice-versus-expert rule. Experience, baseline performance, skill, and self-identified difficulty are not interchangeable measures.

A result for one population should therefore remain a result for that population until transport to another group has evidence behind it.

## Verification and outcome evaluation answer different questions

The previous chapter asked whether an artifact, claim, output, or decision satisfies a property we intended to check.

This chapter asks whether the deployed arrangement produced the outcome the decision actually cares about.

A workflow can pass every production check and still fail to improve the relevant outcome. A deployment can improve the outcome while containing poorly verified artifacts. `Verified` and `effective` are different claims, and the measurement systems that support them can be different too.

## Write the success claim before choosing the flattering metric

A useful success statement usually makes six things visible:

**Outcome.** Speed, quality, correctness, later capability, diversity, and organization-level effects are different claims.

**Population.** Expert radiologists, high-school students, microentrepreneurs, developers, and short-form professional writers are bounded groups before they become `knowledge workers` in the abstract.

**Intervention.** Name the actual configuration and assistance design.

**Comparator.** Human alone, AI alone, the prior workflow, no tool, or another assisted design can answer different questions.

**Level.** Individual, team, pool, organization, or another unit relevant to the decision.

**Horizon.** During the task, immediately after, after the tool is removed, or months later may produce different answers.

These are not stages. They are enough detail for somebody else to know what the result applies to.

Compare:

> **Mushy:** `AI increased productivity.`

with:

> **Bounded:** `For this group, using this assistance design reduced time spent on this task over this measurement period compared with the prior workflow. We did not measure later unaided capability or organization-level output.`

The second sentence is less headline-friendly and much more useful.

The same scope discipline applies to negative results. `AI made this metric worse` does not become `AI harms workers`, `AI harms learning`, or `AI harms organizations` without the same work on outcome, population, intervention, comparator, level, and horizon.

Nobody needs a giant evaluation matrix for every chatbot-assisted email. Expensive deployments, job redesigns, ROI claims, and claims about human capability deserve more than `the dashboard moved while the tool was on`.

A favorable metric can be completely real and still answer the wrong question.

Before celebrating or panicking, ask the smaller question first: **better at what, exactly?**

---

# 7. What survived the autopsy

Status: **prose pilot V1 — reader-facing synthesis, not final manuscript**

By this point the report has pulled apart four different questions that often get compressed into `use AI well`:

- what arrangement is doing the work;
- what information and state are controlling it;
- what a check can actually establish;
- what outcome the deployment really improved.

For practice, I use those as a **provisional, non-exhaustive checklist**. They are not ordered, and a small disposable task may need almost none of this beyond ordinary judgment. The checklist becomes more useful as work persists, accumulates state, carries more downstream consequence, or becomes too large to inspect casually.

There is also one question that cuts across all four: **what would make us change the local decision?**

That matters because `it depends` is useful only when the dependency can eventually affect what you do.

## Four questions worth making explicit

### What arrangement are we actually testing?

`Human + AI` hides a lot of system design.

Who drafts? Who decides? What gets automated or routed? What information does the human see? What does the model see? Does a person approve output, critique it, supply private context, or only handle uncertain cases?

Different arrangements can produce different outcomes even when the underlying model is the same. So describe the intervention at the level that could plausibly change the result, and name an alternative when comparison is worth the cost.

### What information is actually controlling the work?

A system can contain the right fact and still act on the wrong state.

For persistent work, the useful questions are practical: which source or decision is current, which one is historical, what happens when two pieces of state conflict, and whether an important result can be traced back to the material that influenced it.

The machinery can be humble. A spreadsheet with a current-version column may be enough. A codebase may already have version control. A research workflow may need source versions and claim provenance. The goal is not to reproduce this repository; it is to know whether state is merely present or actually in control.

### What does each check really establish?

A second model, a unit test, and a human reviewer are not interchangeable, and none is authoritative by category alone.

Start with the failure. Malformed output may need a parser. A known code behavior may need a test. A research claim may need source comparison. An architectural assumption may need targeted judgment.

The check earns its place by observing a property you care about, not by making the workflow look thoroughly reviewed.

### What outcome are we calling success?

A worker becoming faster, a student performing better while assisted, a writer producing a higher-rated draft, and an organization improving are different outcomes.

Name the population, intervention, comparator, outcome, level, and time horizon closely enough that somebody else can tell what the result applies to. Do the same for negative results. A local harm metric does not automatically become a theory of AI harm any more than a local gain becomes organizational transformation.

When goals conflict, there is no generic tie-breaker hiding in the evidence. If the fastest configuration weakens later learning, or stronger review erases the time savings, the workflow has to say which outcome governs the decision and which outcomes are constraints. That is a management judgment, not something the word `productivity` can settle for you.

## Across all four: what would make us change the decision?

Conditional evidence becomes useless if every result can be defended forever with `well, context matters`.

A deployment decision should have some idea of what would count against it. Maybe review time eats the drafting gain. Maybe unsupported claims escape too often. Maybe a simpler configuration performs just as well. Maybe the local speed improvement disappears when measured at the team level.

The threshold will depend on the task and stakes; the current evidence does not supply one universal cutoff. The discipline is simply to keep the local result revisable.

## A small worked example

Take a hypothetical research-summary workflow:

> Give an AI a folder of approved sources, ask it to draft a summary, then have a human approve the result.

That sounds reasonable. The checklist makes the hidden choices visible.

**Arrangement.** The AI synthesizes; the human approves. An alternative might have the AI extract source-bound evidence first and leave synthesis to the human, or route only disputed sections to a reviewer.

**State.** Which source versions are current? If a paper or requirement changed, what tells the workflow which version should control the answer? Can the final paragraph be traced to the material it used?

**Verification.** Human approval is a role, not an oracle. Citation existence may be checked automatically. Factual support may require source comparison. Ambiguous synthesis may still need judgment. Another model is useful only if the added coverage is worth its cost.

**Outcome.** If the goal is faster summaries, measure turnaround time. If the goal is fewer unsupported claims, measure that separately. If analyst learning matters, a speed metric while AI is present will not answer the question.

**Revision condition.** Decide what would make the arrangement change. Perhaps unsupported-claim escapes exceed an acceptable local rate. Perhaps review time erases the savings. Perhaps a simpler process performs just as well.

Nothing in that example requires our repository's exact machinery. The useful move is making the assumptions testable.

## Use as much process as the problem earns

This project is an unusually good warning against maximal process because we repeatedly created work for ourselves.

Provenance helped. Atomic evidence helped. Blind reviews helped. Deterministic integrity checks helped. We also built source-state machinery that became overcomplicated and wrote tests that confused frozen historical audits with live corpus state.

The lesson I take from that history is proportionality.

For a disposable brainstorming task, the correct amount of process may be almost none. For a medium-stakes summary that will be circulated internally, source links plus a focused factual check may be enough. For a high-consequence decision whose assumptions must survive handoffs and later revision, stronger provenance and targeted review can earn their cost.

Those are examples, not maturity levels. The useful criterion is whether the process buys error control, inspectability, or revisability against a failure expensive enough to care about.

If a cheap valid check settles the property, use the cheap check.

## What survived

The five-verb framework promised a memorable sequence. The evidence did not preserve that sequence.

What I kept is less tidy and more useful to me in practice: make the arrangement explicit, know what state is controlling the work, match checks to observable failures, define the outcome closely enough to measure it, and keep local decisions open to revision.

Call that a checklist, a set of planning prompts, or just decent engineering hygiene. The label is not the important part. Its current status is provisional and non-exhaustive.

The important part is that serious AI-assisted work becomes easier to inspect when its hidden assumptions stop hiding.

---

# 8. Autopsying the autopsy

Status: **prose pilot V0 — reader-facing method history, not final manuscript**

By now I have spent a lot of pages arguing that AI-assisted work should be inspectable, bounded, and revisable.

That creates an obvious follow-up question:

**Did all of this machinery actually earn its keep?**

The answer is mixed, which is reassuring because a clean victory lap would be suspicious as hell.

Some parts of the method caught real problems early enough to change the project. Some parts became elaborate ways of discovering bugs that the methodology itself had created. A few useful controls were cheap once built. Other controls generated enough bookkeeping that applying them to ordinary work would be absurd.

This chapter is about that distinction.

## Keeping the evidence chain visible paid off

The most durable pieces were also the least glamorous.

Separating sources, atomic evidence, claims, and manuscript prose made it harder for an appealing sentence to quietly become stronger than the paper underneath it. Preserving review receipts made it possible to tell whether a later objection was genuinely new or just another model restating something we already knew. Keeping failed frameworks and superseded decisions let us reconstruct why the argument changed instead of pretending the final version had always been obvious.

None of that proved the claims were true. The Research Integrity tooling was deliberately limited to structural properties: IDs exist, references resolve, claim/evidence links stay synchronized, status rules are followed, and certain impossible combinations are flagged. The tool explicitly does not decide whether a paper was interpreted fairly or whether a claim is substantively correct.

That limit matters. Deterministic checks became useful because we stopped asking them to be miniature truth machines.

Once the invariant was well specified, the marginal cost of rerunning it was low. That is the kind of process machinery I would keep without much hesitation.

## The framework kill criteria also earned something

The original five-verb model was useful partly because we wrote down how it could lose.

Without the kill criteria, I could have kept broadening the boxes until every new result fit. The criteria turned my attachment to the framework into something the project could inspect. When collaboration stopped behaving like a stage, state crossed the Ground/Compound boundary, and verification refused to stay at the end of an arrow, retirement became an available outcome rather than an embarrassing failure to be explained away.

That was methodological value created before the final answer was known.

The same was true of the later framework-blind test, but with a much larger bill in setup complexity.

## The framework-blind experiment found something the informed process had missed

One adversarial review made an uncomfortable observation about the project: we had built a pretty good system for auditing reasoning **after evidence entered the corpus**, but we had not tested how the original framework might have shaped which evidence entered the corpus in the first place.

EXP-0009 was the response.

We stripped project categories and identifiers out of the reviewed evidence, asked one fresh condition to organize that material without the framework, and sent a separate condition out to search the literature from a neutral research question.

The clustering did not reveal the One True Framework. That was not the goal. It refused to give us a clean reason to canonize another compact ontology and exposed a coherent critical-thinking/trust/metacognition area that did not map neatly onto the current claim set.

The external-discovery condition mattered even more. It surfaced studies that were materially relevant but absent from the reviewed evidence corpus. Several survived primary-source checking and later changed the synthesis enough to produce new bounded claims about assisted versus later unaided performance and local versus broader outcomes.

One of the funniest catches was a paper that was already in the repository as a candidate source. We had not failed to discover it. We had failed to progress it into reviewed evidence.

That is exactly the kind of upstream closure problem an informed synthesis can miss: you can become very good at interrogating the evidence you have while remaining blind to evidence you never selected or never finished processing.

## The same experiment also created a small methodology clown car

EXP-0009 is where the cost accounting became useful because the setup generated its own problems.

Before the live run, we caught that the first blind-corpus design leaked canonical identifiers and project-authored interpretation fields. Then we noticed that the discovery prompt told the model not to infer a hidden framework, thereby helpfully informing it that a hidden framework existed. Then the first corpus receipt depended on mutable Git HEAD and would have failed its own reproduction check after being committed. We also had to separate JSON formatting success from scientific trial validity for the web-search condition because citation rendering could make a useful completed research result non-JSON.

All four were real catches.

All four were also **self-induced methodology defects**.

The cost log records them that way instead of congratulating the method for saving us from problems the method invented.

That distinction is important. If I build a twenty-step process, create four new failure modes, and then detect all four, I have not discovered four units of free epistemic value. I have discovered maintenance.

## Source state was an even better warning

The source ledger started with an overloaded status field. We knew `candidate`, `reviewed`, and `canonical` were doing too many jobs, so the first redesign tried splitting source state into a handful of cleaner dimensions.

Then we ran it across the actual 77-source corpus.

Only 28 sources mapped cleanly under the conservative rules; 49 still had at least one unresolved dimension. More importantly, the dry run showed that several supposedly source-level properties were not source-level at all. Review applied to exact objects or target sets. Mutability and supersession were different axes. A work could have multiple publication manifestations. Rights could differ by component and behavior. Recorded custody was not the same thing as a fresh observation of availability.

So the five cleaner boxes were still flattening too much.

We revised the design into scoped assertions, had that design attacked again, and discovered more serialization and authority problems before accepting the normative policy. The literal candidate YAML did not survive unchanged.

Later, another boring failure exposed a different distinction: a historical 77-source audit should remain frozen as history even after the live corpus grows. Tests now explicitly separate the frozen historical counts from current/live structural checks. That sounds obvious after the fix. Before the fix, the methodology had managed to confuse its own preserved past with its current state.

This is the kind of bug that only exists because you built enough machinery to have a historical audit in the first place.

## Failed model runs stayed failed

The review harness also forced us to stop treating execution mistakes as invisible setup noise.

During REV-0013, the first informed review exhausted its output budget. Under the experiment rules, that run produced zero valid trials. We preserved it as failed execution provenance and did not count its partial output as a verdict, vote, objection count, or convergence result.

A replacement run was authorized separately under a revised execution envelope. The failed run remained in the graveyard.

That sounds fussy until you imagine the alternative: silently increase the token budget, rerun the model, keep the prettier result, and later describe the experiment as though the first attempt never happened.

For exploratory work that may be harmless. For a test whose purpose is to tell you whether your own methodology survives challenge, disappearing failed executions changes the story.

## Blind reviewers helped, but they never became a committee

We used fresh blind and informed model reviews repeatedly because they caught things.

They found scope inflation, category leakage, ambiguous authority rules, reviewer-validity problems, and reader-facing confusion. The recent manuscript readers also found a different class of failure than the evidence auditors: repetitive rhetorical structure, caveat fatigue, unclear authorship, and a checklist that looked suspiciously like a framework while we kept insisting it wasn't one.

Useful does not mean independent.

A fresh call from the same model family is another observation under a different context envelope. It can add failure coverage. It can also share the same training, capabilities, blind spots, and stylistic habits. We stopped counting reviewer quantity as evidence strength and started asking what new underlying criticism each pass actually added.

That change made the review process cheaper conceptually even when the calls themselves were cheap financially.

## The API bill was not the expensive part

EXP-0001 V2 was created because our early method-cost records had too many blanks that looked suspiciously like zeros.

The revised rule was simple: **unknown stays unknown**. We stopped reconstructing human labor from chat timestamps and Git history. A missing stopwatch reading is missing data, not free labor.

For EXP-0009, the two planned API conditions had a contemporaneous published-list-price estimate of about **$1.48 total**. The active user command bridge around the live execution was prospectively measured at **4.5 seconds**.

That does **not** mean the experiment cost $1.48 and five seconds.

Human reading and adjudication time was not prospectively timed, so it remains unknown. Astra's preflight cost was not supplied, so it remains unknown. ChatGPT product/tool usage was not converted into a fake API-equivalent number. The setup generated 28 methodology-sync commits in that cost snapshot, partly because of the way per-file GitHub writes were being performed.

The direct model bill was tiny compared with the amount of design, synchronization, checking, and interpretation wrapped around it.

That is probably the most useful economic fact we measured.

## What I would actually keep

I would keep cheap deterministic integrity checks once the invariant is clear.

I would keep source/evidence/claim separation for research where wording and provenance matter.

I would keep explicit kill criteria for frameworks or policies I am likely to become attached to.

I would use blind discovery or reclustering **periodically**, at major synthesis transitions or after enough corpus growth that selection closure becomes plausible. EXP-0009 earned that role here. Running the same machinery for every claim or paragraph would be ridiculous.

I would use model critics when they have a defined job and I can observe whether they add useful catches. I would stop adding reviewers when the new pass mostly creates restatement and adjudication noise.

And I would preserve failed runs when the run itself is part of the evidence about the method.

Everything else has to earn its maintenance cost.

## The methodology is part of the failure surface

This project began by worrying that AI could produce more plausible work than one person could reliably inspect.

Then we built a methodology for inspecting it.

Then the methodology got complicated enough that **it** needed tests, provenance, frozen baselines, review, cost accounting, and occasionally an autopsy.

That recursion is funny, but it is also the warning I would carry into other projects.

Process can reduce uncertainty. Process can also manufacture new state, new interfaces, new assumptions, and new places to be wrong.

The point is not to minimize process. It is to make process answer for the failures it claims to control.

For this project, the heavyweight machinery appears to have earned its burden at a few major synthesis boundaries. It did not earn the right to become the default procedure for everything.

That is less satisfying than a universal methodology.

It is also considerably cheaper.

---

# 9. What we still do not know

Status: **prose pilot V0 — reader-facing open-problems section, not final manuscript**

At this point the report has accumulated enough evidence to say several things with more confidence than we started with.

It has also accumulated enough evidence to make some tempting conclusions harder to defend.

That second category matters just as much.

A good research project should leave behind a sharper map of what it **cannot** currently answer. Otherwise every bounded result slowly gets promoted into a worldview and the caveats become decorative trim.

So here are the questions I would still be nervous answering strongly.

## Does AI make people better at the work, or better only while AI is there?

We now have direct evidence that those are different outcomes.

Bastani and colleagues showed a setting where students looked much better during AI-assisted practice and the unrestricted-GPT group later performed worse than control after the tool was removed. The customer-support evidence points in another direction: workers previously exposed to AI appeared to retain some improved behavior during periods when suggestions were unavailable.

That is enough to reject the shortcut `better with AI = durable learning`.

It is nowhere near enough to tell us the long-run skill story for professional knowledge work.

I would like to know what happens to analysts, developers, researchers, designers, lawyers, and other workers after months or years of using systems that draft, critique, search, summarize, and increasingly perform the hard middle of the task. Which interaction patterns teach reusable structure? Which encourage dependency? Does trying first and seeing AI output second change retention? Does expertise protect against atrophy, or simply change where it occurs?

The current corpus does not settle those questions.

That is why this report stops at a non-equivalence claim instead of saying `AI deskills people` or its equally premature opposite.

## What happens when individual gains meet the organization?

We have evidence for individual and local gains. We also have examples where those gains do not cleanly answer broader questions.

A worker can save time on email without a detectable broad reorganization of measured task activity. Writers can produce higher-rated stories while the collection of stories becomes more similar. A human can perform better with AI without the combined system beating the best standalone actor.

Those results tell us to keep levels of analysis separate.

They do not give us a mature theory of organizational transformation.

The harder questions are about redesign. What happens when a company changes staffing, approval paths, handoffs, incentives, training, or job boundaries because AI is available? Do local time savings accumulate, disappear into more work, or move the bottleneck somewhere else? Does one group's gain create review burden for another? What happens to coordination when multiple workers and agents generate far more intermediate material than before?

Most `AI productivity` arguments become much more interesting once the unit stops being one worker completing one task.

We are not there yet.

## Can people learn to choose the right human-AI configuration?

Section 3 argued that configuration is part of the intervention. That leaves a practical problem: somebody still has to choose the configuration.

The jagged-frontier evidence tells us that task/model fit can vary in ways that are not obvious. Structured experiments in fact-checking and radiology show that routing or selective automation can outperform routine direct assistance in particular settings. Other experiments show large benefits from direct assistance.

What we do not know well is whether ordinary users can predict those boundaries before they get burned by them.

Can people learn to recognize tasks where the model is likely to help, mislead, or require strong review? Does experience improve that calibration across changing models and tasks? How should uncertainty be surfaced without turning every workflow into a cockpit full of warning lights?

A universal router would be convenient. The evidence currently gives us local comparisons, not one.

## How much verification is enough?

We know several things that do **not** answer this question.

More reviewers are not automatically independent. A deterministic test is only as complete as its oracle. Human review can inspect the wrong property. A strong model critic can be excellent for one failure and weak for another.

Those boundaries support property-first verification.

They do not tell us the optimal economics.

For a real workflow, I would like a cost curve: if I add a deterministic check, one model critic, selective escalation, or full human review, how many important failures does each catch, how many false positives does it create, and how much time does it consume? How does that change across error classes and stakes?

Our own method-cost experiment is one project-specific datapoint. It is useful mostly because it showed how much cost remained unmeasured and how quickly methodology can create its own burden.

There is no general answer yet for `how much checking should this kind of work buy?`

## When does externalized project memory actually help?

This repository is making a large practical bet on externalized state.

We keep sources, evidence records, decisions, revisions, provenance, and historical failures outside any one model conversation. The first half explains why that feels necessary: relevant information can be present without being used, persistent memory can retrieve new facts while stale premises survive, and large contexts can contain distractors.

Those are failure-mode results. They do not validate our particular solution.

I still want the boring comparison nobody has handed us cleanly: months-long professional work using raw chat history versus rolling summaries versus retrieval over authoritative artifacts versus structured editable memory with explicit supersession. Which one improves actual project outcomes? Which costs more to maintain than it saves? At what project size does explicit state management become worthwhile?

The repo is a field case. It is not a randomized trial of itself.

## What happens when AI can produce more than humans can review?

This problem is already practical.

One person can now orchestrate several coding, research, or writing agents that collectively generate more material than that person can read line by line. The obvious response is more automated review. Then the review system can generate more findings than the person can adjudicate.

Congratulations, the bottleneck has become recursive.

We have evidence weakening the idea that more agents or more debate automatically creates safety. We have evidence about reviewer instability, failure-specific auditing, noisy agentic state, and long delegated artifact degradation.

What is missing is the supervision curve.

How many concurrent agents can one person oversee before review quality collapses? What should be sampled? Which exceptions deserve escalation? How do correlated errors move through agent handoffs? When does automated review reduce human burden, and when does it simply replace a pile of generated work with a pile of generated warnings?

For the kind of work this project is actually interested in, that may become one of the central questions.

## Does a better high-level operating model eventually emerge?

We killed one framework and resisted immediately canonizing another.

That does not mean the permanent answer is `there can never be a useful framework`.

Maybe more evidence eventually supports a stable compact model. Maybe different domains develop different useful operating patterns. Maybe configuration, state, verification, and outcome evaluation remain overlapping control problems that are better represented as a graph than a sequence. Maybe Section 7's checklist turns out to be a decent practical compression without deserving scientific authority.

Right now, the evidence does not force the choice.

That ambiguity is not a hole I want to fill with branding.

## The field will move underneath this report

There is one final uncertainty that has nothing to do with our research design: the object itself changes quickly.

Model capability changes. Context windows change. Tool use improves. Interfaces change. Prices change. Organizations learn how to deploy the systems differently. A result involving a 2023 model can remain conceptually useful while becoming a poor estimate of 2026 performance.

Some findings should age better than others. `A test only establishes what its oracle specifies` is not especially model-version-sensitive. Exact task-performance numbers, reviewer rankings, interface comparisons, and allocation policies can be much more fragile.

That means this report needs version awareness even after publication. The receipts matter partly because readers should be able to tell which conclusions depend on fast-moving capabilities and which are broader measurement or reasoning boundaries.

## Uncertainty is allowed to remain expensive

The project started with a strong temptation to turn a messy subject into a memorable framework.

The better outcome has been narrower claims and sharper unanswered questions.

I do not know the universal human-AI allocation rule. I do not know the long-run skill effect of persistent AI use. I do not know the optimal verification budget. I do not know whether structured project memory earns its maintenance cost across domains. I do not know the supervision capacity of one human managing many agents. I do not know whether a stable replacement framework will eventually deserve to exist.

Those are not reasons to ignore the evidence we do have.

They are boundaries around what we should build on top of it.

The next good experiment should be pulled by one of those boundaries because a real decision needs a stronger answer. It should not exist because the PDF folder looked lonely.

---

# 10. Inspect the body

Status: **prose pilot V0 — reader-facing exit, not final manuscript**

This report began with an awkward fact: AI helped make the argument you just read about how to use AI competently.

Nothing in the last ten sections makes that circularity disappear.

What changed is that the process left enough structure behind to inspect where the argument came from, where it changed, and where it may still be wrong.

The practical conclusions are intentionally less grand than the framework we started with. Human+AI is not one configuration. Having information is not the same as reliably using the right state. A checker is useful only for properties it can actually observe. A favorable metric needs a population, intervention, comparator, level, and horizon before it becomes a broad success claim. Local decisions should remain open to revision when the evidence changes.

That is the current synthesis. It is not the final possible theory of AI-assisted work.

If you want to challenge it, the repository is arranged so you do not have to start by arguing with the prose.

## Pick the layer you distrust

If you think a **claim is too broad**, start in `research/claims/`. The claim records show the current wording, supporting evidence, caveats, and the boundaries the project says it is *not* claiming.

If you think the **evidence does not support the claim**, move down to `research/evidence/`. The EVD records separate what a source reported, what was measured, the authors' interpretation, our use of the finding, and the important scope limits.

If you think an **evidence record misrepresents the paper**, follow its `source_id` into `research/sources/`. That is where source identity, provenance, version information, locators, acquisition notes, and other source-level receipts live.

If you think the **project selected evidence to fit its story**, look at `research/deep-research/`, `research/research-gaps.md`, and especially `experiments/EXP-0009/`. The framework-blind selection test exists because we eventually realized that auditing interpretation after evidence entered the corpus did not audit the upstream selection process.

If you think the **framework only died because we wanted a better story**, inspect `research/framework-kill-criteria.md`, `research/framework-autopsy-v1-final.md`, and `decisions/DEC-0009-retire-five-verb-framework.md`. The old five-verb model is still there.

If you think the **reviewers were just AI models agreeing with themselves**, inspect `reviews/` and the controlled review experiments. The repository preserves which calls were blind or informed, which model/configuration produced them, what failed, and where separate calls are explicitly *not* treated as independent evidence.

If you think the **methodology is absurdly overbuilt**, I have excellent news. Start with `experiments/EXP-0001/`, then read Section 8 again. The cost records include unknowns, self-induced defects, and the conclusion that some of the heavyweight machinery should be used periodically rather than as the default for every task.

If you think the **integrity tooling proves less than the prose implies**, inspect `tools/research_integrity.py` and `workflow/VERIFICATION.md`. That criticism is already part of the design boundary: the validator checks specified structural invariants. It cannot tell us whether a paper was interpreted fairly or whether a conclusion is true.

And if you just want the short version of what the project currently believes, `research/claims/README.md` is a better place to start than reading the entire archaeological layer.

## The repository is not homework

You do not need to reproduce this project to use the argument.

Most work should not have 100-plus evidence records, controlled model-review harnesses, source-state migration dry runs, and a graveyard for murdered frameworks. That would be a spectacular way to make a small task worse.

The repository exists because this particular project became large enough that its own history mattered. It also gives anyone who cares enough a way to descend from a polished sentence into the mess underneath it.

Use as much of that depth as the disagreement deserves.

A reader who accepts the high-level argument can stop here. A practitioner can steal the useful questions. A researcher can attack the evidence boundaries. Someone convinced that the whole thing is AI-assisted epistemology cosplay can inspect the receipts and produce a much more specific insult.

That would be progress.

## One rule survived better than the framework

The most durable project rule did not come from a model benchmark or a five-box diagram.

It came from repeatedly watching both the models and me produce plausible reasons to keep believing something we already liked:

> **Question yourself as hard as you question the AI.**

That does not guarantee good work.

It does make the human part of the failure surface harder to hide.

The rest is in the repo.
