# Did the autopsy earn its keep?

*V3 chapter sketch v1 — not canonical manuscript text*

By this point there is an obvious objection to the entire project:

> **John, you have built an absurd amount of machinery to discover that AI works differently on different tasks and that people should check important outputs. Congratulations on inventing management.**

Fair. The outside review that called this danger **building the Large Hadron Collider to rediscover LinkedIn** was being funny, but it hit the right nerve. A methodology can become so elaborate that it stops serving the work and starts serving the methodology.

We needed to know whether that had happened here. The answer is inconveniently mixed: some of the machinery caught things I absolutely would want caught again; some mostly caught problems created by the machinery itself; some produced value we can describe but not price honestly because we failed to measure the human cost. And some of the strongest evidence that the process was working came from the fact that it eventually told us to use **less process**.

## The cheap boring stuff won

The easiest parts of the system to defend are also the least impressive to demo. A source is not an evidence statement; an evidence statement is not a claim; a claim is not a manuscript sentence; a current artifact is not a superseded artifact; a failed run is not a successful run that merely had an awkward childhood.

Once those distinctions existed in the repository, a handful of deterministic checks became cheap and valuable. Broken references could fail CI. A claim marked `supported` could be required to have qualifying reviewed evidence. A derived index could be checked against canonical records. Historical artifacts could remain frozen while current state moved on.

None of these checks decide whether the research is correct. They stop us from becoming **mechanically inconsistent with our own stated research state**. That is less glamorous than AI judging AI with an adversarial debate council, and it is the part I would keep without much hesitation.

## The source schema tried to teach us humility twice

The source-state episode is my favorite example of methodology preventing a methodology mistake. We started with one overloaded source `status` field; then realized `reviewed`, `canonical`, and similar labels were carrying several unrelated meanings. Reviewed for identity? Reviewed for one evidence extraction? Independently checked? Published? Pinned locally? Still available online? Safe to redistribute? Current version?

So we designed a cleaner replacement with separate dimensions for review, version, artifact availability, publication, and rights. Very tidy. Then we did something that saved us from ourselves: **we tested the proposed migration without actually migrating the canonical records.**

Astra ran the read-only dry run across the live source corpus, and 49 of 77 sources still required adjudication. The important part was not the number; the unresolved cases showed that our shiny replacement was still putting facts at the wrong scope. Review can attach to a particular representation or evidence set rather than a whole source. A pinned local snapshot can coexist with an upstream mutable object. Supersession is not the opposite of immutability. Custody is not current availability. Publication type and maturity are not one enum. Rights depend on the exact artifact and intended use.

We had replaced one dumb box with five smarter dumb boxes, so we did not migrate. We redesigned again. That is the kind of failure I want a research system to permit: **the test breaks the proposed structure before the structure rewrites the data.** If implementation progress had been our success metric, we could have congratulated ourselves for migrating 77 sources into a prettier lie.

## The methodology created its own bugs

Then there is EXP-0009. The framework-blind stress test did catch substantive problems: the discovery condition surfaced materially relevant literature outside the reviewed corpus, and the clustering condition resisted another premature ontology. But preparing the experiment also created a comedy of self-inflicted complexity.

Before the live run, we caught that our supposedly blind corpus still exposed project identifiers and interpretive structure. We caught that one discovery prompt told the researcher not to infer a hidden framework, which is a pretty efficient way to announce that there is a hidden framework. We caught that the original reproducibility receipt depended on mutable Git HEAD, meaning the frozen artifact would fail its own reproduction check after the next commit. We caught that our validity rule was treating output JSON formatting as though it were the scientific result.

All four were methodology defects caused by building the methodology. The cost record therefore did **not** count them as four heroic saves; it counted them as self-induced complexity. That distinction may be the most important accounting rule in the repo. If I build a machine with twelve new failure modes and proudly detect eleven, I have not created eleven units of free reliability. I have created maintenance.

## Detecting the problem is not verifying the repair

The manuscript eventually became the best demonstration of this. Reader reviews and style audits correctly identified recurring problems: repetitive caveats, formulaic contrasts, one-sentence closers, defensive prose, weak narrative progression, a weak ending, and language that sounded unmistakably AI-produced even when every sentence was technically fine.

We edited in response. Then I read V2 and complained about repetitive AI-written rhythm, overformalized explanation, weak narrative progression, and a weak ending. The critic had been right; the edit had happened; the defect was still there.

That forces a distinction that sounds trivial until you need it:

> **Detecting a failure and verifying that the repair fixed the failure are separate jobs.**

A code review can correctly point to a bug and the patch can still be wrong. A manuscript review can correctly identify a structural problem and the revision can still feel dead. A research critic can correctly say a claim is too broad and the new sentence can overreach in another direction. A test suite can be green because nobody wrote the test for the thing the user is complaining about.

This is why I no longer take `addressed reviewer feedback` as a success state. The changed thing has to be looked at again **as the thing**, not merely checked for evidence that an edit occurred.

