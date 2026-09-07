# We fired the framework

*V3 chapter sketch v0 — not canonical manuscript text*

The original framework lasted about as long as some seasonal retail jobs.

Late Friday night, when the project was still small enough to fit in a normal human brain, the answer looked clean:

> **Choose → Ground → Collaborate → Verify → Compound**

It was a good framework in all the ways that make frameworks dangerous.

Five words.

Clear order.

Easy to remember.

Each box sounded important.

You could imagine a diagram immediately, which is usually the moment a concept begins applying for keynote slots.

The underlying intuition was sensible. Decide where AI belongs. Give it the right information. Work with it appropriately. Check what it does. Preserve what you learn so the next round improves.

I still believe all five concerns matter.

That is exactly why killing the framework was harder than discovering a typo.

The problem was not that the words became stupid.

The problem was that **the evidence stopped supporting the claim that these five things were peer stages in this order.**

By Saturday evening, the framework was retired as the project's organizing model.

Not renamed.

Not `v2'd` into six verbs.

Retired.

## The boxes started stealing each other's jobs

The first big fracture was collaboration.

Our own evidence review had already pushed us away from `collaboration` as something that always happens after choosing and grounding. Direct human-AI assistance was only one possible allocation. Sometimes the relevant choice was delegation. Sometimes selective automation. Sometimes routing. Sometimes a model critic. Sometimes a human with an AI prediction. Sometimes the AI never needed to interact with the human at all after the initial task definition.

So where did `Choose` end and `Collaborate` begin?

The answer increasingly looked like: **wherever the diagram needed them to.**

That is not a great sign.

State had the same problem.

`Ground` sounded like the place where you supply relevant information before work begins.

But persistent memory, stale assumptions, source updates, supersession, and handoffs happen throughout long-running work. The Brain Swap did not fail because we forgot to `Ground` correctly at step two. Project state kept changing after step two because time continued to exist.

`Compound` had absorbed some of that durable-state story, plus learning, feedback, persistence, and whatever else sounded like `make the next round better`.

Now two boxes were sharing one nervous system.

Verification refused to stay near the end too.

We were verifying sources during research intake, review packets before execution, API harnesses before trusting their experimental outputs, migrations before touching canonical data, claims before publication, and prose after editing.

A check that belongs wherever the relevant failure can occur is not naturally a late-stage box.

The arrows were becoming decorative.

## We had written kill criteria before we needed them

One thing saved us from the standard framework-author move of broadening every definition until criticism became proof of flexibility.

Earlier, the project had written explicit [framework kill criteria](../../research/framework-kill-criteria.md).

That turned out to be one of the smarter bits of bureaucracy we created.

A framework is almost impossible to falsify if every counterexample earns a more generous definition.

`Collaborate includes delegation.`

`Ground includes long-term memory.`

`Verify includes evaluating deployed outcomes.`

`Compound includes whatever we forgot.`

Congratulations. The framework now explains the entire observable universe.

The kill criteria forced a different question:

> **At what point are we preserving the labels rather than preserving useful distinctions?**

The project-side autopsy concluded that we had crossed that point.

Then we froze the evidence/claim packet and gave a critic the chance to disagree without seeing the producer's replacement proposal.

The critic did not rescue the five-stage sequence either.

Both paths converged on the same negative result: the original framework was no longer a defensible top-level ontology for the work.

That became [DEC-0009](../../decisions/DEC-0009-retire-five-verb-framework.md).

The decision is worth reading because it says exactly what died:

> **the five peer concerns arranged as `CHOOSE -> GROUND -> COLLABORATE -> VERIFY -> COMPOUND`.**

It explicitly does **not** say collaboration, grounding, durable state, verification, or allocation are useless.

We fired the org chart.

The employees stayed.

## Then we almost hired a replacement framework immediately

This is the part where methodology can become self-parody if you are not careful.

Once we killed the five verbs, we had replacement candidates almost immediately.

The producer-side synthesis liked something roughly like:

> **Allocate / State / Evaluate / Adapt**

The blind critic produced a simpler competing organization closer to:

> **Allocate / Condition / Evaluate**

Both were plausible.

Both were cleaner than the dying five-box sequence.

And neither had earned the right to become the new logo.

The disagreement was useful. It showed that the project had probably identified recurring control problems without establishing one uniquely good way to partition them.

So DEC-0009 did the least satisfying thing a framework project can do:

**it left the replacement blank.**

There was no triumphant new acronym at the end of the autopsy.

That restraint is probably the reason the project did not immediately grow another tail to eat.

## We attacked the evidence organization next

Killing a framework after looking at evidence that had already been collected under that framework leaves a nasty loophole.

Maybe the framework lost fairly.

Or maybe it had already influenced what we searched for, which studies became evidence, which gaps looked important, and how the corpus was organized.

A critic can only challenge the evidence it receives.

It cannot object to a paper that never entered the packet.

That became EXP-0009.

We created two separate framework-blind questions instead of one vague `does a fresh AI agree with us?` ritual.

The first asked:

> given the reviewed evidence corpus, what structure emerges if the model is not shown our framework, replacement ontology, canonical claims, or framework autopsy?

The second asked:

> starting from the research question rather than our framework vocabulary, what relevant literature does a fresh web-enabled researcher find that our reviewed corpus missed?

Those are different failure surfaces.

