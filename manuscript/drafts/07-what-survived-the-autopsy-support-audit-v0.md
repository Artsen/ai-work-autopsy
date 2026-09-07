# Support audit — Section 7: What survived the autopsy

Status: **producer semantic-drift / framework-smuggling audit**

Draft audited: `manuscript/drafts/07-what-survived-the-autopsy-v0.md`

## Evidence role

This section is deliberately **interpretation-heavy practitioner synthesis**.

It compresses the current seven supported claims into reader-facing questions. The questions are not new empirical claims, framework components, stages, maturity levels, or an exhaustive ontology.

Primary claim relationships:

- arrangement/configuration -> `CLM-0002`, `CLM-0005`;
- information/state control -> `CLM-0003`;
- review/check adequacy -> `CLM-0001`, `CLM-0004`;
- outcome definition/transfer -> `CLM-0005`, `CLM-0006`, `CLM-0007`;
- revision conditions -> cross-claim practitioner policy derived from keeping local results bounded and revisable, not a separately validated empirical claim.

The worked research-summary workflow is a hypothetical illustration only.

## Central synthesis

The strongest warranted practitioner synthesis is:

> Make the arrangement explicit, make relevant state inspectable, make checks accountable to the failures they can actually observe, make success claims bounded, and make local conclusions revisable.

That sentence is useful editorial compression of the claim ledger. It is not asserted as causally sufficient for competent AI work or as the uniquely correct structure of human-AI systems.

## Question-by-question audit

### What arrangement are we actually testing?

Supported by `CLM-0002` and `CLM-0005`.

The chapter preserves the relevant boundaries:

- direct assistance can work very well in bounded settings;
- selective automation/routing can be competitive or preferable in other represented settings;
- augmentation does not imply synergy;
- results from one arrangement should remain local until transfer is supported.

The recommendation to describe the arrangement and compare plausible alternatives is practitioner guidance, not a universal routing algorithm.

### What information is actually controlling the work?

Supported by `CLM-0003`, with project-method illustration from the EXP-0009/Cui progression miss.

The prose does not collapse:

- context position/use;
- distractor/noise effects;
- agentic noisy-condition degradation;
- persistent-memory state conflict;
- project source/evidence progression

into one measured mechanism.

The recommendation to distinguish current versus historical state and preserve enough provenance to trace changes is project engineering synthesis. The external evidence supports the failure boundary more directly than the exact remedy.

### What does each check really establish?

Supported by `CLM-0001` and `CLM-0004`.

The chapter correctly keeps separate:

- reviewer count / procedural separation;
- actual error/failure coverage;
- verifier type;
- verifier validity for a specific property.

AI reviewers remain useful fallible detectors. Deterministic checks remain preferred where the oracle is valid. Human review is not promoted to universal final authority.

The examples of parser/schema, executable tests, source comparison, and targeted judgment are illustrative mappings, not a validated global verifier hierarchy.

### What outcome are we calling success?

Supported by `CLM-0005`, `CLM-0006`, and `CLM-0007`.

The chapter preserves:

- assisted performance versus later unaided capability;
- individual/local outcomes versus collective/organizational outcomes;
- augmentation versus stronger alternative configurations;
- population/intervention/comparator/outcome/level/horizon boundaries.

The text applies the same scope discipline to negative results, preventing `AI harmed metric X` from silently becoming a general harm claim.

### What would make us change the local result?

This is practitioner synthesis rather than a separately validated empirical claim.

It is warranted as an anti-unfalsifiability discipline because `CLM-0005` is conditional rather than universal. The prose does not invent general thresholds for:

- acceptable defect rates;
- reviewer false-positive burden;
- stale-state failure rates;
- ROI cutoffs;
- reconfiguration timing.

Those examples remain local questions whose actual thresholds depend on task, risk, and decision context.

## Worked example audit

The research-summary workflow is explicitly hypothetical.

It illustrates how the chapter's questions can coexist in one concrete workflow:

- arrangement;
- state;
- verification;
- outcome;
- revision trigger.

It does not claim:

- that this workflow is empirically optimal;
- that every project must use source ledgers or AI reviewers;
- that these five headings are exhaustive stages;
- that the example is a validated implementation of the manuscript's thesis.

The example is therefore acceptable as a usability device rather than evidence.

## Method-overhead section

The chapter's `use as much machinery as the problem earns` section is grounded in project history and EXP-0001-style method-cost lessons.

Preserved boundaries:

- provenance, atomic evidence, blind review, and integrity checks helped this project in identifiable ways;
- the project also created source-state complexity and historical-audit/live-state bugs;
- this single project does not establish a universal cost curve or process threshold;
- no numeric rule determines when a workflow deserves heavy machinery.

`Machinery earns its keep when it resolves a failure expensive enough to care about` is risk-engineering guidance, not a measured universal law.

## Framework-smuggling audit

### Does the draft use a fixed box count as authority?

No.

The chapter contains five question-shaped sections, but the opening explicitly says they are non-exhaustive and unordered. No acronym, branded name, arrows, maturity ladder, canonical box count, or universal sequence is introduced.

### Does the draft imply the five questions are causally sufficient?

No.

The text never says answering them guarantees competent AI work.

### Does the draft imply every task needs all five?

No.

It explicitly says a small disposable chatbot task may need almost none of this machinery.

### Does the draft back-project the questions into the evidence ledger?

No.

The final synthesis is labeled practitioner synthesis built from the supported claims.

### Is `revision` becoming a hidden fifth canonical component?

No, but this is the highest-risk edge.

Revision conditions are presented as a discipline for keeping local conditional results falsifiable. They should remain a manuscript/practice recommendation rather than becoming `CLM-0008` or a branded `Adapt` stage absent new evidence.

### Does the worked example accidentally establish a sequence?

No.

The example is written in an order for readability, but the section does not claim that arrangement -> state -> verification -> outcome -> revision is a mandatory execution order.

## Humanizer / voice audit

The draft was written under the revised `VOICE.md` rules.

Positive changes relative to the earlier bundle:

- fewer repeated `not X, but Y` defenses;
- caveats are mostly consolidated near the claim they bound;
- the affirmative practitioner rule generally appears before defensive scope language;
- jokes are sparse and tied to a substantive point;
- no repeated consultant/LinkedIn/framework joke template;
- short paragraphs remain, but the cadence is less mechanically uniform.

One repeated rhetorical form remains intentional: the section headings are questions. That is an editorial navigation choice and not an AI-writing tell by itself.

## Positive-evidence balance

Controlled.

The draft explicitly preserves that direct AI assistance can work well and says a successful direct-assistance workflow does not need to be routed around merely to demonstrate methodological sophistication.

The section therefore reads as anti-overclaim / pro-local testing, not anti-AI.

## Audit result

**PASS.**

Section 7 provides practical synthesis without crossing the current evidence boundary or canonizing a replacement framework.

The main residual risk is reader perception: five recurring questions could still *feel* like a framework despite the non-exhaustive/unordered boundary. That is a reader-comprehension question, not a support failure.

After merge, one fresh zero-context reader over Sections 0–7 is justified specifically to test whether the full first-half manuscript now reads as a coherent argument or as a disguised replacement framework. One call is enough; no informed duplicate is warranted.
