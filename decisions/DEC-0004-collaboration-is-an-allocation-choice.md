# DEC-0004 — Collaboration is an allocation choice, not a mandatory maturity step

```yaml
id: DEC-0004
date: 2026-09-05
status: accepted
title: "Treat collaborate as one human-AI allocation strategy rather than a required stage"

context: >
  The initial working model was written as Choose -> Ground -> Collaborate -> Verify -> Compound. That ordering risked
  teaching our own collaboration-heavy work style as a universal maturity path. DR-0001 surfaced two revised 2026
  primary studies—in fact checking and professional radiology—where selectively routing cases to either AI or humans
  can match or outperform blanket AI-assisted human judgment. Both primary sources have now been reviewed and
  normalized into source and atomic evidence records.

options_considered:
  - option: "Keep COLLABORATE as a required sequential stage"
    advantages:
      - simple memorable five-part sequence
      - matches much of our own high-iteration workflow
    problems:
      - overgeneralizes our preferred work style
      - human+AI is not uniformly the best allocation
      - turns a descriptive operating model into a maturity ladder without evidence
  - option: "Remove COLLABORATE entirely"
    advantages:
      - avoids privileging interaction intensity
    problems:
      - loses an important class of iterative/complementary workflows
      - sustained collaboration is empirically useful in some settings
  - option: "Keep COLLABORATE but make CHOOSE select the allocation mode"
    advantages:
      - preserves the useful concept without making it mandatory
      - allows human-only, AI-only, ask, explore, collaborate, delegate, route, and escalation workflows
      - fits the jagged-frontier and calibrated-reliance evidence better
    problems:
      - the five verbs become less literally sequential

decision: >
  Keep COLLABORATE as a major operating mode, but explicitly state that CHOOSE determines whether collaboration is
  appropriate. The framework must not imply that every task progresses from asking to collaborating to delegating,
  or that more interaction with AI is inherently more advanced. CHOOSE selects the human/AI allocation; GROUND,
  VERIFY, and COMPOUND apply to whatever allocation is selected.

why:
  - "The best human-AI collaboration may sometimes involve less collaboration."
  - "Task allocation is part of the intelligence of the workflow."
  - "Our own preferred style should not quietly become a universal law."
  - "EVD-0020 experimentally validates a fact-checking policy where selective automation captured essentially all of the value of direct assistance."
  - "EVD-0021 shows a professional-radiology setting where AI predictions did not improve average human performance and routing was often preferred."

rejected_because: []
supersedes: []
superseded_by: []
related_claims: []
related_sources:
  - agarwal-2026-designing-human-ai-collaboration
  - agarwal-2026-radiology
  - dellacqua-2025-cybernetic-teammate
related_evidence:
  - EVD-0020
  - EVD-0021
  - EVD-0011
related_commits: []
```

## Operational consequence

Do not draw the five verbs as a maturity staircase.

`CHOOSE` selects an allocation such as:

- human only;
- AI only / automation;
- ask;
- explore;
- collaborate;
- delegate;
- route cases dynamically;
- escalate by confidence/risk.

If we keep a five-part visual, it should make clear that **COLLABORATE is conditional**, not a compulsory checkpoint.
