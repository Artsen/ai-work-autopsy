# AI Work Autopsy

## What Breaks When AI-Assisted Work Outgrows the Prompt

**John Crafts**  
Repository-backed practitioner report  
**V2 narrative draft / EDIT-0004**  
https://github.com/Artsen/ai-work-autopsy

---

# 0. We used AI to write a report about using AI

This project started with a diagram.

I wanted a practical answer to a question that had been bothering me: **what does competent AI-assisted work look like once the job is too large, too persistent, or too consequential to judge by the quality of one prompt and one response?**

The first answer was neat:

> **Choose -> Ground -> Collaborate -> Verify -> Compound**

It was memorable. It looked teachable. It gave the project somewhere to start.

Then we spent months trying to prove it.

The framework did not survive.

That failure is the story of this report.

I’m John Crafts, the human producer of the project. AI helped research, critique, structure, test, code, and write the work you are reading. That creates an obvious credibility problem: if the report ends up too optimistic, maybe the models helped talk us into it. If it ends up too skeptical, maybe I built a machine for confirming my own anxiety. If a paragraph sounds suspiciously neat, there is a decent chance a model helped make it neat.

I do not have a disclosure that makes the circularity disappear. The response was more mechanical: preserve enough of the work that someone can inspect where the argument came from, where it changed, which ideas lost, which reviews mattered, and where the project may still be wrong.

That made the repository part of the report rather than project debris.

The basic evidence chain became:

```text
source -> atomic evidence -> claim -> manuscript
```

Around that chain sit decisions, experiments, reviews, corrections, failed runs, superseded ideas, and deterministic integrity checks. External studies support the empirical claims. The repository records what happened inside this project. Those are different kinds of evidence, and this manuscript uses both.

A pronoun note: **I** means me, the human author. **We** means the mixed project process when human decisions and model work are too entangled for either `the human did it` or `the AI did it` to describe the work accurately.

## How this project unfolded

Here is the whole journey before we slow it down:

1. **We proposed a clean five-stage framework** for competent AI-assisted work.
2. **Because AI was helping build the argument, we created ways for the argument to lose**: source provenance, atomic evidence, claim records, review records, framework kill criteria, blind challenges, and deterministic checks.
3. **The evidence stopped fitting the framework.** Collaboration was not always the right allocation; verification would not stay at the end of a sequence; persistent state crossed the boundaries we had drawn around grounding and compounding.
4. **We retired the framework instead of repairing it forever.** No uniquely obvious replacement appeared.
5. **Then a framework-blind challenge found a worse problem.** A materially relevant paper was already in the repository. We had discovered it earlier. We had simply failed to progress it into the reviewed evidence that controlled the synthesis.
6. That internal failure made the larger lesson concrete: **information existing somewhere in the work is not the same as information controlling the work.** The same kind of separation showed up elsewhere in the literature: human + AI is not one treatment; another checker is not automatically another valid defense; a favorable metric can answer the wrong question.
7. **What survived was smaller than the original framework:** a set of practical questions about configuration, state, verification, outcomes, and revision.
8. Finally, **we turned the methodology back on itself.** Some controls clearly earned their cost. Others mostly created more machinery, more state, and more ways to fail.

That last point matters. This is not an argument that every AI-assisted task needs a research ledger, blind review harness, or epistemology seminar. A two-minute rewrite probably needs none of this. The relevant question is proportionality: **what failure can escape, how costly is that escape, and what is the cheapest check or control that can actually observe it?**

The central argument of the report is therefore narrower than the machinery that produced it:

> **Once AI-assisted work becomes persistent or consequential, prompt quality stops being enough to explain reliability. The surrounding work system starts carrying part of the load: who does what, which state controls the task, what each check can establish, what outcome is actually being improved, and what would make the process change its mind.**

The studies in this report come from varied settings. Persistence is the project condition that makes these control problems pile up in one place; it is not one literature-established causal treatment.

The rest of the report explains how we ended up here.

---

# 1. The prompt was too small a unit

Prompting matters. A vague instruction can produce vague work; missing context can send a model in the wrong direction; a well-structured request can make a task easier to perform and inspect.

The mistake is treating prompt quality as a proxy for work quality.

A model can follow an excellent instruction and still use stale evidence. It can produce a clean answer nobody checks against the property that matters. It can improve a metric that is not the decision-relevant outcome. A second model can endorse the result without adding much new failure coverage.

Those failures live partly outside the prompt and sometimes outside the response.

For disposable work, that may be fine. If I ask for ten names or a rewrite I can judge immediately, the current state is obvious and the output is cheap to throw away.

Persistent work accumulates history: sources, requirements, intermediate artifacts, corrections, assumptions, decisions, and prior model output that becomes new input. The amount of generated material can eventually exceed what one person can casually inspect. At that point the current prompt still matters, but it no longer describes the whole system producing the result.

A one-shot prompt has an obvious present tense. A long-running project has history.

Which decision is current? Which source version should control this task? Which earlier conclusion has been superseded? Did a result change because the evidence changed, the prompt changed, or the model simply behaved differently on another run?

Checking expands too. `Be accurate` is an instruction, not an oracle. When a workflow produces more surface than a person can carefully inspect, the reliability question becomes which properties have cheap direct checks, which require comparison with primary evidence, and which still require judgment.

