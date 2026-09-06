# Framework-smuggling check V0

Status: **editorial architecture check**

Question: does the current manuscript architecture quietly recreate a replacement framework after the project explicitly declined to canonize one?

## Test

A reader-facing grouping is acting like a framework if the manuscript starts implying that the grouping is one or more of the following:

- exhaustive — these are *the* complete components of competent AI work;
- ordered — one concern naturally comes before or after another;
- maturity-bearing — more components / later components mean more advanced practice;
- causally sufficient — satisfying the list should reliably produce good outcomes;
- mutually exclusive — each problem belongs in one box;
- stable across domains — the same decomposition should hold regardless of task, population, tool, outcome, or horizon;
- empirically discovered as a single latent structure — the corpus itself clearly regenerated this exact organization.

## Candidate manuscript structure under test

The current outline uses four recurring editorial tensions in `claim-map-v0.md`:

1. Who or what should do the work?
2. What information is actually controlling the work?
3. What does the check really establish?
4. What outcome did we actually improve?

It also proposes a practitioner-synthesis section built from questions/operating disciplines.

## Findings

### Exhaustiveness

**Pass with warning.**

The current documents explicitly call the four tensions editorial groupings and allow claims to appear in multiple groups. No claim says these are the exhaustive dimensions of competent AI-assisted work.

Risk: manuscript prose could later start saying `there are four things you must manage` because that reads cleanly.

Guardrail: use language such as `recurring tensions in this corpus` or `questions that survived this project`, not `the four components of AI fluency`.

### Ordering / maturity

**Pass.**

The outline is chapter-ordered for explanation, not workflow order. The claim map explicitly rejects a sequence or maturity model.

Guardrail: do not add arrows, numbered process diagrams, or `first/then/finally` language to the practitioner synthesis unless the statement is locally descriptive rather than ontological.

### Causal sufficiency

**Pass with warning.**

The current synthesis says to make choices/properties/outcomes explicit and revisable. It does not claim that doing so guarantees superior performance.

Risk: `what survived the autopsy` could become a prescriptive checklist that implies success if followed.

Guardrail: present the questions as ways to expose assumptions and failure surfaces, not as a recipe whose completion certifies good work.

### Mutual exclusivity

**Pass.**

The current map explicitly allows overlap. CLM-0005 crosses configuration and outcome sections; CLM-0001 sits inside verification while also creating a distinct independence problem; CLM-0006/0007 overlap with conditionality without collapsing into it.

### Cross-domain stability

**Pass.**

CLM-0005 directly prevents the manuscript from treating one local decomposition or result as automatically transferable. The current outline preserves task/population/design/outcome/horizon boundaries.

### `The evidence discovered these four boxes`

**Pass, provided EXP-0009 is described accurately.**

EXP-0009 did **not** regenerate the retired five-verb chain or one uniquely obvious compact replacement. It produced overlapping clusters and an ambiguous compact-ontology verdict.

Therefore the four editorial tensions cannot be advertised as the ontology `discovered by the evidence`.

## Verdict

**The current architecture does not yet smuggle in a replacement framework.**

The highest-risk location is Section 7, `What survived the autopsy`, because a useful set of practitioner questions can easily become a branded framework during prose compression.

The safe editorial form is:

> These are recurring questions the project learned to make explicit.

The unsafe form is:

> Competent AI work has four components.

## Drafting constraint

Before any diagram, branded name, acronym, maturity model, or `N principles` framing is added to the manuscript, ask a separate question:

> Is this merely a reader navigation device, or are we now asserting an ontology/workflow that the current evidence has not earned?

If the latter, it requires its own evidentiary and decision process. Narrative convenience is not enough.
