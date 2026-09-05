# DR-0001 Audit Log

Before treating the Deep Research output as a trustworthy source-discovery packet, spot-check high-impact claims against the primary records.

This is not full ingestion. It is a sanity check on the researcher itself.

## 2026-09-05 spot-check

### UTBoost — PASS

Primary record: https://aclanthology.org/2025.acl-long.189/

Verified from ACL Anthology:

- ACL 2025 long paper;
- DOI `10.18653/v1/2025.acl-long.189`;
- 36 SWE-Bench task instances identified with insufficient tests;
- 345 erroneous patches had been incorrectly labeled as passing;
- corrections affected 40.9% of SWE-Bench Lite and 24.4% of SWE-Bench Verified leaderboard entries;
- 18 and 11 ranking changes respectively.

DR-0001's high-level summary matches the primary record.

### Designing Human-AI Collaboration — PASS

Primary record: https://www.nber.org/papers/w33949

Verified from NBER:

- NBER Working Paper 33949;
- DOI `10.3386/w33949`;
- June 2025 issue date, August 2026 revision;
- preregistered online fact-checking experiment;
- humans under-responded to AI predictions and reduced effort when shown confident predictions;
- the reported optimal policy automated confident AI cases and delegated uncertain cases to humans with the AI prediction disclosed;
- the incremental value of AI-assisting humans beyond selective automation was reported as negligible in this setting.

DR-0001's summary matches the current NBER abstract. Full methods still need PDF ingestion before EVD extraction.

### METR 2026 productivity-design update — PASS

Primary record: https://metr.org/blog/2026-02-24-uplift-update/

Verified from METR:

- published February 24, 2026;
- follow-on study included 57 experienced open-source developers across 143 repositories and 800+ tasks;
- METR explicitly describes the newer data as an unreliable signal of current productivity effects;
- participant/task selection against no-AI work is identified as a major source of bias.

DR-0001 correctly treats this as a methodological update rather than a clean new speedup estimate.

### Lost in the Noise / NoisyBench — PASS at abstract level

Primary record: https://arxiv.org/abs/2601.07226

Verified from arXiv:

- 11 datasets across RAG, reasoning, alignment, and tool-use settings;
- random documents, irrelevant chat histories, and hard-negative distractors;
- reported performance drops up to 80%;
- agentic workflows can amplify errors by over-trusting noisy tool outputs;
- paper reports an inverse test-time-computation trend under noisy contexts.

The exact model-by-model percentages in DR-0001 still require PDF/table verification before EVD ingestion.

### LLMs Corrupt Your Documents When You Delegate — PASS at primary publication level

Primary record: https://www.microsoft.com/en-us/research/publication/llms-corrupt-your-documents-when-you-delegate/

Verified from Microsoft Research:

- COLM 2026 publication;
- DELEGATE-52 spans 52 professional domains and evaluates 19 LLMs;
- frontier models listed include Gemini 3.1 Pro, Claude 4.6 Opus, and GPT 5.4;
- primary record reports roughly 25% average content corruption by the end of long delegated workflows for frontier models;
- degradation worsens with document size, interaction length, and distractor files;
- agentic tool use did not resolve the problem in the benchmark.

A Microsoft follow-up post explicitly frames the result as controlled evidence about long-horizon fidelity degradation rather than a universal claim about every delegated workflow.

## Audit verdict

The first five high-impact spot-checks found no obvious fabricated paper or headline-result mismatch. That increases confidence in DR-0001 as a **discovery packet**, but it does not promote its summaries into project evidence.

Next standard remains:

`candidate -> primary PDF -> methods/results/locator verification -> source record -> EVD`