Outcome claims expand the object again. A faster answer, a better draft, a higher practice score, and an organization-level improvement are different things. Once the claim moves beyond `did the model answer this request?`, evaluation has moved beyond the prompt too.

So the larger object became the **work system around the prompt**.

At first we tried to organize that system into five stages.

That was our first useful mistake.

---

# 2. The framework we wanted to be true

The original model was:

> **Choose -> Ground -> Collaborate -> Verify -> Compound**

`Choose` asked whether AI should do the task. `Ground` covered context and evidence. `Collaborate` captured iterative human-AI work. `Verify` made checking explicit. `Compound` tried to preserve useful state and lessons over time.

The framework was attractive for the exact reason frameworks are dangerous: it made a messy problem easier to explain.

Before we became too attached to it, the project wrote down conditions under which it was supposed to lose. If simpler representations explained the evidence just as well, if the boxes stopped producing distinct decisions, if evidence clustered around different boundaries, or if the sequence repeatedly contradicted the work, the framework would lose authority.

That gave us a way to distinguish `the framework is being refined` from `we are rescuing the diagram because we like it`.

We eventually hit the criteria.

## `Collaborate` broke first

Direct human-AI interaction worked extremely well in some settings. In others, selective automation, routing, human-only, or AI-only configurations were competitive or preferable.

Once collaboration is one allocation choice among several, it no longer makes sense as a mandatory stage.

That forced a different question: not `how should people collaborate with AI?`, but **what arrangement is actually being tested?**

## `Ground` and `Compound` leaked into each other

Persistent work made current context, durable memory, source provenance, supersession, and feedback hard to separate cleanly. `Compound` was also trying to hold two different ideas: preserving state and adapting the workflow after later outcomes.

The boxes were describing concerns, not natural boundaries.

## `Verify` would not stay at the end

Sources may need checking before they enter context. A failed test may change allocation. A reviewer may surface an objection without establishing that the objection is correct. Verification remained important, but the arrow was lying about where it belonged.

A blind critique of the framework and later framework-blind clustering added pressure against preserving the five-stage model. Those model runs were procedural challenges, not independent empirical confirmation.

The evidence gave us no good reason to keep the old chain and no uniquely obvious compact replacement.

So we retired it.

I liked the framework. That matters. The five verbs made the project easier to explain, which gave me a real incentive to keep repairing them. Preserving the dead framework and the decision that killed it makes that preference inspectable instead of rewriting the project so the final argument looks inevitable.

The framework's death also created the structure of the next question.

If `Collaborate` is not a universal stage, then **human + AI cannot be treated as one intervention**.

We had to start with configuration.

---

# 3. Configuration is a hypothesis, not a default

A lot of AI advice quietly assumes one responsible design:

> Keep the human in the loop.

That phrase sounds sensible while saying surprisingly little about the system.

The human might write while the AI critiques. The model might draft while the human approves. The AI might rank cases and send uncertain ones to people. It might summarize, highlight, generate options, automate easy cases, or provide feedback without taking over the task.

Those are different interventions.

Calling all of them `human + AI` is a little like evaluating transportation by comparing `person + vehicle` against walking. The plus sign hides most of the design.

I use **configuration** for that design: who does what, what information each actor sees, what authority each actor has, and how work moves between them. **Assistance design** is narrower: the particular way the AI helps inside that arrangement.

## Augmentation is not the same as the best system

A meta-analysis by Vaccaro and colleagues makes the distinction concrete. They separated **augmentation** — whether a human performs better with AI than without it — from **synergy** — whether the human+AI combination beats whichever standalone actor was already stronger.

Across 106 experiments, human+AI systems improved on humans alone on average. Against the stronger standalone baseline, the pooled result went the other direction: the combination underperformed the better standalone actor on average. Some combinations did achieve synergy, and results varied by task and relative human-versus-AI capability.

Helping the human is one objective. Building the highest-performing system is another. They can diverge.

## More direct assistance is not automatically more value

A fact-checking experiment compared policies for dividing cases between people and AI. One automated cases where the model was confident and sent uncertain cases to humans while showing the AI prediction. Another used the same routing but withheld that prediction. In that setting, the two policies were statistically indistinguishable. The extra direct assistance added negligible value beyond selective automation.

Professional radiology gives another example. In one experiment, AI predictions were more accurate than most participating radiologists, yet showing those predictions did not improve average diagnostic quality. Contextual clinical history did help. Under the study's estimated environment, conditional assignment among human, AI, and assisted-human configurations was preferable for many cases to simply showing the AI output to everyone.

A strong component can sit inside a weak combination.

Direct assistance can also work extremely well. In a preregistered field experiment with hundreds of Procter & Gamble professionals, individuals using generative AI produced product-innovation solutions with quality comparable to two-person human teams without AI, and AI-assisted individuals crossed normal functional boundaries more often.

The conclusion is not `route everything` or `collaborate on everything`. **Configuration is part of the treatment.** If the arrangement changes, you changed the intervention.

The fact-checking and radiology studies are structured local settings, not a universal routing algorithm. That scope boundary matters.

## `AI-assisted` can erase the experimental variable

