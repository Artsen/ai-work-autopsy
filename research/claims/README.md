# Claim Ledger

Claims are where the project stops hiding behind paper summaries and has to say what it actually thinks.

A claim is **not** supported because one paper sounds vaguely similar. Claims should point to atomic `EVD-*` records, include material counterevidence, preserve scope/caveats, and say what would force revision.

In the current ledger, **supported** means: **supported at its current wording and scope by the currently reviewed corpus** under the project's current evidence/review policy. It does not mean proven, universally true, independently replicated, temporally stable, or high-confidence.

| ID | Claim | Status |
|---|---|---|
| CLM-0001 | A separate AI review should not be assumed to provide independent scrutiny or improved accuracy merely because it is another model call | supported |
| CLM-0002 | Routine direct human-AI assistance is not uniformly superior to alternative arrangements; augmentation does not imply synergy | supported |
| CLM-0003 | Information being available, retained, or retrieved is not equivalent to reliable use of the relevant and current information | supported |
| CLM-0004 | Verifier type alone does not determine verification quality; verifier adequacy should be judged against what the check actually establishes | supported |
| CLM-0005 | AI effects should not be assumed to transfer uniformly across tasks, populations, assistance designs, outcomes, or time horizons | supported |
| CLM-0006 | Better assisted performance does not by itself establish better later unaided human performance | supported |
| CLM-0007 | Individual or local gains do not by themselves establish collective or organizational improvement | supported |

## Rules

- Prefer `supporting_evidence` over source-level citation handwaving.
- `proposed` means exactly that. It is not manuscript-ready.
- Counterevidence does not make a claim ugly; hiding it does.
- If a claim survives only by becoming so broad that nobody could disagree with it, kill or rewrite it.
- Review provenance matters. Five outputs from one model/session are not five independent confirmations.
- The integrity engine owns deterministic reference/state checks. Humans/models still own semantic judgment.
- Uncertainty belongs in scope, caveats, counterevidence, assumptions, revision conditions, wording risks, evidence relationships, and review provenance—not in an uncalibrated claim-level confidence scalar.

Historical experiments and adjudications may still say that a claim was promoted at `medium confidence`; those are preserved records of what the project said at the time, not current canonical confidence assertions.
