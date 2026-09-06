# Manuscript outline V0

Status: **architectural draft, not polished prose**

Target: a 30–50 page practitioner report that can be read without understanding the repository first, while still letting skeptical readers inspect the receipts.

The report should not be organized as seven claims or as a resurrected five-step framework. The claims are load-bearing evidence boundaries; the manuscript needs a human-readable argument.

## Working title territory

**AI Work Autopsy**

Possible subtitle territory:

> What survives when you stop judging the prompt and start judging the work

Do not freeze subtitle/marketing language yet.

---

## 0. Cold open — We used AI to write a report about using AI

**Job:** establish the central credibility problem immediately.

Start with the apparently circular setup: AI helped research, critique, structure, and test a report about competent AI-assisted work.

Then make the wager explicit:

> If the process is the problem, preserve enough of the process to attack it.

Introduce the repository as receipts rather than as proof of rigor.

**Reader should leave with:**

- this is not a prompting guide;
- the human and AI are both treated as sources of error;
- the project is willing to kill its own organizing idea.

Approximate length: 2–3 pages.

---

## 1. The prompt is the wrong unit of analysis

**Job:** move the reader from prompt quality to work-system quality.

Explain why serious AI-assisted work becomes a state/provenance/evaluation problem once the task is long, multi-step, revisable, or larger than one person's working memory.

Use examples from the project itself: source intake, long-running synthesis, stale state, review, conflicting evidence, repeated model calls.

This section may introduce the current working thesis:

> When AI-assisted work becomes too large, fast, or persistent for one human to casually hold, inspect, and remember, competence increasingly depends on the epistemic environment around the work.

Label this as project synthesis/interpretation, not a single literature result.

Approximate length: 3–4 pages.

---

## 2. The framework we wanted to be true

**Job:** show the first model before showing why it died.

Present `Choose -> Ground -> Collaborate -> Verify -> Compound` as research bait, not as the report's answer.

Explain why it was attractive:

- memorable;
- covered several recurring problems;
- gave research a scaffold;
- looked like something a practitioner could use.

Then show the kill criteria and the evidence/review pressures that broke the peer-box sequence.

Key failures:

- collaboration was an allocation option, not an advanced stage;
- allocation needed feedback/revision;
- context and persistent state crossed the old Ground/Compound boundary;
- verification was cross-cutting and verifier validity mattered more than verifier label;
- the framework encouraged ontology-shaped interpretation of the corpus.

End with EXP-0009: when the evidence was stripped of project labels, the blind clustering did **not** regenerate the five-verb chain or one obvious compact replacement.

**Reader should leave with:** failure to recover the framework is evidence, not an embarrassment.

Approximate length: 4–6 pages.

---

## 3. Configuration is a hypothesis, not a default

Primary claim roles: `CLM-0002`, `CLM-0005`.

**Job:** kill the assumption that `human + AI` is one treatment or automatically the best configuration.

Evidence/examples may include:

- product-innovation individual+AI versus unaided teams;
- selective automation versus direct assistance in fact checking;
- radiology routing versus routine assisted-human judgment;
- augmentation versus synergy in the Vaccaro meta-analysis;
- legal highlighting versus summaries;
- positive writing results as an important bounded success case.

Practical consequence:

- state the arrangement being tested;
- compare plausible alternatives where stakes justify it;
- do not infer a universal router from heterogeneous results;
- treat assistance/interface design as part of the intervention.

Approximate length: 5–6 pages.

---

## 4. Having the information is not the same as using it

Primary claim role: `CLM-0003`.

**Job:** explain the difference between context availability, retrieval, retention, and actual conditioning of behavior.

Use the project's own `known but unintegrated` evidence-selection miss as a concrete autopsy example, while keeping personal/project evidence distinct from external empirical support.

Discuss:

- noisy context;
- stale state;
- long-running work where newer evidence is retrievable but old state still controls behavior;
- why giant context windows do not abolish context engineering;
- provenance as a way to know which state should be trusted/revisited.

Practical consequence:

> Do not ask only `Can the model see it?` Ask `Which state is actually controlling this decision, and can we tell when it is stale?`

Approximate length: 4–5 pages.

---

## 5. Verification is not a magic second opinion

Primary claim roles: `CLM-0001`, `CLM-0004`.

**Job:** replace `add a checker` with a property/failure-oriented view of verification.

Core distinctions:

- another call is not independent evidence merely because it is another call;
- model family/session/procedural separation are provenance facts, not automatic independence;
- deterministic checks are excellent for the properties their oracle specifies and dangerous when treated as broader truth machines;
- human review is not automatically valid either;
- verifier adequacy depends on the failure/property being checked.