A legal-work experiment compared AI-generated highlighting, summaries, and combinations of the two. Highlighting improved performance where summaries alone did not; adding summaries to highlighting was less efficient than highlighting alone, although still more efficient than no assistance.

All of those conditions could be summarized lazily as `lawyers used AI`.

That description would throw away the thing the experiment actually manipulated.

Generation, feedback, routing, summarization, highlighting, prediction disclosure, tutoring, and automation are different interventions. If the intervention changes, the outcome claim may change with it.

Before saying a human-AI system worked, ask:

1. **Who did what?**
2. **What did each actor see?**
3. **What was the comparator?**

Those questions define the treatment.

The evidence does not hand us a universal router. It gives us something more useful: **the arrangement itself is a hypothesis.**

But even the right arrangement can fail if the wrong information controls it.

That became painfully obvious inside this project.

---

# 4. The paper was already there

One of the most useful failures in this project did not involve hallucination, a broken model call, or a bad prompt.

A later framework-blind discovery run surfaced a paper by Cui and colleagues on generative AI and software developers.

We checked the repository.

The paper was already there.

We had discovered it earlier. It had a source record. The information existed inside the project. We had simply never progressed it into reviewed evidence, so it had not been allowed to influence the synthesis that mattered.

Nothing was missing in the ordinary sense.

The workflow had information and failed to use it.

That was the point where the state problem stopped feeling abstract.

> **Information that exists is not necessarily information that controls the work.**

## Capacity, retrieval, and use are different things

A large context window tells you how much material a model can accept. It does not tell you how effectively every part of that material will be used.

Liu and colleagues showed this in long-context experiments where performance often varied with the position of relevant information. The exact pattern came from older model generations and should not be projected mechanically onto current systems. The design lesson survives the version change: **capacity is not attention, and attention is not reliable use.**

Noise makes the problem harsher. NoisyBench tested reasoning systems across eleven datasets with random documents, irrelevant chat history, and hard-negative distractors. The authors reported substantial degradation in evaluated conditions, with some drops reaching as high as 80%.

That number is benchmark-specific. The important point is that plausible distractors can actively compete with the information you wanted the system to use.

Several agentic workflows in the same study also degraded under noisy conditions even when they helped under clean ones. More scaffolding did not automatically wash bad state out of the workflow before it propagated.

## Retrieval can succeed while resolution fails

The STALE benchmark evaluated long-term-memory systems across 400 expert-validated conflict scenarios and 1,200 queries. Later observations invalidated earlier memories, and downstream questions tested whether the system could adapt to the newer state.

Evaluated systems often retrieved the updated evidence and still accepted outdated premises embedded in later queries. The best evaluated model reached 55.2% overall accuracy on the benchmark.

That number is not a production failure rate for every memory product. The result matters because it separates two operations people often collapse together:

> **Finding the update is not the same as letting the update win.**

When old and new state coexist, something has to resolve which one controls the answer.

## Four jobs hidden inside `the model had the information`

- **Availability:** could the system access the information at all?
- **Retrieval:** was the relevant item surfaced for this task?
- **Retention:** did it persist across time?
- **Resolution:** when state conflicts, which version actually controlled the decision?

A workflow can succeed at the first three and still fail at the fourth.

Our Cui miss was more basic. The source was retained and discoverable, but it never entered the reviewed-evidence path used for synthesis. Storage existed; workflow participation did not.

That distinction gets more important as projects accumulate source versions, earlier conclusions, rejected ideas, human corrections, model-generated intermediates, and assumptions that were once true and later became stale.

## Provenance does not solve state, but it makes state arguable

Which source version fed this claim? Which decision replaced the old one? Which artifact is historical and which is still authoritative? When the answer changes, can we tell whether the evidence changed or only the model output did?

The long-context, noise, and memory studies do not validate this project's exact ledger design. They establish failure modes that make state control worth treating as a first-class problem.

When a result looks wrong, `did the correct information exist somewhere?` is too weak. Ask:

- Was it available?
- Was it surfaced?
- What competed with it?
- Was newer state supposed to supersede something older?
- Which premise actually controlled the result?

Maybe the fix is retrieval. Maybe it is less noisy context. Maybe it is explicit invalidation. Maybe the information was present and the model reasoned badly anyway.

Those are different failures, which means they need different fixes.

The Cui paper taught us the embarrassing local version of the same lesson: **having the source was not enough.**

And once the right state is controlling the work, another problem appears immediately:

How do we know the check we run against that work is checking the right thing?

---

# 5. Verification is not a magic second opinion

There is a comforting ritual in AI-assisted work:

1. ask the AI to do something;
2. ask another AI to check it;
3. feel better.

Sometimes that second pass is useful. What matters is the failure coverage it adds.

A fresh chat creates procedural separation. A different model creates a different configuration. A human creates another kind of reviewer. A test creates an executable check.

Those labels describe the checker. **They do not tell you what the checker can establish.**

## Another reviewer is another observation, not automatically another defense

A second model may catch a contradiction, bring stronger domain knowledge, see evidence the producer missed, or respond differently under an adversarial prompt. It may also reproduce the same mistake.

The reviewed evidence gives several reasons to keep `another observation` separate from `another independent line of defense`. Self-review can inherit bias toward a model's own output. Critique ability differs from generation ability. More debating agents do not automatically beat strong simple baselines. Reviewer effectiveness changes by failure type, and individual LLM-judge calls can be unstable.

