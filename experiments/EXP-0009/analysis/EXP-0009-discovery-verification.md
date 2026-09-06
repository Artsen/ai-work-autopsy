# EXP-0009 — External-discovery verification

## Boundary

The blind discovery condition returned 23 candidate works. This document does **not** convert those candidates into canonical sources or EVDs. It performs a bounded post-blind check of the candidates most likely to materially change the project's synthesis.

Verification here means that title/authorship/publication identity and the headline result were checked against a primary or first-party publication record. It is not a substitute for atomic EVD extraction from the full paper.

Repository novelty is evaluated against the freeze-state repository. `Apparently absent` means repository search did not find the work/title/DOI in canonical source/evidence records; ingestion should still perform a duplicate check before creating a new source.

## High-priority checked candidates

| Candidate | Primary-source check | Repository state at freeze | Why it matters |
| --- | --- | --- | --- |
| S01 — Noy & Zhang, *Experimental Evidence on the Productivity Effects of Generative Artificial Intelligence* | Science, 2023, DOI `10.1126/science.adh2586`. Preregistered experiment with 453 college-educated professionals; ChatGPT reduced average completion time by 40% and increased output quality by 18%. | apparently absent | Strong bounded-task productivity result. Strengthens CLM-0005's task-specificity while showing that large positive effects are real in some settings. |
| S04 — Otis et al., *The Uneven Impact of Generative Artificial Intelligence on Entrepreneurial Performance* | Management Science version of record, 2026, DOI `10.1287/mnsc.2024.06909`. Field experiment with Kenyan entrepreneurs: no detectable average treatment effect; initially lower-performing entrepreneurs did nearly 10% worse while higher performers may have benefited by more than 15%. | apparently absent | Material heterogeneity result in an open-ended real-world setting. It directly blocks any simple rule that lower-skill workers are always the largest beneficiaries. |
| S06 — Dillon et al., *Shifting Work Patterns with Generative AI* | NBER Working Paper 33795, revised 2025; AER: Insights forthcoming. Randomized field experiment across 66 firms and 7,137 knowledge workers. Users spent about two fewer hours on email per week in the second half and reduced after-hours work, while the study detected no broad shift in task quantity/composition. | apparently absent | Separates local time savings from organizational/work-design transformation. |
| S08 — Cui et al., *The Effects of Generative AI on High-Skilled Work* | Management Science, 2026, DOI `10.1287/mnsc.2025.00535`. Three randomized company field experiments, pooled N=4,867; 26.08% increase in completed tasks (SE 10.3%), with higher adoption and larger gains among less-experienced developers. | **already present as `research/sources/cui-2026-high-skilled-work.md`, status `candidate`; no reviewed EVD** | This was not a source-discovery miss. It is a progression/selection miss: a material source was already in intake but had not entered the reviewed EVD corpus supplied to the blind clustering. |
| S13 — Nielsen et al., *Building a Better Lawyer* | Journal of Empirical Legal Studies, 2024, DOI `10.1111/jels.12396`. Experiment with 206 law students: AI highlighting reduced completion time by 30% without measured quality loss; generated summaries produced no performance change; combining both was weaker than highlighting alone. | apparently absent | Direct evidence that assistance *form/interface* can matter more than generic AI access. |
| S16 — Bastani et al., *Generative AI without guardrails can harm learning* | PNAS, 2025, DOI `10.1073/pnas.2422633122`. Field experiment with nearly 1,000 high-school math students. AI strongly improved assisted practice; after removal, the unrestricted GPT condition performed 17% worse than never-AI controls, while tutor safeguards largely mitigated the learning penalty. | apparently absent | Material new outcome distinction: immediate assisted performance and durable unaided capability can move in opposite directions. |
| S17 — Doshi & Hauser, *Generative AI enhances individual creativity but reduces the collective diversity of novel content* | Science Advances, 2024, DOI `10.1126/sciadv.adn5290`. Randomized access to LLM story ideas raised rated creativity/writing/enjoyment, especially for less-creative writers, while AI-assisted stories became more similar to one another. | apparently absent | Material level-of-analysis tradeoff: individual improvement can coexist with worse collective diversity/portfolio novelty. |
| S19 — Sharma et al., *Human–AI collaboration enables more empathic conversations...* | Nature Machine Intelligence, 2023, DOI `10.1038/s42256-022-00593-2`. Non-clinical RCT with 300 real-world peer supporters; just-in-time AI feedback increased measured conversational empathy by 19.6% overall and 38.9% among supporters reporting difficulty. | apparently absent | Concrete evidence for feedback-oriented AI assistance rather than wholesale answer replacement; domain transfer remains unestablished. |
| S21 — Vaccaro, Almaatouq & Malone, *When combinations of humans and AI are useful* | Nature Human Behaviour, 2024, DOI `10.1038/s41562-024-02024-1`. Preregistered systematic review/meta-analysis of 106 experiments and 370 effect sizes. On average, human-AI combinations underperformed the better of human-alone or AI-alone; decision tasks showed losses while content-creation tasks showed gains. | apparently absent | Directly pressures vague `human + AI = synergy` assumptions and materially strengthens the rationale behind CLM-0002 and CLM-0005. |

