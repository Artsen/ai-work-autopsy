# DR-0001 — Core Evidence Gap Mapping

## Purpose

This is a **research intake prompt**, not a manuscript-writing prompt.

Its job is to find strong primary evidence for the biggest holes in the current AI Work Autopsy corpus. The output will later be reviewed and normalized into `research/sources/` and `research/evidence/` records.

---

## Prompt for GPT Deep Research

I am building a heavily sourced, practical report about effective human-AI collaboration in real knowledge work. I do **not** want generic AI advice, a literature-summary essay, or polished manuscript prose.

Your job is to act as an evidence-discovery researcher.

### The project thesis we are stress-testing

The emerging operating model is roughly:

**CHOOSE -> GROUND -> COLLABORATE -> VERIFY -> COMPOUND**

But the framework is provisional. I specifically want evidence that could **break, narrow, or contradict it**, not just sources that make it look smart.

The report is especially interested in a practical problem: AI can now produce more research, code, analysis, and prose than one human can reasonably inspect line-by-line. We want evidence-based ways to decide what AI should do, provide it with the right context, collaborate iteratively, verify outputs at the cheapest reliable layer, and preserve useful project knowledge without drowning future models in stale context.

### Existing core corpus

Do not return these as "new findings" unless a newer version, replication, correction, or important critique materially changes how we should interpret them:

1. Dell'Acqua et al. (2026), **Navigating the Jagged Technological Frontier** — randomized consulting experiment; strong inside-frontier gains and worse correctness outside the frontier.
2. Dell'Acqua et al. (2025), **The Cybernetic Teammate** — field experiment with 776 P&G professionals on individual/team work with and without GenAI.
3. Becker et al./METR (2025), **Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity** — 16 experienced developers, 246 real tasks; perceived speedup but measured 19% slowdown in that setting.
4. Brynjolfsson, Li & Raymond (2023), **Generative AI at Work** — 5,179 customer-support agents; heterogeneous productivity gains and suggestive evidence of learning.
5. Lee et al. (2025), **The Impact of Generative AI on Critical Thinking** — survey of 319 knowledge workers / 936 examples; verification, integration, stewardship, confidence effects.
6. Simkute et al. (2024), **Ironies of Generative AI** — Human Factors synthesis: production-to-evaluation shift, workflow restructuring, interruptions, task-complexity polarization.
7. Tankelevitch et al. (2024), **The Metacognitive Demands and Opportunities of Generative AI** — metacognition framework for prompting, evaluation, reliance, and automation strategy.
8. Liu et al. (2024), **Lost in the Middle** — long-context position sensitivity and diminishing returns from more retrieved context in older model generations.
9. Microsoft (2026), **Work Trend Index Annual Report** — 20,000 AI-using knowledge workers; descriptive four-mode framework: asking, exploration, collaboration, delegation.
10. Stanford Digital Economy Lab (2026), **Enterprise AI Playbook** — 51 successful deployments; useful case-study evidence but explicitly success-selected.
11. Tankelevitch et al. (2025), **Tools for Thought** — workshop/research agenda on cognition, antagonistic AI, learning, and sensemaking.
12. Anthropic AI Fluency / Google Gemini Prompting Guide / Google AI Skills Playbook — useful framework and mainstream-advice baselines, but not our primary causal evidence.

### Research window and source quality

Today is September 2026.

Prioritize sources from **2024-2026**, especially work using modern frontier models and agentic workflows. Include older work when it is foundational to Human Factors, automation, metacognition, supervisory control, decision-making, or verification.

Prefer, in roughly this order:

1. peer-reviewed empirical research;
2. preregistered RCTs / field experiments;
3. strong observational workplace studies;
4. systematic reviews or rigorous meta-analyses;
5. well-designed benchmark/HCI studies;
6. high-quality working papers from credible research institutions;
7. vendor research only when methods/data are sufficiently transparent and the result is uniquely relevant.

Do not substitute blog posts, news stories, LinkedIn posts, vendor marketing, or a secondary article when the primary paper/report is available.

### Gaps to investigate

#### GAP 1 — Independent AI review, critics, debate, and correlated errors

Find empirical evidence on whether a separate LLM/model/session can reliably critique or catch errors in another model's work.

Search concepts such as:
- LLM-as-critic / critic models;
- self-critique versus independent critique;
- LLM-as-a-judge reliability;
- model debate;
- multi-agent review;
- ensemble review;
- same-model versus cross-model reviewing;
- correlated hallucinations/errors;
- reviewer independence;
- adversarial verification;
- critique-and-revise workflows.

Questions:
- Does independent review improve correctness or quality compared with asking the producing model to check itself?
- Does using a different model family reduce correlated errors?
- Where does model review fail because the critic inherits or accepts the same bad premise?
- How does AI review compare with human review in accuracy, cost, or recall?

#### GAP 2 — Verification architecture: deterministic checks vs AI vs human review

Find research on hybrid verification systems that combine machine-checkable tests with model and human review.

Relevant areas may include:
- AI-assisted software engineering;
- unit/integration/property tests;
- static analysis and type systems;
- formal verification where relevant;
- generated tests and test adequacy;
- schema/constraint validation;
- AI code review;
- human-in-the-loop quality assurance;
- exception-based/escalation review;
- selective prediction / abstention;
- risk-based oversight.

Questions:
- What evidence supports pushing verification toward deterministic checks when possible?
- When are generated tests themselves unreliable or gameable?
- What review layers catch different error classes?
- Are there empirical comparisons of full human review versus sampled/escalation review?

Do not assume our proposed hierarchy is correct. Look for evidence that would reorder it.

