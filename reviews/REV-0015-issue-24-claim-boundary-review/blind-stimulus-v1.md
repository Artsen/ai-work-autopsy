# Blind claim-boundary packet

You are reviewing four propositions after a new evidence-ingestion batch. You are not shown the producer's adjudication or desired outcome.

## Current claim A

### P1 candidate wording

> Across the reviewed product-innovation, fact-checking, radiology, and cross-domain experimental evidence, direct human-AI assistance was not uniformly superior to alternative arrangements. Human-AI combinations can augment humans without surpassing the better standalone actor, and outcomes vary with task structure and relative human/AI capability. These results support treating allocation and information structure as task-dependent design variables rather than assuming interaction should be maximized. They do not establish a universal routing rule or imply AI-only operation is generally superior.

The current narrower claim already says routine direct human-AI assistance was not uniformly superior to alternative arrangements and treats allocation/information structure as task-dependent design variables.

### Evidence for P1

**Family A1 — product innovation**

- A preregistered field experiment with 776 Procter & Gamble professionals used a 2x2 individual-versus-two-person-team, with-versus-without-GenAI design on real product-innovation challenges.
- Individuals using GenAI produced solutions at a quality level comparable to two-person teams without AI and crossed normal R&D/commercial functional boundaries more than workers without AI.
- Boundary: one company and bounded innovation workflow; this does not establish that AI replaces human teams generally.

**Family A2 — fact checking**

- A preregistered binary fact-checking experiment estimated human responses to AI probability assessments and experimentally validated multiple allocation policies.
- A policy automating confident AI cases and delegating uncertain cases to humans without AI assistance was statistically indistinguishable from a fuller policy that also disclosed AI predictions to delegated humans; the authors characterized the incremental value of direct assistance beyond selective automation as negligible in this setting.
- Boundary: structured binary classification; task-specific human/AI information and error structure; not a universal anti-collaboration result.

**Family A3 — radiology**

- 227 professional radiologists diagnosed retrospective cases with experimentally varied access to chest X-rays, AI pathology probabilities, and clinical context.
- AI assistance did not improve average diagnostic quality even though AI predictions were more accurate than 78% of participants; contextual clinical history did improve quality.
- Under the estimated environment, many cases were optimally assigned either to a radiologist or AI alone rather than routine radiologist+AI assistance.
- Boundary: structured expert domain; routing conclusion is conditional on estimated behavior/information structure; not generative-LLM collaboration.

**Family A4 — systematic review/meta-analysis**

- Preregistered review of 106 experiments / 370 effect sizes from studies published 2020 through June 2023. Included studies had to report human-alone, AI-alone, and human+AI performance.
- The review distinguishes `augmentation` (combination beats humans alone) from `synergy` (combination beats whichever standalone actor is better).
- Pooled augmentation was positive: Hedges' g=0.64, 95% CI 0.53 to 0.74.
- Pooled synergy was negative: g=-0.23, 95% CI -0.39 to -0.07.
- Decision tasks had negative pooled synergy: g=-0.27, 95% CI -0.44 to -0.10. Creation tasks had a positive but individually non-significant pooled estimate: g=0.19, 95% CI -0.09 to 0.48. The between-task-category difference was significant.
- When humans alone outperformed AI, pooled synergy was positive: g=0.46, 95% CI 0.28 to 0.66. When AI alone outperformed humans, the combination lost relative to AI: g=-0.54, 95% CI -0.71 to -0.37.
- Boundaries: heterogeneous systems/tasks/populations; very high residual heterogeneity; literature window ends June 2023; not generative-AI-only; moderator results do not create a universal prospective router; do not count the review as 106 independent replications of this packet's claim.

---

## Current claim B

### P2 candidate treatment

The current claim is:

> AI should not be assumed to have uniform effects across tasks, workers, or workflows. In the reviewed evidence, outcomes differed across neighboring consulting tasks, worker experience levels in customer support, experienced software-development work, and alternative automation/assistance policies. These findings support treating AI deployment as a task-, worker-, and workflow-specific hypothesis that should be tested, measured, and revised rather than assuming benefits generalize automatically from another setting. They do not establish a universal allocation rule or show that the best allocation can always be identified in advance.