Use project experiments where blind/informed reviewers were useful but explicitly not counted as independent confirmations.

Practical consequence:

> Define the failure first. Then choose a check capable of observing it. Escalate what remains ambiguous.

Approximate length: 5–6 pages.

---

## 6. Success can answer the wrong question

Primary claim roles: `CLM-0005`, `CLM-0006`, `CLM-0007`.

**Job:** make outcome definition a first-class part of AI evaluation.

### 6.1 Assisted performance is not unaided capability

Use Bastani as the clearest counterexample:

- large assisted-practice gains;
- later unrestricted-GPT exam penalty;
- guardrailed tutor avoids the penalty without proving positive unaided gain.

Keep Brynjolfsson outage evidence visible as counter-pressure: some workflows may support learning/persistence.

The conclusion is non-equivalence, not `AI makes people stupid`.

### 6.2 Individual gain is not collective/organizational gain

Use:

- higher-rated individual stories plus increased similarity across stories;
- local email-time savings without detected broad task reorganization.

The conclusion is non-equivalence, not `local gains do not matter`.

### 6.3 Specify the damn outcome

Tie back to CLM-0005:

- speed;
- quality;
- throughput;
- correctness;
- later unaided performance;
- organizational outcomes;
- collective diversity;
- maintenance/defect burden;
- time horizon.

These should not be silently collapsed into `AI productivity`.

Approximate length: 5–7 pages.

---

## 7. What survived the autopsy

**Job:** provide practical value without pretending the project discovered a universal workflow.

Candidate practitioner synthesis:

- make the human/AI arrangement explicit enough to compare and revise;
- preserve the evidence/state that should condition the work;
- match checks to the property/failure they can actually observe;
- distinguish more review from genuinely different evidence/failure coverage;
- specify outcome, population, design, aggregation level, and horizon before declaring success;
- treat local success as revisable rather than as a general law.

This section should probably take the form of **questions / operating disciplines**, not arrows or maturity stages.

Potential framing:

> The result is less satisfying than a five-step diagram and more useful: a set of things you need to make explicit if you want the work to remain inspectable when it gets complicated.

Do not canonize this wording until the full manuscript exposes whether it is actually a useful compression.

Approximate length: 4–5 pages.

---

## 8. Autopsying the autopsy

**Job:** report what the methodology itself cost, caught, and broke.

Include:

- why atomic evidence and provenance helped;
- where the source-state model itself became overengineered;
- the framework-induced sampling concern and EXP-0009 response;
- historical-audit-versus-live-state bugs the machinery created;
- EXP-0001 V2 cost lesson: heavyweight blind machinery is useful periodically at major synthesis transitions, not for every edit;
- same-model blind/informed reviews as useful provenance-distinct critiques, not fake independent committees.

This is where the project earns the word `Autopsy`.

Approximate length: 4–6 pages.

---

## 9. What we still do not know

**Job:** prevent the conclusion from becoming a victory lap.

Candidate open areas:

- long-run skill/capability effects across real knowledge-work domains;
- organizational redesign versus individual tool provision;
- economics of verification/review at larger scale;
- when context/state machinery earns its overhead;
- how to characterize useful reviewer diversity without pretending model labels equal independence;
- whether a stable higher-level operating model eventually emerges from more work or whether overlapping control problems remain the better representation.

Approximate length: 2–3 pages.

---

## 10. Reader exit — inspect the body

**Job:** route skeptical readers into the repository.

Point to:

- source records;
- EVD ledger;
- claim ledger;
- experiments;
- reviews;
- decisions;
- framework graveyard;
- integrity tooling;
- method-cost records.

End with the core norm:

> **Question yourself as hard as you question the AI.**

Approximate length: 1–2 pages.

---

# Estimated total

Rough body target from the ranges above: **39–53 pages before appendices**, which is close enough to the charter's 30–50 page target that tightening can happen during drafting rather than by deleting the complexity up front.

# Structural checks before full drafting

Before writing polished chapter prose:

- confirm every major empirical section has canonical claim/EVD support;
- mark project-method findings separately from external empirical findings;
- identify sections that are currently interpretation-heavy;
- test whether Chapter 7 accidentally recreates a framework under another name;
- verify that the report can explain the framework death without requiring readers to know the original project history;
- make sure positive evidence remains visible so the report does not become an anti-AI failure catalog;
- preserve open questions instead of manufacturing closure.

A fresh zero-context **reader** review becomes worthwhile after this architecture has real draft prose to misunderstand. It is not needed merely to bless an outline.