Adversarial review still has real value. It can surface objections the producer missed. Repeated sampling can expose variance. Calibrated reviewers can abstain or escalate uncertain cases.

The useful question is **marginal coverage**: what errors did this extra check catch that the existing checks would plausibly miss, and what new noise did it create?

This project therefore records fresh model calls as separate observations with separate provenance. Different windows are not magic independence machines.

## Deterministic checks are only as strong as the property they encode

Executable checks can be cheap, repeatable, scalable, and indifferent to persuasive prose.

A schema validator does not care how confident the model sounds. A checksum does not get talked into accepting a different file. A unit test can repeatedly check a behavior without getting tired.

The limit is the oracle.

One study in the reviewed corpus examined erroneous software patches that passed the original SWE-Bench tests. The tests executed correctly; the suite simply did not specify the issue completely enough to reject every bad patch.

A passing test proves the test passed. Whether that means the requirement was satisfied depends on whether the test actually represented the requirement.

Human review has the same basic problem. A person can misunderstand the requirement, skim, anchor on framing, or inspect the wrong property.

`Human`, `AI reviewer`, and `deterministic test` are categories. **Verification quality comes from the match between the failure and the check.**

## Start with the property

The most useful verification question I have found is:

> **What are we trying to establish, and what can this check actually observe?**

Malformed JSON has a cheap oracle: parse it. A code path with well-specified expected behavior may have a test. A research claim that might misrepresent a paper needs comparison with the source. An architectural assumption that was never encoded may require targeted judgment.

One study in the corpus found that cross-model auditor effectiveness varied by failure category; a selector calibrated to known bias types outperformed the strongest fixed auditor in that setting. That does not hand us a universal reviewer router. It shows why `use the strongest reviewer` is often the wrong abstraction.

Agreement needs the same care. Repeated judge calls can tell you that a judgment is becoming more stable. Stability tells you something about consistency, not factual correctness.

## Let uncertainty survive the check

Verification systems like PASS or FAIL because those outputs are easy to automate. Some cases deserve `uncertain`.

One reviewed evaluation approach calibrated LLM judges so uncertain preference judgments could be abstained on or escalated while maintaining a target human-agreement risk in that setting. The mechanism is specific, but the engineering move is broadly useful: **a verifier is allowed to admit that it cannot settle the case.**

The next step might be source comparison, a stronger automated check, another critic, human judgment, or simply holding the claim. Which route makes sense depends on the failure and the cost of letting it escape.

The project's shorthand became **verification is routing, not a staircase**: define the failure first, use the cheapest valid check that can observe it, compare with primary evidence when the property is evidentiary, use model critics as fallible detectors, and escalate ambiguity when cheaper checks cannot settle it.

If a simple oracle exists, use it. If another review pass mostly creates restatement and adjudication noise, stop buying reassurance.

The empirical core is simpler:

> **Verifier type alone does not determine verifier validity.**

But even a perfectly verified artifact can still optimize the wrong thing.

That is where the project kept finding the next shortcut.

---

# 6. Success can answer the wrong question

There is a simple way to make an AI project look successful: choose a metric the system improves, measure it while the assistance is present, and stop there.

The metric may be legitimate. The trouble comes when the claim grows larger than the measurement.

`Faster with AI` becomes `more productive`.

`Better while assisted` becomes `learned more`.

`Better individual output` becomes `better for the organization`.

**A success metric is not a success definition.**

Two mistakes matter especially in the evidence reviewed here: performance **while assistance is present** is different from performance **after assistance is removed**, and improvement at the **individual or local level** is different from improvement at the **collective or organizational level**.

## Better with the tool can diverge from later unaided performance

A randomized high-school mathematics experiment by Bastani and colleagues gives one of the clearest examples.

During AI-assisted practice, students using an unrestricted GPT-based system performed substantially better than students without AI. Students using a teacher-designed, guardrailed tutor performed even better during assisted practice.

Then the AI was removed.

On the later unassisted exam, the unrestricted-GPT group performed significantly worse than control. The guardrailed tutor avoided that penalty, but it did not produce a positive unassisted-exam effect over control.

The immediate lesson is powerful and narrow at the same time: **the score you get with the tool does not tell you what the person can do without it.**

Workplace evidence points in another direction. In a customer-support deployment studied by Brynjolfsson and colleagues, previously exposed workers remained above their pre-AI productivity baseline during periods when the assistant stopped supplying suggestions. The authors treated that pattern as suggestive evidence that some reusable behavior had been learned.

Those designs are different, which is exactly why the measurement rule matters. If later unaided capability matters, measure it directly.

## A local win may not roll up

Doshi and Hauser provide a clean example because two outcomes moved differently in the same experiment. Writers who received GPT-4-generated story ideas produced stories that evaluators rated more highly. At the same time, the AI-assisted stories became more similar to one another than the human-only stories.

Individual quality improved while a distribution-level property moved in another direction.

A Microsoft 365 Copilot field experiment gives a workplace version of the same warning. Users spent roughly two fewer hours per week on email during the latter part of the experiment and reduced work outside normal hours. The researchers did not detect a broad change in measured task quantity or composition over the study horizon.