## Failed runs stayed failed

Another bit of fussiness I would keep only for consequential work is the project's treatment of invalid execution. At one point a planned model review exhausted its output budget before producing a valid result. The tempting move was obvious: increase the limit, rerun it, keep the good result, and forget Attempt #1 ever existed.

Instead, the failed attempt stayed failed and a replacement run was separately authorized. That sounds like laboratory cosplay until the run itself bears on reliability, retry behavior, cost, or reviewer stability. In those settings, silently replacing failure with success rewrites the evidence.

The same principle later became an engineering invariant in the semantic-ledger work: `budget_exhausted`, `iteration_exhausted`, `execution_error`, and similar outcomes must not quietly turn into `complete` because somebody wants a green dashboard. This is one place where the research methodology and the software architecture became the same problem.

## The API calls were cheap; the thinking around them was not

We eventually tried to measure methodology cost prospectively because our early records were suspiciously good at counting benefits and suspiciously bad at counting pain. EXP-0009 gives the cleanest bounded receipt: two planned API conditions completed with no automatic replacement calls, and using the pricing page captured at the time, the direct API list-price estimate was about **$1.48 total**. The active human command bridge around the live calls was timed at **4.5 seconds**.

If I stopped there, I could advertise a wildly efficient research protocol. That would be bullshit. We did not prospectively time the human reading and adjudication. We did not have a provider charge for the Astra preflight. ChatGPT product/tool usage was not converted into fake API-equivalent dollars. The experiment required setup, corpus construction, review, debugging, Git synchronization, interpretation, and later evidence intake. The model call was the cheap part; the human attention around it was largely unmeasured.

So the record says **unknown**. Not `estimated from commit timestamps`, not `probably twenty minutes`: unknown.

The broader author estimate for direct model/Astra/run spending across the weekend is **under $30**. That is useful rough context and nothing more. It is not the cost of the project, and it excludes the thing I contributed most expensively: time. AI pricing makes it easy to confuse cheap generation with cheap work; a million tokens can cost less than the hour somebody spends figuring out which 5,000 matter.

## Reviewer recursion has diminishing dignity

The same issue appeared in adversarial review. At first, each fresh critic felt like more safety; then the critics started repeating one another. Same-model blind and informed runs could be useful observations about condition effects and stochastic variation, but they were not independent votes. Running another call merely because the previous verdict was inconvenient would be indistinguishable from shopping for approval.

So we developed a stopping rule that is more social than mathematical: **if the objection is understood, accepted, and the revision only narrows the claim in the direction the critic asked, another ceremonial critic may add less value than simply checking the changed artifact.** A critic is a detector; do not ask the detector for spiritual absolution.

## What actually earned the burden

The project did not produce a clean ROI calculation for its methodology, and I am not going to fake one now. We do have stronger and weaker cases.

The **strongest keepers** are controls with low marginal burden and clear failure targets: version control, explicit source/evidence/claim separation, deterministic integrity checks, preserved supersession/failure state, and kill criteria for ideas we are likely to defend too long.

The **periodic tools** are heavier: framework-blind discovery, reclustering, elaborate frozen review conditions, provenance-rich comparison experiments. They earned their keep at a few major synthesis boundaries where selection bias or methodology validity was genuinely at stake.

The **suspect category** is ceremony that produces more artifacts without changing a decision: extra reviewers whose objections are redundant, fields nobody consumes, confidence scores with no calibration, diagrams that merely rename the current explanation, and metadata whose maintenance cost exceeds any plausible failure it catches.

That hierarchy is not a theorem. It is what this project learned by repeatedly tripping over its own equipment.

## What changed because of this

At the beginning I was attracted to maximal inspectability. If we can record it, version it, review it, hash it, test it, and preserve it, why wouldn't we? Now I would ask first: **What failure becomes meaningfully easier to catch or recover from if we add this process, and how expensive is the process relative to that failure?**

If the answer is unclear, start smaller. The goal is not the most rigorous-looking workflow; it is enough structure that consequential errors can be found, important decisions can change, and the work can survive long enough to be understood later. Everything beyond that has to earn rent, including this repository.

So after building the full autopsy table, the practical advice I would give somebody else is much lighter than the thing we built. You do not need our monster. You need a few questions that stop your own workflow from becoming confidently stupid.

---

## Draft support / revision notes — remove before publication

- Keep EXP-0009 direct API list-price estimate at ~$1.48 as contemporaneous published-list-price estimate, not billed cost.
- Keep 4.5-second human command bridge scoped to measured active pre/post command time only.
- Broad `<$30` project spend is the author's rough estimate and should never be merged into the formal EXP-0009 cost record.
- Self-induced methodology defects must remain counted as burden, not benefit.
- Verify failed-run example against exact run receipt before final narrative.
- Manuscript-review recurrence needs exact review/feedback anchors before canonical publication, though the human V2 read directly establishes that similar problems remained.
- Avoid positive-ROI language; no positive net-ROI claim is established.