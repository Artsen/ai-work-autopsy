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