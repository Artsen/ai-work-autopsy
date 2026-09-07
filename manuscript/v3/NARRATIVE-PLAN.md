# AI Work Autopsy V3 — Narrative Reconstruction Plan

## Status

Planning artifact only. Do **not** treat this as manuscript prose or a frozen structure.

V2 is preserved as a failed narrative experiment. The next draft should be rebuilt from the actual human-orchestrator chronology plus the substantive research findings.

## Central story correction

V2's implicit story was:

> a human designed a formal research protocol, executed it, and the protocol eventually attacked the human's original framework.

The chat logs support a different story:

> a human started an ordinary conversation about how to work with AI; the conversation became a weekend research/build project; the orchestrator progressively converted casual steering into formal research state, GitHub artifacts, experiments, and local execution tasks; the resulting system became inspectable enough to catch errors in the claims, the framework, the tooling, the handoffs, and eventually the manuscript that tried to explain it.

The framework's retirement remains important. It is a plot event, not the protagonist.

## Candidate opening

Open with the human's later question:

> `what has happened, what did we do, what did we learn, what did we change, what is left, and what is next`

Then establish the absurdity: by that point the repository contained a substantial research apparatus, but the person steering it still needed the system to explain what it had actually established.

Promise the reader that the book will answer that question better than the system did in real time.

Then rewind to the beginning of the weekend.

## Act I — We were just talking

### Story job

Establish John, the orchestrator relationship, and the original practical question without presenting a polished methodology that did not yet exist.

### Material

- ordinary conversation about competent AI-assisted work;
- the attractive `Choose -> Ground -> Collaborate -> Verify -> Compound` idea appears as an early attempt to make the problem manageable;
- brief, bounded mockery of the prompt-engineering/context-engineering/agent-engineering/loop-engineering naming treadmill;
- the important shift: the task stops fitting inside `write a better prompt`.

### Research payoff

Introduce the core claim that **AI assistance is not one intervention or one workflow**. What matters depends on arrangement, information/state, checks, outcomes, and revision.

### Section landing

What changed: the unit of analysis grows from prompt/response to a longer-running work system.

## Act II — The chat starts building a machine around itself

### Story job

Show how GitHub and formal records emerge from the interaction rather than appearing as a predesigned ritual.

### Scenes

- human says `take the wheel` / `what now`;
- orchestrator reconciles repo state and moves to the next dependency;
- local tasks are emitted as exact commands or Astra instructions only when needed;
- human returns receipts rather than manually maintaining the complete project model.

### Research payoff

Explain the observed division of labor:

- human: direction, constraints, anomaly detection, taste, stop/continue authority;
- orchestrator: decomposition, sequencing, formalization, state reconciliation, adjudication;
- GitHub: durable accepted/failed/superseded state;
- Astra/Codex/CLI: local mechanical execution;
- reviewer/Deep Research: bounded external observations.

Do not present this as a universal framework. It is the reconstructed case.

### Section landing

What changed: the conversation becomes resumable because important state is moved outside the conversation.

## Act III — We discover that more AI is not automatically more checking

### Story anchor

The human questions whether manual ChatGPT reviewer windows adequately control prior context and suggests API-based review. The orchestrator converts the hunch into EXP-0008.

### Evidence

Use the literature and current CLM-0001 / CLM-0004 findings:

- another AI call is not automatically independent scrutiny;
- critic/judge quality varies by task/failure mode;
- repeated model judgments can be unstable;
- tests and judges only establish the property they can actually observe;
- calibrated escalation can help in bounded settings.

### Writing rule

Use ordinary language: `what does this check actually test?` / `what can it miss?`

Avoid tarot-oracle prose.

### Comic scene

The API-key failure can close or puncture this chapter: increasingly elaborate technical diagnosis ends with a mundane paste mistake.

### Section landing

What changed: verification becomes a question about the check's coverage and failure modes, not checker prestige or artifact count.

## Act IV — The work survives a brain swap

### Story anchor

ADAM 2 begins:

> `Brain swapped. I checked Git before trusting the handoff, and the handoff was already slightly stale.`

Then John points out that the successor still lacks part of the operating arrangement.

### Evidence

Bring in state/context findings carefully:

- information being present is not the same as reliable use;
- long context can be position-sensitive;
- plausible distractors can degrade performance;
- retrieved newer state can coexist with stale behavior;
- conversational handoff, durable state, and active task context are different objects.

Cui becomes a **small supporting example**, not the chapter's holy relic: a fresh discovery condition surfaced a paper already registered elsewhere because that condition did not have the full project progression state.

### Section landing

What changed: `having it somewhere` is demoted from a success condition. The relevant question becomes which state is controlling the current decision.

## Act V — We keep asking who should actually do the work

### Story anchors

- `let's not overuse Astra; I gotta pay to use it`;
- human asks whether the project is rebuilding tools/standards that already exist;
- DR-0002 wheel audit follows.

### Evidence

Use current allocation/configuration findings:

- direct human-AI assistance is not uniformly best;
- augmentation does not imply synergy;
- interface/design changes matter;
- worker/task effects differ;
- bounded studies show both substantial gains and slowdowns;
- the right arrangement depends on task, outcome, costs, and what each actor is good at.

### Section landing

What changed: configuration is treated as a hypothesis to test, not a badge of sophistication. The most capable or most interactive configuration is not automatically the best one.

## Act VI — The framework loses its job

### Story job

Now tell the framework-autopsy story, after the reader understands the operating process and substantive pressures.

### Guardrail

Say explicitly:

> The autopsy retired an ontology/sequence claim. It did not prove that choosing, context, collaboration, checking, or durable state are useless concerns.

### Evidence / project events

- components collide and cross-cut;
- collaboration is one allocation mode rather than a mandatory stage;
- verification does not remain at the end;
- state crosses `Ground` / `Compound` boundaries;
- blind clustering later does not regenerate the five-stage ontology and returns an ambiguous compact-ontology result.

### Section landing

What changed: the project stops trying to compress the evidence into another neat staircase.

## Act VII — We find out that success can be the wrong success

### Story anchor

Use the later evidence-intake episode and the human plain-English recap request to move from process to actual substantive conclusions.

### Evidence/payoff

Make CLM-0005–0007 memorable:

- strong effects in one task/population/configuration do not transfer automatically;
- better performance while assisted does not prove better later unaided capability;
- individual/local gains do not prove team/organizational/collective improvement;
- large positive effects are real in some bounded tasks; the report is not an anti-AI catalog.

### Section landing

What changed: before celebrating an AI result, name the outcome level and time horizon that actually improved.

## Act VIII — Did the autopsy work, or just create more autopsy?

### Story anchors

- historical-audit tests that break because live state moves;
- source-state schema proposals that fail dry runs before migration;
- invalid runs preserved instead of replaced;
- cost instrumentation;
- repeated moments where methodology catches problems caused by the methodology itself;
- editing reviews that detect prose problems which later drafts do not fully repair.

### Core writing/editing lesson

> Detecting a defect and verifying that the repair fixed it are separate jobs.

This should replace abstract `oracle` rhetoric.

### Cost language

Keep separate:

- narrow measured/list-price cost of specific API experiments;
- broader author estimate of **under $30** in model/Astra/run expense;
- unmeasured human reading, adjudication, writing, and maintenance time.

Do not claim positive net ROI.

### Section landing

What changed: heavy methodology becomes periodic and proportional rather than the default operating mode.

## Act IX — What survived and what I would do differently

This section needs to be much larger and more useful than V2 Section 7.

### Reader-facing field guide

Ask concrete questions, not framework verbs.

Candidate form:

- **What arrangement are we actually testing?** Human alone, model alone, direct assistance, delegation, review, multiple models, tool-enabled agent?
- **What information is controlling this run?** What is current, authoritative, missing, stale, duplicated, or merely available elsewhere?
- **What does each check actually establish?** What can it observe and what can it miss?
- **What outcome are we calling success?** Speed, immediate quality, later human ability, diversity, maintenance, team output, organizational performance?
- **What would make us change the setup or conclusion?** Failed test, new evidence, drift, cost, changed task, changed model, changed stakes?

Then add practical warning signs and lightweight examples.

Do not advertise this as a complete ontology or mandatory ordered process.

### Minimum viable version for normal people

Keep this human-facing and derived from the observed workflow, not from the orchestrator's internal formal procedure:

1. Keep the important work somewhere durable rather than only in chat.
2. Write down the few claims/decisions that would matter if they changed.
3. Preserve the source or artifact that justified them.
4. Use checks that can actually see the failure you care about.
5. Occasionally bring in a fresh challenge when the synthesis becomes consequential.
6. When something changes, update the affected conclusion instead of rebuilding everything.
7. If the process becomes more expensive than the errors it catches, shrink it.

Detailed tooling belongs in the future companion guide / repo documentation.

## Act X — Ending: answer the question from page one

Return to:

> what happened? what did we do? what did we learn? what did we change? what is left? what is next?

Answer it plainly.

### Required final resolution

The ending must state what John now understands and would do differently after the weekend.

Possible conceptual landing:

- prompting mattered, then stopped being the interesting problem;
- AI assistance needed to be treated as a configurable work arrangement;
- more information/review/output did not automatically mean better use/reliability/success;
- durable state made the work resumable and attackable;
- the original framework died without requiring the underlying concerns to die;
- the most useful process was not maximum ceremony, but enough externalized state and challenge to let consequential decisions change;
- the human did not manually run a formal protocol; the protocol emerged from a conversation and was later refined because both participants kept finding places it lied, failed, or became absurd.

The repository can then be offered as the body/receipts after the conclusion, not as the conclusion itself.

## Voice rules for V3

- John's voice is allowed to be funny, impatient, profane, skeptical, and occasionally self-deprecating.
- Do not bolt profanity onto generic exposition and call it voice.
- Prefer real exchanges/scenes when they carry the humor naturally.
- Use fuller paragraphs and varied sentence length; avoid one-sentence-paragraph metronome.
- Reduce em-dash dependence; use punctuation according to rhythm, not a blanket ban.
- Mock terminology when there is a specific target or empty promise; do not spend five pages yelling at LinkedIn.
- Keep caveats near the proposition they bound; do not rebuild the defense after every paragraph.
- Each major section gets a local landing: **what did the evidence/story show; what changed; what would we now do differently?**

## Citation plan

V3 should restore ordinary reader-facing citations/links.

Layer them:

1. readable inline citation or compact note;
2. source/evidence link where useful;
3. repository provenance for readers who want to audit deeper.

The repo supplements conventional citation. It does not replace it.

## Before drafting full V3

1. Cross-check candidate scenes against Git chronology; ADAM 1 export order is not reliable enough by itself.
2. Build a concise weekend timeline with repo events + conversational triggers.
3. Separate scenes that demonstrate this project's process from external empirical claims.
4. Ensure each empirical chapter has a clear current claim/payoff before prose is drafted.
5. Treat prior manuscript reader feedback as an **open repair checklist**, not as completed because an edit once responded to it.
