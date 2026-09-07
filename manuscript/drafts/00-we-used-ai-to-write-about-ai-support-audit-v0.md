# Support audit — Section 0: We used AI to write a report about using AI

Status: **producer method-boundary / semantic-drift audit**

Draft audited: `manuscript/drafts/00-we-used-ai-to-write-about-ai-v0.md`

## Evidence role

This section is **method-backed project history**, not empirical evidence that the project's methodology is superior or that the final claims are correct.

Primary basis:

- repository structure/history;
- source -> evidence -> claim -> manuscript chain;
- framework kill/retirement records;
- review and experiment receipts;
- invalid-run preservation;
- decision/source-state history;
- integrity tooling and CI;
- manuscript reader tests.

## Central reader promise

The cold open makes a deliberately bounded wager:

> Preserving enough of the AI-assisted process makes more parts of the reasoning inspectable and attackable later.

It does **not** say inspectability proves correctness.

## Section-by-section audit

### Circularity / credibility problem

Supported as description of the project's setup.

AI materially participated in research, evidence handling, code/tool creation, critique, synthesis, and drafting. The prose does not pretend the model was a passive editor.

The human role is also described as causal to the project process: question selection, context supply, prioritization, adjudication, and acceptance/rejection of model suggestions.

No quantitative allocation of human versus model contribution is claimed.

### Keeping the receipts

Supported by repository contents.

The section accurately names source records, EVDs, claims, reviews, decisions, experiments, research gaps, integrity checks, method-cost notes, and historical framework material.

`source -> evidence -> claim -> manuscript` is repository architecture, not a claim that this chain guarantees truth.

### Failure examples on the chain

Project-method synthesis.

The listed possible failures are represented in the project's history and methodology:

- source interpretation risk;
- evidence/claim scope drift;
- non-independent evidence/reviewer counting;
- historical-versus-current-state confusion;
- methodology overhead/self-induced bugs.

They are presented as failure surfaces, not prevalence estimates.

### Human/model mixed authorship

Supported as project history.

The chapter does not claim epistemic independence merely because model calls appeared in different roles. It explicitly says same-family producer/reviewer use is not independent confirmation.

The phrase that `AI wrote this` and `a human wrote this` are both poor descriptions is editorial synthesis about mixed production, not a legal/authorship claim.

### Framework death

Supported by framework kill criteria, framework-autopsy records, and DEC-0009.

The section correctly says the framework was retained in repository history after retirement rather than rewritten out of the story.

It does not claim framework failure independently validates the surviving manuscript thesis.

### Inspectability != correctness

Critical boundary preserved.

The chapter explicitly says:

- a large repo can still be wrong;
- version control/provenance/validators/reviewers establish bounded properties only;
- repository inspectability is not a substantive truth certificate.

This is consistent with DEC-0011/Research Integrity boundaries and CLM-0004's verifier-validity distinction.

### Not a prompt guide

Supported as project framing and transition into Section 1.

The closing questions are editorial previews of later chapters, not a new framework or exhaustive set.

The line `The rest of this report is the autopsy` is narrative framing.

## Risks checked

### Methodology self-validation

Controlled.

The repository is never used as proof that the methodology is best or that the empirical conclusions are true.

### AI autonomy overclaim

Controlled.

The draft explicitly describes mixed human/model production and human influence over context, selection, and adjudication.

### Hidden framework

Controlled.

The closing questions preview chapter concerns without claiming sequence, completeness, or authority.

### Excessive repo tour

Controlled.

The cold open names artifact types only to establish the inspectability wager and moves quickly into the manuscript argument.

### Humanizer/style regression

Controlled.

The section uses short paragraphs deliberately but does not repeat the earlier `not X -> narrower Y -> disclaimer` template on every example. Humor generally carries a process point rather than decorating the prose.

## Audit result

**PASS.**

The cold open is warranted as project history and framing.

It makes no new empirical claim and does not use the repository as evidence of its own correctness.

No paid isolated reader call is warranted. A later full-manuscript reader can test whether the opening accurately sets expectations for the finished argument.