Those local benefits are real. They just live at the level that was measured.

If the decision concerns one worker's output, measure that. If it concerns diversity across a pool, measure the pool. If it concerns organizational change, define an organization-level outcome before a local proxy quietly becomes the answer.

## `AI productivity` needs coordinates

Across the reviewed studies, researchers measured completion time, throughput, evaluator-rated quality, correctness, diagnostic quality, assisted-practice performance, later unassisted performance, empathy, time spent on email, cross-output similarity, and more.

Those measures are not interchangeable.

A useful success statement makes six coordinates visible:

- **Outcome** — speed, quality, correctness, later capability, diversity, or something else;
- **Population** — who was actually studied;
- **Intervention** — the configuration and assistance design;
- **Comparator** — human alone, AI alone, the prior workflow, or another design;
- **Level** — individual, team, pool, organization, or another unit;
- **Horizon** — during the task, immediately after, after the tool is removed, or months later.

Compare:

> **Mushy:** `AI increased productivity.`

with:

> **Useful:** `For this group, using this assistance design reduced time spent on this task over this measurement period compared with the prior workflow.`

If later unaided capability or organization-level output was not measured, say that once and move on.

Several studies in the corpus found larger gains among lower-experience, lower-baseline, or self-identified-difficulty groups in their settings. Another entrepreneurship experiment showed the opposite directional pattern: lower-baseline entrepreneurs did worse while higher-baseline entrepreneurs improved.

There is no honest universal rule here that `AI helps novices more` or `AI helps experts more`.

Keep the population inside the claim until you have evidence for transport.

The same discipline applies to negative findings. `AI made this metric worse` should not become `AI harms workers`, `AI harms learning`, or `AI harms organizations` unless those are the outcomes actually measured.

A favorable metric can be completely real and still answer the wrong question.

By this point the original framework was gone, but a smaller set of questions had survived everything we had thrown at it.

---

# 7. What survived the autopsy

The original framework died. The practical questions did not.

Across the reviewed corpus and the project's own failures, five questions kept changing decisions:

## 1. What arrangement are we actually testing?

Who drafts, decides, approves, routes, or handles uncertain cases? What does each actor see? What plausible alternative are we comparing against?

`Human + AI` is rarely precise enough.

## 2. What state is actually controlling the work?

Which source, requirement, or decision is current? What is historical? What happens when two pieces of state conflict? Can an important result be traced to the material that influenced it?

The goal is not to imitate this repository. The goal is to know what state is in charge.

## 3. What does each check establish?

Start with the failure. Malformed output may need a parser. Known code behavior may need a test. A research claim may need source comparison. An architectural assumption may need judgment.

A check earns its place by observing a property you care about.

## 4. What outcome are we calling success?

Name the population, intervention, comparator, outcome, level, and horizon closely enough that somebody else can tell what the result applies to.

If goals conflict, say which one governs the decision. Faster output and durable learning can point in different directions. So can individual quality and collective diversity.

## 5. What would make us change the decision?

Revision is the cross-cutting policy that lets changed state, failed checks, outcome evidence, or method cost matter.

Maybe review time eats the drafting gain. Maybe unsupported claims escape too often. Maybe a simpler configuration performs just as well. Maybe a local speed improvement disappears at the team level.

A decision that cannot lose is not a hypothesis. It is a preference with paperwork.

These five questions are a **field guide**, not five natural stages of AI-assisted work. They survived because they repeatedly forced more precise decisions.

## One worked example

Suppose the workflow is:

> Give an AI a folder of approved sources, ask it to draft a research summary, then have a human approve it.

That sounds specific until you ask the five questions.

**Arrangement:** the AI synthesizes and the human approves. An alternative might have the AI extract source-bound evidence first and leave synthesis to the human.

**State:** which source versions are current, and what tells the workflow when one has been superseded?

**Verification:** human approval is a role, not an oracle. Citation existence may be checked automatically; factual support may require source comparison; ambiguous synthesis may still need judgment.

**Outcome:** if the goal is faster summaries, measure turnaround time. If the goal is fewer unsupported claims, measure that separately. If analyst learning matters, assisted speed will not answer it.

**Revision:** change the arrangement if review time erases the savings, unsupported-claim escapes become unacceptable, or a simpler process performs just as well.

Nothing there requires our exact machinery.

But at this point a reader can reasonably ask a different question:

**Fine. What did you actually do, and how would I copy the useful part without building this entire monster?**

That question deserves a direct answer.

---

# 8. How to recreate this without recreating all of this

There are two different reproduction problems.

One is **reproducing this specific project**: checking whether the manuscript really connects to the sources, evidence, decisions, reviews, and failures it claims to preserve.

The other is **recreating the method on your own work**.

V1 of this manuscript explained the first better than the second. This section makes both explicit.

## A. Reproduce this project

The repository is intended to let a skeptical reader move downward from polished prose instead of trusting the prose because it looks careful.

A practical path is:

1. **Freeze the version you are inspecting.** Start from the manuscript release commit or the commit identified by the draft you are reading.
2. **Pick one material claim.** `research/claims/README.md` is the shortest entry point to the current empirical claim ledger.
3. **Follow the claim to its evidence records.** The claim file records supporting and counterevidence relationships.
4. **Follow an evidence record to its source record and primary representation.** This is where source identity, version, locators, and caveats live.
5. **Inspect the decisions, reviews, or experiments that changed the project.** The interesting history is not only the final state; it includes framework retirement, adversarial review, blind selection challenge, failed runs, and superseded decisions.
6. **Run the deterministic checks.** At the current project line, the basic commands are:

```bash
python -m pip install -r requirements-dev.txt
python -m unittest discover -s tests -p "test_*.py"
python tools/research_integrity.py
python tools/claim_index_check.py
```

7. **Inspect at least one failure or superseded path.** A repository containing only successful final artifacts would tell a cleaner and less useful story than this one.

Those checks do not prove that the research is correct. They prove narrower properties: references resolve, required fields exist, allowed states are respected, indexes are synchronized, and tested invariants still hold.

Substantive disagreement still requires reading the claim, evidence, and source.

## B. Recreate the method on another project

The minimum useful process is much smaller than this repository.

### Step 1 — Freeze a bounded question

Write the question before building the answer. If the project is evaluating a workflow, define the intervention and comparator. If it is building a framework, define what problem the framework is supposed to solve.

### Step 2 — Write down how your favorite idea can lose

Kill criteria were one of the cheapest high-value controls in this project. They gave us permission to retire an attractive framework instead of broadening its definitions forever.

The rule can be simple: `If X happens, we revise or retire this.`

### Step 3 — Preserve source identity, not just source text

Record enough to know what you actually reviewed: title, author, URL or DOI where applicable, version/date, retrieval information, and an exact artifact fingerprint when the stakes justify it.

The point is not metadata theater. It is being able to tell whether two people reviewed the same thing.

### Step 4 — Extract source-bounded evidence before broad synthesis

Separate what the source measured or stated from what its authors concluded and from what your project wants to infer.

Atomic evidence records are useful because they make scope mistakes easier to locate. They do not need to be YAML files. A spreadsheet, database, note system, or disciplined document can work.

### Step 5 — Keep evidence, claims, and decisions distinct

A paper being relevant does not automatically make it support your claim. A reviewer raising an objection does not automatically make the objection correct. An architecture decision inspired by prior art is not the same thing as an empirical literature claim.

Preserve those distinctions somewhere the workflow can use them.

### Step 6 — Synthesize provisional claims or decisions

Now compress. State what the evidence appears to support, with the population, intervention, comparator, outcome, level, horizon, and caveats needed for the actual question.

Do not wait for certainty that will never arrive. The important word is **provisional**.

### Step 7 — Challenge the failure you are actually worried about

Use a test for a testable property. Compare a research statement to the primary source. Use a model critic to surface objections. Use a fresh blind condition when producer framing itself is the suspected failure. Use human judgment where intent, ambiguity, or residual risk cannot be cheaply settled another way.

Reviewer prestige is not the unit. Failure coverage is.

### Step 8 — Adjudicate criticism

Do not let reviewer output silently become canonical state.

Record what the criticism was, whether it was accepted, rejected, narrowed, or deferred, and what changed because of it.

### Step 9 — Occasionally challenge evidence selection itself

This was the gap our ordinary review process missed.

Auditing whether selected evidence was interpreted fairly does not tell you whether the selection process excluded or failed to progress evidence that would change the answer.

At major synthesis boundaries, a blind or neutrally framed discovery/reclustering pass can be worth the cost.

Not every claim needs one.

### Step 10 — Preserve failures and supersession

If a run fails, keep the failure when the run itself matters. If a source, decision, or claim is superseded, preserve the old state and identify what replaced it.

This makes revision explainable instead of magical.

### Step 11 — Update affected work rather than pretending history restarted

When one upstream fact changes, identify the claims, decisions, or publication spans that actually depended on it.

The ideal is selective invalidation rather than `rerun everything because something changed`.

Our current autonomous-engine work is explicitly testing that semantic property before choosing a workflow runtime.

### Step 12 — Publish from accepted state and keep the path back

Readable prose can change order, examples, transitions, and voice. It should not silently widen an accepted claim.

A reader should be able to move from a material publication statement back toward the claim, evidence, and inspected source representation that justify it.

### Step 13 — Measure whether the method earned its cost

How many important errors did the controls catch? How much reviewer noise did they create? What human time did adjudication consume? Which checks were cheap and reliable? Which parts mostly manufactured process?

If you cannot answer perfectly, preserve `unknown` instead of inventing precision.

## Three scales of the same idea

You do not need this whole repository.

### Light

Use when the work is bounded and cheap to inspect:

- one explicit question;
- source links;
- a short list of claims;
- one targeted challenge pass;
- ordinary human judgment.

### Medium

Use when work persists across sessions or feeds meaningful decisions:

- Git or another versioned workspace;
- source/version tracking;
- atomic evidence or equivalent structured notes;
- separate claim/decision log;
- targeted model/human review;
- cheap deterministic integrity checks.

### Heavy

Use when the work itself must survive scrutiny, reruns, handoffs, or publication:

- frozen review packets;
- explicit execution provenance;
- multiple deliberately different review conditions;
- recorded adjudication;
- selective invalidation/supersession;
- publication traceability;
- prospective method-cost measurement.

The heavy version should feel expensive.

