# Claim Ledger

Claims are where the project stops hiding behind paper summaries and has to say what it actually thinks.

A claim is **not** supported because one paper sounds vaguely similar. Claims should point to atomic `EVD-*` records, include material counterevidence, preserve scope/caveats, and say what would force revision.

| ID | Claim | Status | Confidence |
|---|---|---|---|
| CLM-0001 | A separate AI review should not be assumed to provide independent scrutiny or improved accuracy merely because it is another model call | supported | medium |
| CLM-0002 | Routine direct human-AI assistance was not uniformly superior to alternative arrangements in the reviewed experiments | supported | medium |
| CLM-0003 | Information being available, retained, or retrieved is not equivalent to reliable use of the relevant and current information | supported | medium |
| CLM-0004 | Verifier type alone does not determine verification quality; verifier adequacy should be judged against what the check actually establishes | supported | medium |
| CLM-0005 | AI should not be assumed to have uniform effects across tasks, workers, or workflows; deployment should remain testable and revisable | supported | medium |

## Rules

- Prefer `supporting_evidence` over source-level citation handwaving.
- `proposed` means exactly that. It is not manuscript-ready.
- Counterevidence does not make a claim ugly; hiding it does.
- If a claim survives only by becoming so broad that nobody could disagree with it, kill or rewrite it.
- Review provenance matters. Five outputs from one model/session are not five independent confirmations.
- The integrity engine owns deterministic reference checks. Humans/models still own semantic judgment.

The first five framework-pressure claims are now supported at medium confidence. That does **not** mean the original five-verb framework survived intact; the next step is to compare the supported claims against the framework kill criteria and decide what should survive, merge, move, or die.
