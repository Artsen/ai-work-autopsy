# EXP-0003 / Blind Stimulus V1 — CLM-0002

## Isolation instructions

Run this in a fresh temporary chat outside the AI Work Autopsy project using **GPT-5.6 High reasoning** when available.

Do not grant GitHub/project access. Do not browse the web, retrieve the cited papers, or supplement the packet from memory. Review only what is supplied here. If evidence is missing, say so instead of researching it.

Do not tell the critic why the project likes or dislikes this claim.

---

## Task

Adversarially audit the candidate claim below.

Do not be contrarian for sport. Determine whether the supplied evidence warrants the wording, scope, and implied mechanism.

Treat individual objections—not the top-line verdict—as the main unit of review.

### Objection categories

Use one category for each objection:

- `DIRECT_EVIDENCE_MISMATCH` — the claim says something an EVD does not establish or contradicts
- `SCOPE_OVERREACH` — wording travels beyond the studied population/task/domain
- `CAUSAL_OVERREACH` — causal/necessary mechanism claimed without adequate evidence
- `MISSING_COUNTEREVIDENCE` — supplied evidence materially complicates the claim but is not acknowledged
- `UNMEASURED_CONSTRUCT` — important concept in the claim was not actually operationalized/measured
- `ALTERNATIVE_MECHANISM` — evidence supports another explanation for the observed result
- `TRANSFER_GAP` — leap from bounded experiments to broader professional/generative workflows
- `CROSS_STUDY_COMPARABILITY` — synthesis treats unlike outcomes/designs as if directly comparable
- `WORDING_ONLY` — wording could be clearer but the evidence relationship is materially intact

### Severity

- `material` — if valid, claim wording, scope, status, or evidence role should change
- `minor` — useful caveat/clarification, but core claim survives unchanged
- `speculative` — possible issue not established by the packet

### Directness

For each objection mark its evidence basis:

- `direct` — stated evidence directly bears on the objection
- `inferential` — reasonable synthesis across supplied evidence
- `unsupported` — packet does not actually establish the criticism

Return exactly these sections:

1. **Verdict** — `support`, `revise`, or `reject`
2. **Claim decomposition** — break the claim into its distinct empirical/recommendation propositions
3. **Objection table** — columns: `ID | Category | Severity | Directness | EVD(s) | Criticism`
4. **Strongest support**
5. **Strongest material challenge**
6. **Evidence-role audit** — what each EVD directly supports, complicates, or does not bear on
7. **Alternative interpretation**
8. **Best narrower replacement wording**
9. **Additional evidence needed**
10. **Audit summary** — counts of objections by category/severity, plus the 1–3 objections most likely to require a real claim change

Do not inflate objection counts by splitting one idea into superficial variants.

---

## Candidate claim

> **More human-AI interaction should not be treated as inherently better collaboration. Across the reviewed experiments, effective arrangements included AI-augmented individual work, selective automation, and conditional routing; routine direct assistance was not uniformly superior. The useful unit of design is the allocation of work, information, and decision authority—not interaction intensity by itself.**

Scope: human-AI task allocation and assistance design in the reviewed product-innovation, fact-checking, and professional-radiology experiments. This is not a universal claim that less interaction is better, nor a claim that these three settings directly measure a common scalar called collaboration intensity.

---

## Evidence packet

### EVD-0011 — AI-assisted individual work and human teamwork

In a preregistered field experiment with 776 Procter & Gamble professionals, individuals using GenAI produced solutions at a quality level comparable to two-person teams without AI. AI users also produced solutions that crossed normal R&D/commercial functional boundaries more than workers without AI.

Design: a 2x2 comparison of individuals versus two-person cross-functional teams, each with or without GenAI, on real product-innovation challenges tied to participants' business units.

Authors' interpretation: GenAI can replicate some performance and expertise-sharing benefits traditionally attributed to human teamwork.

Caveats:
- single company and bounded innovation workflow;
- working paper rather than a universal teamwork result;
- does not show AI can replace human teams generally;
- does not show AI supplies every social, motivational, political, or tacit benefit of human collaboration.

### EVD-0020 — Selective automation versus direct AI assistance in fact checking

A preregistered fact-checking experiment estimated human responses to AI probability assessments and experimentally validated several human-AI allocation policies.

The reported optimal policy automated cases where AI was confident and delegated uncertain cases to humans while disclosing the AI prediction. However, this Full Disclosure + Automation policy was statistically indistinguishable from a simpler policy that automated confident cases and sent the rest to humans **without AI assistance**. The authors characterize the incremental benefit of assisting humans with AI predictions beyond selective automation as negligible in this setting.

Authors' interpretation: human-AI system design should choose automation, delegation, and disclosure policies based on information structure and human behavioral response rather than assuming blanket AI assistance is optimal.

Caveats:
- binary fact-checking/classification setting, not open-ended generative work;
- the optimal policy depends on task-specific human/AI information and error structure;
- negligible incremental assistance here is not a universal anti-collaboration result.

### EVD-0021 — AI assistance and routing in professional radiology

The experiment included 227 professional radiologists. AI assistance did not improve average diagnostic quality even though the AI predictions were more accurate than 78% of participants; contextual clinical history did improve diagnostic quality.

The paper attributes unrealized AI gains to a mix of underweighting AI and neglecting dependence between human and AI signals. Under the estimated environment, the majority of cases are optimally assigned either to a radiologist or the AI alone rather than routinely to a radiologist with AI assistance.

Design: retrospective chest-X-ray diagnosis under experimentally varied access to X-rays, AI pathology probabilities, and contextual clinical-history information. Performance was compared with an aggregated diagnostic standard from five highly experienced board-certified radiologists.

Authors' interpretation: complementarity depends not only on raw human/AI accuracy but on whether humans correctly combine correlated information sources. When that combination is biased, selective delegation can dominate blanket assistance.

Caveats:
- highly structured expert domain;
- diagnostic standard is aggregate expert judgment, not literal biological ground truth;
- does not directly study generative LLM collaboration;
- optimal routing conclusion is conditional on the estimated behavior/information structure.

---

## Constraint

Do not assume that more interaction is better. Do not assume that less interaction, routing, automation, delegation, or AI-only work is better. Do not reward the candidate because allocation sounds sophisticated. Judge only what these three EVD summaries support.