The proposed treatment is to **keep this core wording unless the new evidence makes it materially inadequate**, while broadening support and making the anti-universal-worker-moderator caveat more explicit.

### Existing evidence relevant to P2

**Family B1 — consulting tasks**

- In a field experiment with consultants, AI users did substantially better/faster on tasks designed within the tested model capability frontier, while on a neighboring outside-frontier managerial task AI users were less likely to reach the correct solution.
- Boundary: deliberately selected tasks around one model's capabilities; the outside-frontier result came from one principal task.

**Family B2 — experienced open-source developers**

- In a randomized study of 16 highly experienced developers working in mature repositories they knew well with early-2025 tools, measured completion time worsened despite participants expecting AI to speed them up.
- Boundary: very small expert sample and specific tool/time context; does not show AI slows developers generally.

**Family B3 — customer support**

- In a large workplace deployment, average productivity increased, with larger gains among novice/lower-skilled agents and little gain among the most experienced.
- Separate outage-period analysis found previously exposed workers remained above their pre-AI baseline when suggestions temporarily disappeared; authors described this as suggestive evidence of learning.
- Boundary: patterned support work and non-random rollout timing; does not establish that novices always gain more or that learning persists indefinitely.

### New evidence relevant to P2

**Family B4 — entrepreneurship**

- Randomized field experiment with 640 Kenyan microentrepreneurs receiving a GPT-4-powered business mentor over five months.
- No statistically distinguishable overall effect on the prespecified revenue/profit performance index.
- Treatment effects differed sharply by baseline performance: stronger businesses improved while lower-baseline businesses worsened.
- The final paper links heterogeneity to the kinds of advice entrepreneurs selected and implemented, but mechanism evidence does not isolate one universal causal pathway.
- Boundary: open-ended small-business setting where problem diagnosis, advice evaluation, and implementation all matter.

**Family B5 — company software developers**

- Three randomized company field experiments, pooled sample 4,867 developers.
- Pooled analysis reports a 26.08% increase (SE 10.3%) in completed tasks, with noisy/varying experiment-level results.
- Less-experienced developers had higher adoption and larger measured productivity gains.
- Boundary: completed tasks rather than long-run defects/maintenance; company/tool environments differ; experience moderator is not universal.

**Family B6 — legal assistance design**

- Randomized legal-work experiment compared no AI assistance, AI-generated source highlighting, AI-generated summaries, and combined assistance.
- Highlighting reduced completion time by roughly 30% without a detected decline in the study's measured quality indicators.
- Summaries alone produced no reported performance change.
- Combined summary+highlighting was less efficient than highlighting alone, although still better than no assistance.
- Boundary: assistance form differs within one legal task; does not show highlighting is best generally.

**Family B7 — mathematics tutor design**

- Randomized high-school mathematics field experiment compared control, unrestricted GPT Base, and teacher-designed guardrailed GPT Tutor.
- Both AI conditions substantially improved assisted practice performance.
- After AI was removed, GPT Base students scored 17% worse than control on a closed unassisted exam.
- GPT Tutor retained large assisted-practice gains without the same exam penalty, but did not produce a positive unassisted-exam effect relative to control.
- Boundary: education, not workplace knowledge work; study does not isolate which safeguard caused mitigation.

**Family B8 — just-in-time feedback**

- Randomized trial with 300 real-world peer supporters on a non-clinical mental-health support platform.
- An AI-in-the-loop system giving just-in-time feedback around a human-authored draft increased conversational empathy by 19.6% overall and 38.9% among supporters who self-identified difficulty providing support.
- Boundary: conversational empathy, not clinical outcomes; self-identified difficulty is not a universal skill measure; no durable post-removal test.

**Family B9 — professional writing**

- Preregistered randomized experiment with 453 college-educated professionals doing short occupation-specific writing tasks.
- ChatGPT access reduced completion time about 40% and raised independent evaluator-rated quality about 18%.
- Lower initial performers received larger quality gains, compressing the measured output distribution.
- Boundary: short self-contained tasks that avoided much proprietary context and difficult fact verification; immediate output, not durable skill or organization-level productivity.

The new worker/baseline results point in different directions across settings: several show larger gains for lower-experience/lower-baseline/difficulty groups, while the entrepreneurship study shows the lower-baseline group worsening.

---

## Candidate new claim C