#### GAP 3 — AI that challenges the user: devil's advocates, antagonistic AI, and confirmation bias

Find empirical work on AI systems designed to challenge human assumptions rather than simply comply.

Search concepts such as:
- antagonistic AI;
- devil's advocate LLM;
- constructive disagreement;
- cognitive forcing functions;
- confirmation bias;
- belief revision;
- decision support;
- counterargument generation;
- falsification prompts;
- metacognitive reflection;
- AI-supported critical thinking.

Questions:
- Does forcing or inviting disagreement improve decisions or calibration?
- When does it merely create noise, false balance, or additional anchoring?
- Are people more receptive to counterarguments from AI or less?
- Does giving a critic the full prior conversation help it identify the human's framing errors, or contaminate it with the same framing?

#### GAP 4 — Measuring real end-to-end AI productivity

Find the strongest recent evidence on how to measure AI productivity in knowledge work, especially with agentic systems.

We are explicitly skeptical of:
- self-reported time saved;
- lines of code;
- words generated;
- number of commits/PRs;
- first-draft speed without review/rework cost.

Look for studies measuring combinations of:
- total cycle time;
- quality/correctness;
- review time;
- rework;
- defects discovered later;
- maintenance cost;
- task completion;
- interruption/cognitive-load cost;
- learning or skill transfer;
- downstream organizational outcomes.

Prioritize **2025-2026** field studies using newer coding agents, research agents, or workplace copilots. Include replications or updates to METR's early-2025 developer study.

#### GAP 5 — Task allocation, delegation, automation strategy, and calibrated reliance

Find evidence on how people decide what to do themselves versus ask, explore, collaborate on, delegate, or automate with AI.

Search concepts such as:
- human-AI task allocation;
- adaptive autonomy;
- automation strategy;
- calibrated reliance;
- appropriate reliance;
- algorithm appreciation/aversion;
- complementarity;
- delegation decisions;
- confidence calibration;
- human-AI handoffs;
- escalation policies.

Questions:
- Can users accurately predict when AI will help or hurt?
- What interventions improve task/model-fit decisions?
- Is there evidence for dynamic autonomy or escalation outperforming fixed human-in-the-loop review?
- How do expertise and task familiarity change optimal allocation?

#### GAP 6 — Modern context curation, context rot, and external memory

Update the evidence beyond *Lost in the Middle*.

Prioritize 2025-2026 research on current long-context models and agent systems.

Search concepts such as:
- context rot;
- long-context utilization;
- distractor sensitivity;
- context poisoning / stale context;
- contradictory context;
- context compression;
- RAG precision versus recall;
- retrieval noise;
- prompt/context caching where relevant;
- structured agent memory;
- episodic/semantic memory;
- long-horizon agents;
- project memory;
- knowledge graphs for agent context;
- conversation summarization and memory drift.

Questions:
- Is curated context measurably better than maximal context dumping?
- How do current frontier models behave as irrelevant but plausible context grows?
- What is known about stale or contradictory memories?
- Do structured external-memory systems improve long-horizon task success compared with raw conversation history?
- What new failure modes do memory systems introduce?

### Required output

Organize the answer by GAP 1 through GAP 6.

For each gap:

1. State whether the evidence base appears **strong, moderate, weak, or mostly conceptual**.
2. Identify the **3-8 strongest candidate sources**. Fewer is better than padding with weak sources.
3. For each source provide:
   - full citation;
   - publication date;
   - peer-reviewed / working paper / preprint / vendor report status;
   - DOI and canonical URL;
   - direct PDF URL when legally/publicly available;
   - whether the PDF appears redistributable and the license if obvious;
   - study design;
   - sample size and population;
   - task/domain;
   - exact model/tool/version when reported;
   - outcome measures;
   - key result(s), including quantitative effect sizes where available;
   - important limitations/boundary conditions;
   - what the source **does establish**;
   - what it **does not establish**;
   - which existing corpus item it confirms, contradicts, updates, or complicates;
   - page/table/figure locations for the key evidence when available.
4. Include at least one meaningful source/result that **pushes against** our preferred framing when such evidence exists.
5. Call out replication conflicts, contradictory findings, or results that depend strongly on model generation, worker expertise, task type, or incentives.
6. End each gap with a short **research verdict**: what we can probably say now, what remains too weak to claim, and what narrower follow-up search would be most valuable.

### Cross-gap synthesis

At the end, provide:

#### A. Source priority matrix

A table with columns:
- Source
- Gap(s)
- Evidence type
- Strength
- Recency
- Direct relevance to our operating model
- Must ingest / useful / optional

#### B. Missing-evidence warnings

List any claims or intuitions in our project that the literature does **not** currently support well. Say so plainly. Do not rescue the framework with speculation.

#### C. Unexpected findings

Surface evidence that does not fit the standard AI productivity / prompt-engineering narrative and that could materially change our report.

#### D. Follow-up research missions

Recommend 2-4 narrower Deep Research runs based on what remains unresolved after this search.

### Important behavior rules

- Do **not** write chapter prose.
- Do **not** invent a new five-step framework for me.
- Do **not** treat citations as decoration; read the actual primary sources.
- Distinguish a source's own data from claims it merely cites from someone else.
- Distinguish objective measurement from participant self-report.
- Distinguish correlation from causation.
- Preserve model/version/date because AI capability evidence ages fast.
- If a source is inaccessible or gated, give me the exact link and say what is needed so I can obtain/upload it.
- If strong evidence does not exist for one of these gaps, **say that instead of filling the hole with plausible bullshit.**

The goal is not to prove our framework. The goal is to make it survive contact with reality.