One tests **organization conditional on the corpus we already selected**.

The other tests **selection into the corpus itself**.

The distinction mattered.

## The blind result refused to draw us another cute diagram

The clustering result did not regenerate the five verbs.

It also did not hand us a superior three- or four-box replacement.

It produced fifteen blind clusters, cross-cutting relations, forced-fit warnings, and an explicit `ambiguous` judgment on whether one compact top-level ontology was warranted.

That is one of my favorite results in the project because it is so commercially useless.

Nobody wants to buy:

> **The evidence appears layered and cross-cutting; several reasonable organizations exist; please enjoy this dependency graph.**

But that is what the bounded result supported.

The [EXP-0009 adjudication](../../experiments/EXP-0009/analysis/EXP-0009-adjudication.md) says it plainly:

> **Do not canonize one now.**

The original framework stays dead. The blind result does not get special authority just because it was blind. One clustering trial is not the True Natural Taxonomy of Human-AI Work. And the five current claims are not secretly a replacement ontology merely because several of them were recoverable in the blind map.

That left us with something less elegant and more useful:

**claims can overlap without needing to become stages.**

## The discovery run hurt more than the clustering run

The second EXP-0009 condition found a more practical problem.

The fresh search surfaced multiple studies materially relevant to the research question that were not in the reviewed evidence corpus.

Not every new paper mattered.

A source found by search does not become evidence by divine right.

We verified priority candidates against primary or first-party artifacts, then opened a separate downstream evidence-intake lane instead of rewriting claims directly from search results.

That intake eventually added evidence about:

- reversing/heterogeneous worker effects in entrepreneurship;
- local time savings without broad task reorganization;
- assistance/interface design;
- assisted practice versus later unaided capability;
- individual creativity versus collective diversity;
- just-in-time feedback;
- augmentation versus synergy;
- and strong positive writing effects that helped keep the synthesis from becoming an anti-AI scrapbook.

That is where [CLM-0006](../../research/claims/CLM-0006-assisted-performance-is-not-durable-capability.md) and [CLM-0007](../../research/claims/CLM-0007-local-gain-is-not-system-gain.md) eventually earned separate existence, while CLM-0002 and CLM-0005 were broadened and sharpened.

The important methodological lesson was not `blind search is superior`.

We did one frozen discovery condition. We do not know whether an ordinary informed researcher would have found the same papers during the same period.

The safe lesson is:

> **A mature internal corpus can become very good at answering questions about itself while remaining blind to what never entered it.**

That makes periodic selection-bias attacks useful at major synthesis transitions.

It does not mean every sentence needs a fresh blind literature review.

## This is the point where the project stopped being a framework book

The five verbs were originally going to carry the report.

After the autopsy, they became history.

That changed the writing problem completely.

We no longer had:

> Chapter 1: Choose
>
> Chapter 2: Ground
>
> Chapter 3: Collaborate
>
> Chapter 4: Verify
>
> Chapter 5: Compound

We had a pile of empirical non-equivalences and design problems that crossed each other:

- direct assistance is not automatically the best allocation;
- information existing is not reliable use;
- another reviewer is not automatically another defense;
- a passing check is not all-purpose validation;
- assisted performance is not durable capability;
- local gain is not system gain;
- effects in one task/population/setup do not automatically transfer.

That is harder to package.

It is also closer to what the evidence actually looked like.

The first two manuscript versions kept trying to recover some of the lost neatness by turning the methodology itself into the spine.

That is how we ended up with V2 making the framework's death feel like the central event of the weekend.

It was not.

It was one moment when the project successfully changed its mind.

The more interesting story is the work system that made changing its mind possible, then later failed to explain itself to the human who had been steering it.

## What changed because of this

I still like frameworks.

I just trust them less when they fit too early.

If I were doing this again, I would use an early framework as a **searchlight**, not a constitution.

Give it explicit kill criteria.

Keep evidence records capable of surviving the framework that organized their discovery.

Occasionally ask whether the corpus organizes differently without the framework labels.

Occasionally ask what relevant evidence the current search language is not finding.

And when the framework loses, do not immediately punish yourself by inventing a replacement before dinner.

The point of falsifiability is not that your first idea dies dramatically.

The point is that the work can continue after it does.

Ours did.

And once the neat five-stage answer was gone, the next research problem became harder to dodge:

**what exactly are we calling success when AI helps?**

Because `the output got better` turned out to hide another set of very different outcomes.

---

## Draft support / revision notes — remove before publication

- The framework retirement is a project decision/case event, not an empirical finding that stage models in general are invalid.
- Say once, clearly: DEC-0009 retired the ontology/sequence claim, not the underlying concerns.
- Do not imply the producer and blind critic were epistemically independent evidence; they were separate review conditions/paths with recorded provenance.
- EXP-0009 had one preregistered clustering trial and one discovery condition; no replication/order-sensitivity claim.
- Fifteen blind clusters / ambiguous compact ontology are historical experiment outputs, not a new canonical taxonomy.
- Verify current file names for CLM-0006/0007 before canonical links; paths may differ.
- Keep downstream Issue #24 changes attributed to the broader omitted-evidence intake, not Cui alone.
- `searchlight, not constitution` is manuscript rhetoric, not a tested intervention.
- Consider shortening the list of omitted-literature themes in final prose once the outcome chapter carries the evidence in detail.