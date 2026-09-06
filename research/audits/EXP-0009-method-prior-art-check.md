# EXP-0009 methodological prior-art check

## Purpose

Before adding a framework-blind evidence-selection/clustering stress test, check whether the basic methodological move already exists and what limitations should be carried into the experiment.

This is a **design note**, not a new canonical evidence batch. The sources below are not added as EVDs and do not support any substantive AI-work claim.

## What is already ordinary methodology

The core move is not novel. Qualitative evidence synthesis already distinguishes analysis driven by an a priori framework from analysis that allows themes to emerge inductively.

Useful anchors:

- Braun & Clarke's thematic-analysis guidance describes inductive coding as bottom-up/data-driven and deductive coding as top-down/concept-driven, while also warning that purely induction-free-of-prior-assumptions is impossible: https://sites.psych.ualberta.ca/IClab/wordpress/wp-content/uploads/2022/02/Braun12APAHandbook.pdf
- Cochrane's Framework Synthesis guidance explicitly asks authors to say whether constructs were generated deductively from an existing framework and/or inductively from the evidence, and recommends an audit trail showing how final themes were derived: https://www.cochrane.org/authors/handbooks-and-manuals/cochrane-campbell-handbook-qualitative-evidence-synthesis/qeschapter9frav0250324
- Brunton, Oliver, and Thomas describe framework-synthesis approaches as varying with how tentative, emergent, refined, or established the theory is; method choice depends partly on how well existing theory fits the literature: https://doi.org/10.1002/jrsm.1399
- A recent LLM-assisted thematic-coding study found substantial divergence between model-generated inductive codes and a human consensus codebook, which is a reminder that one model's blind clustering is an observation about one analysis procedure, not a recovered ground-truth ontology: https://formative.jmir.org/2026/1/e85572/

## Consequences for EXP-0009

1. Call the condition **framework-blind**, not assumption-free or unbiased. The fresh model still brings pretrained concepts and the prompt itself imposes a research question.
2. Preserve the exact input corpus and prompt so the induced categories have an audit trail.
3. Do not treat convergence with the existing project structure as validation by vote.
4. Do not treat disagreement as proof that the blind ontology is better. Disagreement is evidence that the current organization is not uniquely forced by the selected corpus.
5. A blind reclustering of the existing corpus cannot detect literature the project never selected. A separate framework-blind discovery condition is therefore required if the experiment is supposed to probe upstream search/selection bias.
6. One LLM clustering pass is diagnostic, not a qualitative-methodology gold standard. The experiment should emphasize concrete recovered/missed evidence, orphan records, forced-fit warnings, and materially different clusters rather than inter-rater-style authority claims.

## Build-vs-borrow decision

Borrow the established **inductive-versus-framework-driven comparison logic** and the requirement for an audit trail. Do not build a new universal qualitative-coding methodology, scoring system, or ontology engine.

The only custom machinery justified here is bounded execution/provenance plumbing needed to:

- construct a framework-scrubbed version of this repository's own EVD corpus;
- run fresh stateless model calls with frozen inputs;
- allow web search in the discovery condition without modifying the already-validated no-tools review harness;
- preserve exact run receipts for later comparison.