That is the warning label.

The method is not valuable because it is elaborate. It is valuable only where the extra structure catches failures that matter.

Which raises the final embarrassing question for the project:

**Did ours?**

---

# 9. Did the method earn its keep?

After arguing for inspectable, bounded, revisable AI-assisted work, this project owes the reader an uncomfortable accounting.

Did all this machinery actually help?

Sometimes.

That answer is more useful than either `yes, rigor works` or `no, this was absurd`.

## The cheap boring parts were easiest to justify

Separating sources, atomic evidence, claims, and manuscript prose made it harder for an appealing sentence to quietly become stronger than the paper underneath it.

Keeping failed frameworks and superseded decisions preserved why the argument changed.

Deterministic integrity checks caught broken references, impossible states, and ledger drift once the relevant invariant was clear.

Those checks never became truth machines. The validator can tell us that a reference resolves or a status rule is violated. It cannot decide whether a paper was interpreted fairly or whether a conclusion is substantively correct.

That narrowness is part of why the checks earned their keep.

## Kill criteria created a real exit

The original five-verb framework survived long enough to become attractive.

Writing down how it could lose meant retirement was available as a legitimate outcome rather than a branding embarrassment.

That is a process control I would keep anywhere the producer is likely to become attached to an idea.

## Heavyweight challenge earned its keep at one synthesis boundary

The clearest example is the framework-blind evidence-selection stress test.

An earlier adversarial review noticed that the project had become good at auditing reasoning **after evidence entered the corpus** without really testing how the framework might have shaped what entered the corpus in the first place.

So we scrubbed project categories from the reviewed evidence and asked one fresh condition to organize it without the framework. A separate condition searched outward from a neutral research question.

The clustering did not reveal a replacement framework.

The discovery condition mattered more. It surfaced materially relevant studies absent from the reviewed evidence set, including the Cui paper that the repository had already discovered but never progressed into reviewed evidence. Several newly surfaced papers survived primary-source checking and later changed the synthesis.

That was real value. It targeted an upstream failure the ordinary informed workflow was poorly positioned to see.

I would not run that machinery for every claim.

## The machinery created its own defects

The same experiment produced setup problems before the live run: category leakage in the blind corpus, a discovery prompt that accidentally advertised the existence of a hidden framework, a reproducibility receipt tied to mutable Git state, and a validity rule that initially mixed JSON formatting with scientific usefulness.

The project classifies those as **self-induced methodology defects**.

That accounting matters. If a twenty-step process creates four new ways to fail and then catches all four, the project has not discovered four free units of epistemic value. It has discovered maintenance.

Source-state work told the same story at larger scale. Replacing one overloaded source status with cleaner dimensions revealed that several properties did not even belong at one source-record scope. Review, mutability, supersession, publication manifestation, rights, custody, and current availability had different targets and time semantics.

The fix required more modeling, more tests, and more migration rules.

Some of that was justified. Some of it was the price of modeling the problem at that resolution.

Methodology can become its own state-management problem.

## Failed runs stayed failed

One review run exhausted its output budget before producing a valid trial. We preserved that execution as failed provenance instead of silently increasing the budget, rerunning, and rewriting history as though Attempt #1 never happened.

A later replacement run was authorized separately.

That degree of fussiness is unnecessary for ordinary exploratory work. It matters when the run itself is part of the evidence about whether the method survived challenge.

The same rule applied to model reviewers more generally. Fresh blind and informed calls caught real problems, but same-family calls remained provenance-distinct observations rather than an independent committee. Once new passes mostly repeated the same criticism, reviewer count stopped being a useful proxy for epistemic strength.

## The API bill was tiny; the method was not

The first prospectively instrumented method-cost run made another problem visible: unmeasured labor had been easy to mistake for free labor.

The project adopted a simple rule: **unknown stays unknown**.

For that instrumented run, the two planned API conditions had a contemporaneous published-list-price estimate of about **$1.48 total**. The active command bridge around the live execution was measured at **4.5 seconds**.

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

The most trustworthy conclusion of the autopsy is not that the process should become larger.

It is that the process should become **smaller wherever the failure surface lets it**.

---

# 10. What we still do not know

The project now has several conclusions it can defend more carefully than when it started.

It also has a better list of questions it cannot answer.

These are not ceremonial gaps. They would change real decisions if resolved.

## Does AI build durable capability or only assisted performance?

The current evidence is enough to reject `better with AI = durable learning` as a shortcut.

Bastani and colleagues showed students improving substantially during AI-assisted practice while one unrestricted-GPT group later performed worse than control after the tool was removed. Customer-support evidence points in another direction, with previously exposed workers appearing to retain some improved behavior when suggestions were unavailable.

What happens to analysts, developers, researchers, designers, lawyers, and other workers after months or years of systems that draft, critique, search, summarize, and increasingly perform the hard middle of the task?

The current corpus stops before that question.

## What happens when local gains become organizational redesign?

Individual and local gains are well represented. Organization-level redesign is thinner.

A worker can save time on email without a detectable broad change in measured task composition. Writers can produce higher-rated stories while the pool becomes more similar. A human can improve with AI without the combined system beating the strongest standalone actor.