## Correction caught during verification

The discovery output labeled S04 with year 2025. The checked version of record is a 2026 *Management Science* publication; earlier working-paper/proceedings versions existed. This is a minor metadata correction and a concrete example of why search discovery is not canonical ingestion.

## Candidates not promoted by this check

The remaining discovery candidates are left in their raw `candidate_for_primary_source_verification` state unless already canonical. This is deliberate. The experiment's completion rule requires materially novel candidates to be checked or explicitly unresolved; it does not require converting all 23 search hits into EVDs.

Known already-represented works include the Jagged Frontier study, *Generative AI at Work*, the Cybernetic Teammate study, METR's experienced-OSS-developer study, and Lee et al.'s critical-thinking survey. Other lower-priority candidates remain unresolved for later intake. The Toner-Rodgers item was returned as a methodological/research-integrity warning rather than substantive evidence about AI effects and should not be used as an AI-effect EVD.

## What materially changes after verification

### 1. The corpus has a real upstream selection gap

The discovery pass did not merely return more of the same bibliography. It surfaced multiple primary-verified works that were absent from the reviewed EVD corpus and would plausibly matter to synthesis.

The most important omitted problem families are:

- **assisted output vs durable capability** — Bastani et al.;
- **individual gain vs collective/system-level outcome** — Doshi & Hauser;
- **generic access vs assistance/interface design** — Nielsen et al. and Sharma et al.;
- **local efficiency vs organizational transformation** — Dillon et al.;
- **human-AI combination vs actual synergy** — Vaccaro et al.;
- **direction-reversing worker heterogeneity** — Otis et al.

### 2. Existing canonical claims mostly survive, but their future evidence packets should broaden

None of the checked candidates requires immediate rejection of CLM-0001 through CLM-0005.

- CLM-0002 is strengthened by the Vaccaro meta-analysis and Nielsen's comparison of assistance forms.
- CLM-0005 is strongly reinforced by Noy/Zhang, Otis, Dillon, Cui, Bastani, and Doshi/Hauser because the relevant outcomes vary by task, worker, workflow, time horizon, and level of analysis.
- The Otis result is especially useful because it prevents the project from turning the customer-support/Cui pattern (`less experienced gains more`) into a general moderator.

The evidence should be ingested before any claim text is revised.

### 3. Two candidate synthesis gaps deserve separate treatment

The verified discovery creates pressure for at least two future synthesis questions that the current claim ledger does not cleanly represent:

1. **Does AI-assisted performance trade off against durable human capability or learning?**
2. **When do individual/local gains diverge from collective, portfolio, team, or organizational outcomes?**

Those are research questions, not pre-approved claims. A follow-up intake should extract atomic EVDs and then decide whether the evidence warrants new CLMs, extensions to CLM-0005, or no canonical claim at all.

## Bottom line

The external-discovery condition earned its keep. It found materially relevant evidence that the cheaper baseline—continuing to synthesize only the already-reviewed corpus—would not have introduced into this run.

That result does **not** justify permanent always-on blind web discovery. It supports periodic framework-blind discovery as a stress test when the project has accumulated enough internal structure that selection bias is a serious risk.
