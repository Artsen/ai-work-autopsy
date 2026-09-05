# DEC-0004 — Collaboration is an allocation choice, not a mandatory maturity step

```yaml
id: DEC-0004
date: 2026-09-05
status: proposed
title: "Treat collaborate as one human-AI allocation strategy rather than a required stage"

context: >
  The current working model is Choose -> Ground -> Collaborate -> Verify -> Compound. DR-0001 surfaced candidate
  experiments in fact checking and radiology where selectively routing cases to either AI or humans can outperform
  blanket AI-assisted human judgment. This creates a risk that the framework's sequential wording accidentally teaches
  that more human-AI interaction is inherently more mature or better.

options_considered:
  - option: "Keep COLLABORATE as a required sequential stage"
    advantages:
      - simple memorable five-part sequence
      - matches much of our own high-iteration workflow
    problems:
      - may overgeneralize our preferred work style
      - human+AI is not uniformly the best allocation
      - risks turning a descriptive framework into a maturity ladder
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
      - fits the jagged-frontier idea better
    problems:
      - the five verbs become less literally sequential

decision: >
  PROPOSED pending primary-source ingestion. Keep COLLABORATE as a major operating mode, but explicitly state that
  CHOOSE determines whether collaboration is appropriate. The framework should not imply that every task progresses
  from asking to collaborating to delegating, or that more interaction with AI is inherently more advanced.

why:
  - "The best human-AI collaboration may sometimes involve less collaboration."
  - "Task allocation is part of the intelligence of the workflow."
  - "Our own preferred style should not quietly become a universal law."

rejected_because: []
supersedes: []
superseded_by: []
related_claims: []
related_sources:
  - agarwal-2026-designing-human-ai-collaboration-candidate
  - agarwal-2026-radiology-candidate
  - dellacqua-2025-cybernetic-teammate
related_commits: []
```

## Acceptance gate

Verify the revised 2026 primary papers and ingest their experimental details before marking this accepted or changing the project charter.
