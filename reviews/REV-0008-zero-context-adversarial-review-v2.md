# REV-0008 — Second zero-context adversarial repository review

```yaml
id: REV-0008
status: complete
subject: "repository-wide review of Artsen/ai-work-autopsy"
reviewer: "external AI agent; exact model not recorded"
independent: partial
reviewed_at: "2026-09-05"
result: "positive overall; material revisions/follow-ups identified"
context_exposure: >
  The reviewer was given only the repository URL and a zero-context adversarial-review prompt, then inspected the private
  repository. During that inspection it saw the current framework-autopsy branch and therefore the producer's emerging
  framework hypothesis. The reviewer explicitly states that it formed most of its broader critique before opening REV-0001,
  but this run is not blind to the current framework-autopsy reasoning and must not be used as the EXP-0007 blind critic.
```

## Prompt

> Review my newest repo private GitHub (https://github.com/Artsen/ai-work-autopsy). With zero context and fresh eyes, give me your honest feedback regarding what I’m doing there. Take on a few different adversarial roles and critique deeply.
>
> Things to ask yourself:
>
> - Does it makes sense?
> - What do I think about the process?
> - What do I think about how its being done?
> - Is this interesting?
> - Do I think others will find it interesting?
> - etc...

## Raw response

# Overall verdict

Yes, it makes sense. Yes, I think it is genuinely interesting. And yes, I think there is something here that other people would care about.

But after reading the actual repository rather than taking the framing at face value, I think the **most interesting thing you are building is slightly different from what the project initially appears to be**.

The five-part AI-work framework is not the star.

The star is the **instrumented autopsy of AI-assisted intellectual work itself**: a project in which sources become atomic evidence, evidence becomes attackable claims, claims preserve counterevidence and provenance, AI reviewers are treated as fallible instruments, decisions are versioned, the methodology measures its own overhead, and the framework is allowed to die when the evidence stops fitting it. The README is already moving toward that framing, explicitly describing the repo as report + receipts + reference implementation rather than merely a framework.

That is considerably more interesting to me than:

> Choose → Ground → Collaborate → Verify → Compound

In fact, I think the project gets **more credible and more interesting every time one of those five words gets wounded.**

And that is now actually happening.

Your current framework-autopsy branch concludes that the arrow-chain should probably die, `COLLABORATE` should be demoted into allocation, `GROUND` and part of `COMPOUND` collide around state, and a cleaner four-concern ontology may be emerging—but explicitly refuses to accept that replacement merely because it looks cleaner.

That was the moment where I went from:

> “This is a very elaborate AI-workflow framework.”

to:

> **“Oh. This is an empirical diary of someone repeatedly discovering that their intuitively sensible AI methodology was wrong in specific ways.”**

That second thing is much stronger.

## My rough scorecard

| Dimension | My read |
| --- | --- |
| Core idea | **9/10** |
| Current repo architecture | **8/10** |
| Methodological discipline | **7.5/10** |
| Novelty of the five verbs | **4/10** |
| Novelty/interest of the whole autopsy apparatus | **8.5/10** |
| Accessibility to a normal practitioner today | **4.5/10** |
| Potential as a public artifact | **9/10** |
| Risk of disappearing up its own methodological ass | **High, but actively controlled** |

That last line is not a joke critique. It is the central threat to the project.

---

# What I think you are actually doing

The project asks a good question:

> What does competent AI-assisted knowledge work look like when we judge the work rather than the prompt?

And it makes a stronger underlying argument: prompting is merely an interface skill; the real competency is managing the surrounding human/AI system—allocation, state, evidence, verification, revision, memory, measurement, etc.

I buy that distinction.

More importantly, you aren't merely writing an essay saying this.

You've made the research itself structurally inspectable:

**source → atomic evidence → claim → eventual manuscript**

That is an excellent abstraction.

The EVD design in particular is unusually good. You explicitly separate what the source says, what it actually measured, what the authors think it means, and what *you* want to use it to argue. You also make the record carry caveats and `does_not_show`, rather than making caveats something somebody remembers to sprinkle into prose later.

That solves a very real research/synthesis failure mode:

> “Here is a paper whose abstract feels vaguely supportive of my point; citation inserted; intellectual responsibility discharged.”

Your system does not allow that nearly as easily.

And the claim records then add another important boundary: the claim has to expose scope, evidence, counterevidence, assumptions, wording risks, what would change your mind, synthesis provenance, and review provenance.

That architecture makes sense.

---

# Adversarial role #1: skeptical academic / methodologist

This person is going to like your discipline and then try to murder the epistemology.

Their strongest criticism would be:

**You have built an excellent system for auditing the reasoning that happens *after evidence enters the system*. You have not yet solved the bias involved in deciding what evidence gets into the system in the first place.**

This is important.

A “blind critic” who receives a frozen candidate claim and a neutral-looking packet can tell you:

> This claim overstates these six EVDs.

Great.

It cannot tell you:

> You selected the wrong six papers.

or:

> There are fourteen contrary studies you never discovered because your literature search inherited your framework.

That is a different independence problem.

Your literature map is still substantially organized around the original `CHOOSE / GROUND / COLLABORATE / VERIFY / COMPOUND` ontology. To your credit, it openly marks where evidence is weak and even says some ideas may merely “sound right because we want them to be right.”

But the initial ontology can still influence:

**search terms → source selection → EVD extraction → research gaps → synthesis → framework evaluation.**

Your framework kill criteria protect against *downstream* goalpost moving remarkably well.

They don't completely protect against **upstream ontology-induced sampling**.

A very strong future stress test would therefore be framework-blind synthesis: give a reviewer a representative pile of EVDs without telling them about the five verbs and ask them to cluster the evidence into useful control problems from scratch.

If they independently derive something resembling your eventual model, that is substantially more impressive.

If they produce an entirely different ontology, even better—you learned something.

---

# The “supported / medium confidence” problem

This is one of the biggest new criticisms I have.

Right now all five completed claims are:

**supported / medium confidence.**

And I understand how you got there. They were narrowed, criticized, rewritten, scoped, and caveated. CLM-0005 is a good example: it very carefully avoids claiming a universal allocation rule and explicitly distinguishes the empirical heterogeneity from your practitioner-level “test, measure, revise” discipline.

But:

**What is “medium”?**

I don't see a calibrated rule.

Is medium determined by number of studies? Independence? Directness? Study design? Replication? External validity? Temporal stability? Evidence heterogeneity? Model generation? Reviewer agreement?

Right now `medium` looks like a disciplined editorial judgment dressed in the visual language of measurement.

That's dangerous because your project is otherwise unusually careful about exactly this class of thing.

I would either operationalize confidence into explicit dimensions or become much less enthusiastic about the low/medium/high field.

For example, a claim could separately have:

**directness, evidence quality, independence, consistency, generalizability, temporal stability.**

Then you don't need one magic scalar pretending to summarize six different epistemic properties.

The same applies somewhat to `supported`.

I would repeatedly phrase this publicly as:

> **supported at its current wording and scope by the currently reviewed corpus**

rather than allowing `supported` to visually mutate into:

> scientifically established.

---

# Adversarial role #2: hostile AI skeptic

This is the person most likely to say:

> “Cool. You used AI to investigate whether using AI is good, used AI to extract the evidence, used AI to formulate the claims, used AI to criticize the claims, then used AI to decide whether the AI criticism was valid. What a fucking surprise that AI Work Autopsy concludes sophisticated AI use is useful.”

This is not a stupid objection.

Your repo anticipates it better than most projects would.

`DEC-0006` explicitly recognizes that seven AI-produced artifacts can still represent **one epistemic event wearing seven costumes**, and your provenance schema records model, run, context exposure, and reviewer configuration instead of equating another chat window with independence.

`EXP-0002` is also admirably restrained. You ran blind/informed reviewer conditions and then explicitly refused to pretend the pilot demonstrated a causal context effect. You even shifted the interesting future variable from fuzzy “independence” toward measurable **marginal error-detection value**.

That's good science-adjacent behavior.

But the skeptic still has one card you haven't taken away:

**Most of the adjudication still ultimately returns to the project that generated the hypothesis.**

Eventually, I would want some genuinely outside judgment—not because humans are epistemically holy, but because different people bring different incentives, intuitions, domain knowledge, annoyance thresholds, and ways of misunderstanding things.

A skeptical researcher trying to prove the methodology is overbuilt would be more valuable than your ninth cooperative AI reviewer.

---

# Adversarial role #3: reliability / systems engineer

This person is probably going to love the repo.

The transition from “we have a lot of Markdown records” to “this has secretly become a graph database, so enforce the parts whose oracle is actually deterministic” is exactly the right instinct.

I especially like that the integrity engine explicitly refuses to answer semantic questions it cannot actually know. It checks referential integrity, status rules and structural invariants without pretending CI can decide whether a paper was interpreted fairly or a claim is true.

And you are dogfooding it: the workflow runs tests plus ledger validation in CI.

But I found several places where the implementation is now weaker than the conceptual model.

A `supported` claim is structurally required to have `supporting_evidence`, but the validator does **not** appear to require those referenced EVDs to be in an acceptable evidentiary state. A supported claim could point at EVDs that are merely `extracted`, `disputed`, or even `superseded` and still satisfy that particular gate.

Likewise, accepted decisions have source/evidence state gates, but I do not see an equivalent status gate on `related_claims`: the relationship's type is checked, but an accepted DEC could theoretically depend on a proposed or rejected CLM without that itself becoming an integrity failure.

The tests reflect the same current boundary: they cover things such as broken source references, weak source state for accepted decisions, index synchronization, derived backlinks and field evidence—but not those two cases.

There is also a gap between recording a fingerprint and validating a fingerprint. The conceptual design wants source-version mismatch detection; the current engine mostly surfaces missing fingerprint/hash debt rather than proving that an EVD's recorded fingerprint still matches its source artifact.

None of these are architectural disasters.

They're actually good signs: **your executable model is now becoming precise enough that it exposes the next class of invariants worth encoding.**

Longer term, I would also stop letting the schemas exist partly in prose templates and partly in Python constants. Once the format stabilizes, one canonical schema should drive both validation and human documentation.

And eventually `EXP`, `REV`, and GAP-like records probably deserve machine-readable participation in the graph too. You've already made them semantically first-class even if the validator doesn't know that yet.

---

# Adversarial role #4: “This is research theater”

This is the most dangerous critic because sometimes they will be right.

You can absolutely construct a methodology with:

provenance records, frozen stimuli, EVD IDs, decision records, blind reviewers, context packs, CI validators, experimental run logs, kill criteria, status enums, confidence fields...

…and merely produce a highly organized pile of obvious statements.

You are aware of this. EXP-0001 literally asks whether the autopsy machinery earns its keep, compares it against a simpler research workflow, and gives itself kill conditions.

Excellent.

But **you aren't actually measuring the main cost well enough yet.**

The CLM-0005 cost record says focused claim-synthesis time is unavailable, external-review focused time is unavailable, synchronization time is unavailable, and token/model cost is unavailable. What you can reliably report is roughly one external call and one user copy/paste, plus what defects were found.

That means the experiment currently has much better instrumentation for:

> “What did this process catch?”

than:

> “What did this process cost?”

And the entire experiment hinges on that ratio.

This is where I would become unusually quantitative.

If this method eventually consumes six hours to produce a claim whose final content is:

> AI effects differ by context, so measure your own outcomes.

then the skeptic is allowed to laugh.

Even if every citation is immaculate.

Conversely, if the structured process takes 2.3× longer during synthesis but later cuts retrieval time by 90%, catches materially wrong generalizations, prevents stale-state errors, and makes revision dramatically cheaper six months later?

Now you have something.

You need those numbers.

---

# Adversarial role #5: busy practitioner

This person opens the public repo and says:

> “Okay man, I have a job.”

This is currently your weakest audience.

The research architecture is substantially more mature than the **adoption architecture**.

You understand your own graph because you watched it form.

A stranger gets EVDs, CLMs, DECs, REVs, EXPs, deep-research packets, provenance, framework kill criteria, context packs and integrity tooling.

That is fascinating to somebody like me.

Most practitioners are gone.

The eventual public-facing artifact needs progressive disclosure.

The reader should be able to understand the useful part without first learning your internal epistemology database.

I think the public project eventually needs three conceptual depths:

**“Give me the idea in five minutes.”**

**“Show me one real autopsy end-to-end.”**

**“Okay, I'm a freak too. Show me all the machinery.”**

Right now you are building depth three extremely well.

The report presumably solves much of this, but I would make sure the repo itself has that staircase too.

---

# Is the idea novel?

The individual primitives are not.

Research compendia, provenance, executable research artifacts, versioned evidence, and CI-backed reproducibility have a substantial history. Research-compendium practice already emphasizes packaging code/data/prose/provenance and mechanically rebuilding or validating artifacts.

There is even a very recent adjacent project called **Executable Claim Provenance** that links claims in agent-generated ML research artifacts to executable evidence and rejects unsupported claims using deterministic/adversarial suites.

So I would **not** sell this as:

> Nobody has ever thought to track evidence provenance for AI-generated research!

They absolutely have.

What feels much more distinctive is the combination:

**a practitioner uses AI to conduct a substantial project about AI-assisted work, exposes the machinery and mistakes, treats the repo itself as an experimental subject, measures reviewer configurations and process overhead, lets the organizing framework mutate under evidence, and eventually publishes both conclusions and failure history.**

That is a different product.

It's part research compendium, part methods experiment, part case study, part lab notebook, part technical zine.

And the zine voice is useful here. It gives you a way to make methodological material readable without turning it into LinkedIn AI-consultant sludge. Your voice guide also correctly forbids style rewrites from silently increasing factual authority.

---

# The five-verb framework

I would not be precious about it at all.

And apparently neither is the repo anymore.

That is good.

My initial reaction to:

**Choose → Ground → Collaborate → Verify → Compound**

was:

> Sensible. Memorable. Also suspiciously capable of describing almost anything good.

Your own kill criteria identify exactly that tautology risk.

After looking at the five claims, I don't think the chain survives.

Your current producer autopsy reaches essentially the same conclusion and I think it is directionally right: allocation is iterative, collaboration is an allocation mode, state crosses temporal boundaries, verification happens throughout, and `compound` is hiding two different ideas.

But there is an important meta-warning:

**Do not immediately replace one suspiciously elegant framework with another suspiciously elegant framework.**

`ALLOCATE / STATE / EVALUATE / ADAPT` is cleaner.

That fact has almost zero evidentiary value.

Fortunately, your draft says exactly that.

The best outcome may ultimately be that there isn't one universal four/five-stage AI-work framework.

You may discover that the actual contribution is a collection of **control surfaces and failure classes** rather than a process diagram.

I'd be completely comfortable with that outcome.

Maybe more comfortable.

---

# The thing I most want to see

I want the graveyard.

Not performative “look how humble I am” mistakes.

I mean genuinely consequential things that looked good, had evidence assembled behind them, and then died.

The current framework autopsy is beginning to produce that.

That's gold.

Because every AI-methodology author tells me their framework works.

Very few give me Git history showing:

> We believed X.
> We operationalized X.
> We went looking.
> The evidence wouldn't cooperate.
> We tried to save X.
> That made X meaningless.
> So here's its corpse.

**That is AI Work Autopsy.**

The name suddenly earns itself.

If the end result contains four pristine principles that were all eventually `supported: medium`, it will feel suspiciously curated.

If it contains an actual evolutionary tree of bad hypotheses, narrowed hypotheses, dead framework components, false starts, AI errors, human errors, unnecessary review rituals, and mechanisms that paid for themselves?

I would read that.

---

# One distinction I would make much more explicit: auditability vs reproducibility

The repo can become extremely **auditable**.

That doesn't necessarily make every AI-assisted step reproducible.

A pinned source artifact with a hash can be reproduced exactly.

A deterministic validator can be rerun.

An LLM critic from “GPT-5.6 High, fresh temporary chat” may not be exactly replayable later—even with the same visible prompt—because the serving environment, model snapshot, system behavior and sampling may not be frozen.

CLM-0005 itself has provenance like “current ChatGPT project conversation; no stable exported run ID recorded.”

That's fine if you say what guarantee you actually provide:

**traceable / inspectable / auditable / approximately replayable**

rather than implying byte-for-byte experimental reproducibility where it isn't technically available.

---

# What I would change next

If I owned this repo, my next priorities would be:

1. **Define or dismantle `confidence`.** Either operationalize low/medium/high or replace it with several explicit evidence-strength dimensions.
2. **Add an upstream-selection adversary.** Have someone/model independently search for missing evidence or cluster an EVD corpus without seeing your framework, rather than only criticizing synthesis from your chosen packet.
3. **Make EXP-0001 actually measure cost.** Focused labor time, review time, model cost where available, false-positive burden, later retrieval savings, rework avoided—not merely call counts.
4. **Close the integrity gaps.** Gate supported CLMs against EVD states; gate accepted DEC→CLM references; compare fingerprints rather than merely recording them; gradually bring REV/EXP/GAP state into the executable graph.
5. **Build one canonical end-to-end worked example.** A reader should be able to follow one ugly initial idea through source discovery → EVDs → bad claim → critics → revision/rejection → manuscript text.
6. **Create a minimum-viable version of the methodology.** Show what somebody should actually adopt on Tuesday afternoon versus what is only worth doing for high-risk or long-running work.
7. **Preserve corpses.** Rejected claims, killed framework components, review steps that proved economically useless, and hypotheses that could not earn support should be first-class outcomes.

That is my one priority list; nearly everything else is polish.

---

# Will other people find this interesting?

**AI researchers / evaluation people:** yes, especially the reviewer-provenance, context-contamination, verification and evidence-boundary material.

**People doing serious AI-assisted coding/research/writing:** yes, potentially very much so.

**Knowledge-management / agent-memory people:** yes, particularly if GAP-007 produces something interesting. You correctly admit that the repo's externalized memory architecture is currently a field hypothesis rather than proof.

**AI skeptics:** possibly, because you are giving them unusually good ammunition against your own position.

**General ChatGPT users:** probably not in its present form.

**The AI LinkedIn thought-leadership crowd:** some will probably steal four nouns from it and make a carousel, which is a kind of success I suppose.

---

# The strongest sign that this project is healthy

I formed most of this critique **before** opening your existing `REV-0001-zero-context-adversarial-review`.

Only afterward did I read it.

That earlier review had already independently identified several of the same structural threats: the five-part framework becoming too broad, Markdown becoming an implicit database, false AI-review independence, reproducibility/version weakness, the process being more novel than the five verbs, and methodological rigor turning into elaborate procrastination.

More importantly, I can see that the repository **actually responded** to those criticisms.

It didn't merely add an “Acknowledged limitations” section.

It built kill criteria. It built integrity tooling. It introduced review provenance. It started measuring external-review burden. It changed review protocols. And now the original framework itself is on the operating table.

That's probably the single strongest thing I can say about the project:

> **The repository demonstrates a capacity to change its own rules when its own evidence makes those rules look stupid.**

That's the behavior your eventual report is supposed to advocate.

You are already producing it as an artifact.

---

## One final meta-point

**Do not use this response as the blind critic for EXP-0007.**

I saw `research/framework-autopsy-v1.md` and therefore know the producer's emerging `ALLOCATE / STATE / EVALUATE / ADAPT` hypothesis. Your frozen EXP-0007 packet deliberately hides that material from the external critic, correctly.

For the broader repository review, though, I intentionally formed my critique before reading your prior `REV-0001`, which is why the independent convergence there is meaningful.

My shortest possible characterization of the repo is:

> **AI Work Autopsy is currently more interesting as an experiment in building inspectable, self-correcting AI-assisted knowledge work than as a report about how to use AI.**
>
> **Lean into that.**

That is the project I would want to see finished.