Those results tell us to keep levels of analysis separate. They do not tell us what happens when a company changes staffing, approval paths, incentives, training, or job boundaries because AI is available.

## Can people learn to choose good configurations?

The evidence shows a jagged frontier: routing or selective automation can outperform routine direct assistance in some structured settings, while direct assistance produces large gains elsewhere.

What we know much less about is whether users can predict those boundaries in advance and improve that calibration over time.

The literature gives local comparisons, not a universal router.

## How much verification is enough?

We know why several shortcuts fail: reviewer count is not independence, tests are limited by their oracle, humans can inspect the wrong property, and model critics vary by failure type.

That supports property-first verification. It does not tell us the optimal budget.

For a real workflow, the useful object would be a cost curve: what does each additional deterministic check, model critic, escalation step, or human review catch, and what delay/noise does it create?

## When does externalized project memory earn its cost?

This repository makes a practical bet on keeping sources, evidence, decisions, revisions, provenance, and failures outside any one model conversation.

The failure-mode evidence gives reasons to care. It does not validate this particular remedy.

The comparison I still want is boring and important: months-long professional work using raw chat history versus rolling summaries versus retrieval over authoritative artifacts versus structured editable memory with explicit supersession.

Which improves real project outcomes? Which costs more to maintain than it saves?

## What happens when AI can produce more than humans can review?

One person can orchestrate several coding, research, or writing agents that collectively generate more material than that person can read line by line. Automated review can then generate more findings than the person can adjudicate.

The bottleneck becomes recursive.

We have evidence weakening `more agents = more safety`, plus evidence about reviewer instability, failure-specific auditing, noisy agentic state, and long delegated artifact degradation.

What is missing is the supervision curve.

How many concurrent agents can one person oversee before review quality collapses? What should be sampled? Which exceptions deserve escalation? When does automated review reduce burden, and when does it replace a pile of generated work with a pile of generated warnings?

## The field will keep moving

Exact task-performance numbers, reviewer rankings, interface comparisons, and allocation policies can age quickly as models, tools, prices, and workplace practices change.

Broader reasoning boundaries may age better.

That is why this report should be versioned, and why its strongest claims should remain traceable to the evidence state that justified them at the time.

The next research run should be pulled by a decision that needs a stronger answer, not by an empty slot in the bibliography.

---

# 11. Inspect the body

This report began with an attractive framework and an awkward authorship problem.

AI was helping us build an argument about using AI well, so we built ways for the project to attack itself.

The machinery killed the framework, exposed a source-selection/state failure inside the project, narrowed several claims, and eventually forced us to ask whether the machinery itself was worth maintaining.

That history is the point of the repository.

It does not prove the report is right.

It makes disagreement easier to locate.

Repository: **https://github.com/Artsen/ai-work-autopsy**  
Draft line: **V2 narrative draft / EDIT-0004**

## Start here depending on what you want

### I only want the conclusions

Read Sections 3–7 and the current claim summary in `research/claims/README.md`.

### I want to use the method

Read Section 8, then inspect the templates and workflow documentation under `research/` and `workflow/`.

Do not begin by copying every artifact type. Start with the light version and add machinery only when a concrete failure earns it.

### I think one empirical claim is bullshit

Start in `research/claims/`, follow the supporting EvidenceRecords in `research/evidence/`, then follow each `source_id` into `research/sources/` and the primary source representation.

If the claim is too broad, attack the claim. If the evidence record misstates the paper, attack the evidence. If the source is wrong, attack the source.

Different layers deserve different arguments.

### I think the evidence was selected to fit the story

Inspect `research/deep-research/`, `research/research-gaps.md`, and especially the framework-blind selection work under `experiments/EXP-0009/`.

That experiment exists because the project eventually realized that auditing interpretation after evidence entered the corpus did not audit the upstream selection process.

### I think the framework was killed for narrative convenience

Inspect `research/framework-kill-criteria.md`, `research/framework-autopsy-v1-final.md`, and `decisions/DEC-0009-retire-five-verb-framework.md`.

The corpse is still there.

### I think the reviewers were AI models agreeing with themselves

Inspect `reviews/`.

The repository records which calls were blind or informed, which model/configuration produced them, which runs failed, and where separate calls are explicitly treated as separate observations rather than independent evidence.

### I think the methodology is absurdly overbuilt

Good.

Read Section 9 and inspect the method-cost and failed-execution records. One of the project's explicit research questions is when rigor stops buying reliability and starts manufacturing paperwork.

### I think the validator proves less than the prose implies

Inspect `tools/research_integrity.py` and `workflow/VERIFICATION.md`.

The validator checks specified structural invariants. It does not decide whether a paper was interpreted fairly or whether a conclusion is true.

## The repository is not homework

Most work should not have 100-plus evidence records, controlled review harnesses, source-state migration dry runs, and a graveyard for murdered frameworks.

Use as much depth as the disagreement and stakes deserve.

A practitioner can stop with the field guide and the light reproduction method. A researcher can attack the evidence boundaries. Someone convinced the whole thing is AI-assisted epistemology cosplay can follow the receipts and produce a much more specific insult.

That would be progress.

One rule survived better than the framework:

> **Question yourself as hard as you question the AI.**

It does not guarantee good work.

It does make the human part of the failure surface harder to hide.

The rest is in the repo.