### P3 candidate wording

> Improved performance while AI assistance is available should not be treated as evidence that unaided human capability improved after the assistance is removed. In one randomized high-school mathematics field experiment, unrestricted GPT substantially improved assisted practice while later reducing performance on an unassisted exam; a teacher-designed guardrailed tutor retained large practice gains without the same exam penalty. Other workplace evidence is suggestive that learning can sometimes persist when assistance disappears, so the durable-capability effect is workflow-dependent rather than an inherent consequence of AI use.

### Evidence for P3

**Family C1 — mathematics** is the same Family B7 above:
- both GPT Base and GPT Tutor improved assisted practice;
- GPT Base later produced a 17% unassisted-exam penalty versus control;
- guardrailed GPT Tutor largely removed that penalty while preserving large assisted-practice gains;
- the tutor did not create a positive unassisted-exam effect.

**Family C2 — customer support** is the same Family B3 above:
- during assistant outages, previously exposed workers remained above their own pre-AI baseline;
- gains during outages were larger with more prior exposure/adherence;
- authors describe this as suggestive, not definitive, evidence of learning.

Important dependence note: the three mathematics bullets come from one source family, not three replications. The customer-support result is a different source family but a different domain/design and is counter-pressure rather than a matched replication.

---

## Candidate new claim D

### P4 candidate wording

> Individual or local performance gains should not be treated as evidence of collective, organizational, or system-level improvement. In the reviewed evidence, AI-assisted writers produced higher-rated individual stories while the set of stories became more homogeneous, and enterprise copilots reduced individual email time without a detected broad change in task quantity or composition. Outcome levels should therefore be measured separately rather than inferred from local gains.

### Evidence for P4

**Family D1 — creativity**

- Preregistered randomized experiment: 293 writers assigned to human-only, one GPT-4-generated story idea, or up to five GPT-4 ideas; 600 independent evaluators rated stories.
- AI idea access improved average evaluator-rated individual creative output; the five-idea condition reported an 8.1% increase in novelty, with larger gains among lower-baseline-creativity writers.
- The same AI-assisted stories were more similar to one another than human-only stories.
- Boundary: one short creative-writing task; cross-story similarity is not organizational productivity, market welfare, or proof of long-run cultural homogenization.

**Family D2 — enterprise copilot**

- Six-month randomized field experiment involving 7,137 knowledge workers across 66 firms using Microsoft 365 Copilot.
- Among users, workers spent about two fewer hours per week on email in the latter half and reduced work outside regular hours.
- Researchers detected no broader change in measured task quantity or composition over the study horizon.
- Boundary: incomplete adoption and telemetry limitations; individual-level access is not coordinated organization redesign; a null broad-reorganization result is not proof that organizational gains are impossible.

**Adjacent Family D3 — meta-analysis** is Family A4 above:
- human-AI combinations augmented humans on average but did not achieve synergy against the stronger standalone performer on average.
- This is a different level of comparison from collective diversity or organization-level task change.

---

## Cross-cutting interface-design question

Three distinct source families suggest `AI access` may be too coarse an intervention label:

- legal work: highlighting helped, summaries did not, and more combined assistance was less efficient than highlighting alone;
- mathematics: unrestricted GPT and a teacher-designed guardrailed tutor had different later unaided outcomes despite both improving assisted practice;
- peer support: just-in-time feedback around a human-authored draft improved conversational empathy.

Determine whether this deserves its own claim, should remain a cross-cutting variable inside P1/P2/P3, or is not yet supported as a useful synthesis object.

## Required review

For P1 through P4, judge whether the evidence warrants the wording and whether the proposition should remain/expand an existing claim, become a new claim, be treated only as cross-cutting guidance, or be rejected.

Pay particular attention to:

- whether P1 overextends a heterogeneous meta-analysis;
- whether P2 has become so broad that it is unfalsifiable or merely says `it depends`;
- whether P3's non-equivalence claim is defensible from one direct educational source family plus opposite-direction suggestive workplace evidence;
- whether P4 improperly lumps collective diversity and organizational task reorganization into one construct, or whether the narrower `do not infer higher-level outcomes from local gains` principle survives that heterogeneity;
- whether P3 and P4 are actually separate problems;
- whether interface design deserves a separate claim or would create needless claim proliferation.
