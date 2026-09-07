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