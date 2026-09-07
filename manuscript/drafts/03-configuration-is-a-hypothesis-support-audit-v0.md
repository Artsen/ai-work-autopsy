# Support audit — Section 3: Configuration is a hypothesis, not a default

Status: **producer semantic-drift / support audit**

Draft audited: `manuscript/drafts/03-configuration-is-a-hypothesis-v0.md`

Primary support:

- `research/claims/CLM-0002-collaboration-is-not-interaction-intensity.md`
- `research/claims/CLM-0005-ai-effects-are-conditional.md`
- EVD-0011 product-innovation field experiment;
- EVD-0020 fact-checking allocation experiment;
- EVD-0021 radiology routing/assistance experiment;
- EVD-0101 entrepreneurship heterogeneity result;
- EVD-0106 developer heterogeneity result;
- EVD-0107 through EVD-0109 legal-assistance design results;
- EVD-0115 through EVD-0116 peer-support feedback results;
- EVD-0117 through EVD-0119 Vaccaro human-AI meta-analysis;
- EVD-0120 through EVD-0121 professional-writing results.

## Central thesis

The chapter's reader-facing thesis is:

> `Human + AI` is not one treatment. The allocation, information structure, assistance design, comparator, population, outcome, and horizon are part of the configuration being evaluated.

This is a practitioner synthesis grounded in CLM-0002 and CLM-0005. It is **not** a universal routing algorithm.

## Section-by-section audit

### `Human in the loop` as an underspecified default

Interpretive framing, consistent with CLM-0002.

The examples of possible human/AI arrangements are illustrative, not asserted as an exhaustive taxonomy. V1 now explicitly labels the later arrangement list as illustrative.

### Vaccaro: augmentation versus synergy

Directly supported by EVD-0117 through EVD-0119.

The draft accurately separates:

- augmentation: human+AI versus human alone;
- synergy: human+AI versus the better standalone actor.

The prose says the pooled meta-analysis improved on humans alone while underperforming the better standalone actor on average, and preserves the main caveats:

- heterogeneous tasks/systems/populations/metrics;
- literature through June 2023;
- negative pooled synergy does not mean every combination failed;
- no inference that AI-only is generally superior.

The chapter does not reproduce effect sizes because they are not necessary to explain the comparison boundary.

### Fact checking: selective automation versus direct assistance

Directly supported by EVD-0020.

The draft correctly represents the two validated policies as statistically indistinguishable in that experiment and the incremental value of showing AI predictions to delegated humans as negligible beyond selective automation.

Scope boundary preserved: binary fact checking is explicitly distinguished from open-ended writing, research, programming, and strategy work.

V1 changed `the smartest workflow` to `an effective human-AI policy` to avoid implying a universal optimum.

### Radiology: strong component, weak combination

Directly supported by EVD-0021.

The draft accurately says:

- AI predictions were more accurate than most participating radiologists;
- AI assistance did not improve average diagnostic quality;
- contextual clinical history did improve quality;
- conditional assignment under the estimated environment was preferable for many cases to blanket assisted-human use.

V1 replaces `proves` language with `shows in this setting` / `does not establish`, preserving the study-specific boundary.

The line about information presentation and decision responsibility affecting system performance is synthesis from the experiment's system-design result, not a universal causal law.

### Positive direct-assistance evidence

Necessary counter-pressure.

The chapter keeps direct-assistance successes visible so CLM-0002 does not mutate into `less interaction is better`:

- P&G product innovation: AI-assisted individuals reached quality comparable to two-person human teams in that study and crossed functional boundaries more often;
- professional writing: ChatGPT users completed bounded writing tasks faster and produced higher-rated output, with larger quality gains among lower initial performers in that setting.

These examples are presented as real positive results, not exceptions to be explained away.

### Assistance design as part of the intervention

Supported by CLM-0005 and the legal/math/peer-support EVDs.

The draft correctly uses legal highlighting versus summaries, unrestricted versus guardrailed tutoring, and just-in-time peer-support feedback to show that `AI-assisted` can hide materially different interventions.

It does **not** claim highlighting, tutoring, or feedback is universally superior.

V1 also replaces `perfectly capable model in a bad arrangement` with the narrower formulation that an individually strong model can be inserted into an information/decision arrangement that does not improve the combined outcome.

### Worker/baseline heterogeneity

Supported by CLM-0005.

The chapter preserves the contradictory directional pattern:

- several settings show larger gains among lower-experience/lower-baseline/self-identified-difficulty groups;
- EVD-0101 shows the opposite directional pattern in entrepreneurship, where lower-baseline entrepreneurs did worse and higher-baseline entrepreneurs improved.

V1 fixes an earlier unit-of-analysis slippage (`participants` versus `businesses`) and removes a speculative mechanism about users being better or worse at noticing AI errors.

The safe synthesis remains:

> The current corpus does not justify `AI helps novices more` or the opposite universal rule.

### Deployment as a local hypothesis

This is practitioner synthesis grounded primarily in CLM-0005.

The wording `For this task, population, assistance design, outcome, and time horizon...` mirrors the canonical scope dimensions and explicitly asks what evidence would trigger revision.

This is not represented as a directly measured construct shared by the studies.

### Final five-item discipline

Editorial checklist only.

It is **not** a new five-step framework. The draft says this explicitly.

The list is not causal, exhaustive, sequential, or claimed to guarantee success. Its job is to force the reader to specify configuration, alternatives, outcome, local test, and revision conditions before generalizing.

## Risks checked

### `Human in the loop` straw man

Controlled.

The chapter does not claim responsible practitioners literally use one uniform human-in-the-loop design. It uses the phrase to expose how much implementation detail can hide inside a seemingly responsible label.

### AI-only overreach

Controlled.

The meta-analysis comparison does not become `AI alone is better`. The prose repeatedly rejects that inference.

### Universal routing overreach

Controlled.

The chapter explicitly says fact-checking/radiology policies are structured, task-specific environments and rejects building a universal ex-ante router from them.

### Interaction-intensity overreach

Controlled.

The claim is not `less interaction is better`. Positive assisted-work evidence stays visible.

### Assistance-design causality

Controlled.

The prose says intervention details changed outcomes **within represented studies** and that `AI-assisted` is too coarse a label for those comparisons. It does not infer one generally optimal interface.

### Worker-moderator overreach

Controlled after V1 revision.

No common novice/expert moderator is asserted.

### Framework smuggling

Current risk: low but nonzero.

The five-item practitioner discipline could be misread as a new framework if later design/marketing adds arrows, a name, or universality. Preserve the current disclaimer and avoid promoting it into a canonical ontology without a separate decision.

## Audit result

**PASS WITH REVISIONS APPLIED.**

The V1 draft stays inside CLM-0002 / CLM-0005 and their represented evidence.

Its strongest warranted reader-facing conclusion is:

> Direct human-AI assistance can be highly effective, but it is not uniformly the best arrangement. The human/AI configuration and assistance design are part of the intervention, and favorable local results should be treated as specific to the task, population, comparator, outcome, and horizon unless further evidence supports transfer.

No new empirical claim is required.

No isolated paid reader review is warranted. Accumulate additional prose sections, then test the manuscript bundle rather than repeatedly paying to review chapters one at a time.
