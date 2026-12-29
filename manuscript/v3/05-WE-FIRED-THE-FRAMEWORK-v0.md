# We fired the framework

*V3 chapter sketch v1 — not canonical manuscript text*

The original framework lasted about as long as some seasonal retail jobs. Late Friday night, when the project was still small enough to fit in a normal human brain, the answer looked clean:

> **Choose → Ground → Collaborate → Verify → Compound**

It was a good framework in all the ways that make frameworks dangerous: five words, clear order, easy to remember, every box sounding important, and a diagram you could imagine immediately. The underlying intuition was sensible too. Decide where AI belongs, give it the right information, work with it appropriately, check what it does, and preserve what you learn so the next round improves.

I still think all five concerns matter. That is exactly why killing the framework was harder than discovering a typo. The problem was not that the words became stupid; the problem was that **the evidence stopped supporting the claim that these five things were peer stages in this order.** By Saturday evening, the framework was retired as the project's organizing model. Not renamed, not `v2'd` into six verbs; retired.

## The boxes started stealing each other's jobs

The first big fracture was collaboration. Our evidence review had already pushed us away from treating `collaboration` as something that naturally happens after choosing and grounding. Direct human-AI assistance was only one possible allocation; sometimes the relevant choice was delegation, selective automation, routing, critique, escalation, or a configuration where the AI never interacted with the human after initial task definition.

So where did `Choose` end and `Collaborate` begin? Increasingly, the answer looked like **wherever the diagram needed them to**, which is not a great sign.

State had the same problem. `Ground` sounded like the place where you supply relevant information before work begins, but persistent memory, stale assumptions, source updates, supersession, and handoffs happen throughout long-running work. Brain Swap did not fail because we forgot to `Ground` correctly at step two; project state kept changing after step two because time continued to exist.

`Compound` had absorbed some of that durable-state story, plus learning, feedback, persistence, and whatever else sounded like `make the next round better`. Now two boxes were sharing one nervous system. Verification refused to stay near the end too; we were verifying sources during intake, review packets before execution, API harnesses before trusting their experimental outputs, migrations before touching canonical data, claims before publication, and prose after editing. A check that belongs wherever the relevant failure can occur is not naturally a late-stage box.

The arrows were becoming decorative.

## Kill criteria stopped us from redefining everything until it fit

One thing saved us from the standard framework-author move of broadening every definition until criticism becomes proof of flexibility: earlier, the project had written explicit [framework kill criteria](../../research/framework-kill-criteria.md).

A framework is almost impossible to falsify if every counterexample earns a more generous definition. `Collaborate includes delegation.` `Ground includes long-term memory.` `Verify includes evaluating deployed outcomes.` `Compound includes whatever we forgot.` Congratulations, the framework now explains the entire observable universe.

The kill criteria forced a different question: **At what point are we preserving the labels rather than preserving useful distinctions?** The project-side autopsy concluded that we had crossed that point. Then we froze the evidence/claim packet and gave a critic the chance to disagree without seeing the producer's replacement proposal. The critic did not rescue the five-stage sequence either.

Those two paths were not magically independent evidence, and the blind critic did not become an oracle because it was blind. They were separate review conditions with recorded provenance that converged on the same practical decision: the original sequence was no longer a defensible top-level organizing model. That became [DEC-0009](../../decisions/DEC-0009-retire-five-verb-framework.md).

The decision is worth reading because it says exactly what died: **the five peer concerns arranged as `CHOOSE -> GROUND -> COLLABORATE -> VERIFY -> COMPOUND`.** It explicitly does **not** say collaboration, grounding, durable state, verification, or allocation are useless.

We fired the org chart. The employees stayed.

## Then we almost hired a replacement framework immediately

This is where methodology can become self-parody. Once we killed the five verbs, replacement candidates appeared almost immediately. The producer-side synthesis liked something roughly like **Allocate / State / Evaluate / Adapt**. The blind critic produced a simpler competing organization closer to **Allocate / Condition / Evaluate**.

Both were plausible. Both were cleaner than the dying five-box sequence. Neither had earned the right to become the new logo.

The disagreement was useful because it suggested the project had probably identified recurring control problems without establishing one uniquely good way to partition them. So DEC-0009 did the least satisfying thing a framework project can do: it left the replacement blank.

There was no triumphant new acronym at the end of the autopsy. That restraint is probably the reason the project did not immediately grow another tail to eat.

## We attacked the evidence organization next

Killing a framework after looking at evidence collected under that framework leaves a nasty loophole. Maybe the framework lost fairly, or maybe it had already influenced what we searched for, which studies became evidence, which gaps looked important, and how the corpus was organized. A critic can only challenge the evidence it receives; it cannot object to a paper that never entered the packet.

That became EXP-0009. We created two separate framework-blind questions instead of one vague `does a fresh AI agree with us?` ritual. The first asked what structure emerged from the reviewed corpus when the model was not shown our framework, replacement ontology, canonical claims, or framework autopsy. The second started from the research question and searched outward for relevant literature our reviewed corpus might have missed.

Those are different failure surfaces. One tests organization conditional on the corpus already selected; the other tests selection into the corpus itself. The distinction mattered.

## The blind result refused to draw us another cute diagram

The clustering result did not regenerate the five verbs. It also did not hand us a superior three- or four-box replacement. It produced fifteen blind clusters, cross-cutting relations, forced-fit warnings, and an explicit `ambiguous` judgment on whether one compact top-level ontology was warranted.

That is one of my favorite results because it is so commercially useless. Nobody wants to buy **The evidence appears layered and cross-cutting; several reasonable organizations exist; please enjoy this dependency graph.** But that is what the bounded result supported.

The [EXP-0009 adjudication](../../experiments/EXP-0009/analysis/EXP-0009-adjudication.md) says it plainly: **Do not canonize one now.** The original framework stays dead; the blind result does not get special authority just because it was blind; one clustering trial is not the True Natural Taxonomy of Human-AI Work; and the current claims are not secretly a replacement ontology because several were recoverable in the blind map.

That left us with something less elegant and more useful: **claims can overlap without needing to become stages.**

## The discovery run hurt more than the clustering run

The second EXP-0009 condition found a more practical problem: materially relevant studies existed outside the reviewed evidence corpus. We did not promote search hits straight into claims; priority candidates were checked against primary or first-party artifacts, then moved into a separate downstream evidence-intake lane.

That intake added evidence about reversing or heterogeneous worker effects, local time savings without broad task reorganization, assistance/interface design, assisted practice versus later unaided capability, individual creativity versus collective diversity, just-in-time feedback, augmentation versus synergy, and strong positive writing effects that kept the synthesis from turning into an anti-AI scrapbook.

This is where [CLM-0006](../../research/claims/CLM-0006-assisted-does-not-establish-unaided.md) and [CLM-0007](../../research/claims/CLM-0007-local-gains-do-not-establish-higher-level-improvement.md) eventually earned separate existence, while CLM-0002 and CLM-0005 were broadened and sharpened. The important methodological lesson was not `blind search is superior`; we ran one frozen discovery condition and do not know whether an ordinary informed researcher would have found the same papers during the same period.

The safer lesson is:

> **A mature internal corpus can become very good at answering questions about itself while remaining blind to what never entered it.**

That makes periodic selection-bias attacks useful at major synthesis transitions. It does not mean every sentence needs a fresh blind literature review.

## This is where the project stopped being a framework book

The five verbs were originally going to carry the report. After the autopsy, they became history. That changed the writing problem completely.

We no longer had `Chapter 1: Choose`, `Chapter 2: Ground`, `Chapter 3: Collaborate`, `Chapter 4: Verify`, `Chapter 5: Compound`. We had empirical non-equivalences and design problems that crossed one another: direct assistance is not automatically the best allocation; information existing is not reliable use; another reviewer is not automatically another defense; a passing check is not all-purpose validation; assisted performance is not durable capability; local gain is not organizational gain; effects in one task/population/setup do not automatically transfer.

That is harder to package and closer to what the evidence actually looked like. The first two manuscript versions kept trying to recover some of the lost neatness by turning the methodology itself into the spine. That is how V2 made the framework's death feel like the central event of the weekend.

It was not. It was one moment when the project successfully changed its mind. The more interesting story is the work system that made changing its mind possible, then later failed to explain itself to the human who had been steering it.

## What changed because of this

I still like frameworks; I just trust them less when they fit too early. If I were doing this again, I would use an early framework as a **searchlight, not a constitution**. Give it explicit kill criteria, keep evidence records capable of surviving the framework that organized their discovery, occasionally ask whether the corpus organizes differently without the framework labels, and occasionally ask what relevant evidence the current search language is not finding.

And when the framework loses, do not immediately punish yourself by inventing a replacement before dinner.

The point of falsifiability is not that your first idea dies dramatically. The point is that the work can continue after it does. Ours did, and once the neat five-stage answer was gone, the next research problem became harder to dodge: **what exactly are we calling success when AI helps?**

---

## Draft support / revision notes — remove before publication

- The framework retirement is a project decision/case event, not an empirical finding that stage models in general are invalid.
- DEC-0009 retired the ontology/sequence claim, not the underlying concerns.
- Do not imply the producer and blind critic were epistemically independent evidence; they were separate review conditions/paths with recorded provenance.
- EXP-0009 had one preregistered clustering trial and one discovery condition; no replication/order-sensitivity claim.
- Fifteen blind clusters / ambiguous compact ontology are historical experiment outputs, not a new canonical taxonomy.
- Keep downstream Issue #24 changes attributed to the broader omitted-evidence intake, not Cui alone.
- `searchlight, not constitution` is manuscript rhetoric, not a tested intervention.