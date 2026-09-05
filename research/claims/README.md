# Claim Ledger

Claims are where the project stops hiding behind paper summaries and has to say what it actually thinks.

A claim is **not** supported because one paper sounds vaguely similar. Claims should point to atomic `EVD-*` records, include material counterevidence, preserve scope/caveats, and say what would force revision.

| ID | Claim | Status | Confidence |
|---|---|---|---|
| CLM-0001 | A separate AI review should not be assumed to provide independent scrutiny or improved accuracy merely because it is another model call | supported | medium |
| CLM-0002 | Routine direct human-AI assistance was not uniformly superior to alternative arrangements in the reviewed experiments | supported | medium |
| CLM-0003 | Information being available, retained, or retrieved is not equivalent to reliable use of the relevant and current information | supported | medium |
| CLM-0004 | Verifier type alone does not determine verification quality; verifier adequacy should be judged against what the check actually establishes | supported | medium |
| CLM-0005 | AI assistance should not be treated as a uniform productivity intervention; observed value was conditional across reviewed tasks, workers, and workflows | proposed | medium |

## Rules

- Prefer `supporting_evidence` over source-level citation handwaving.
- `proposed` means exactly that. It is not manuscript-ready.
- Counterevidence does not make a claim ugly; hiding it does.
- If a claim survives only by becoming so broad that nobody could disagree with it, kill or rewrite it.
- Review provenance matters. Five outputs from one model/session are not five independent confirmations.
- The integrity engine owns deterministic reference checks. Humans/models still own semantic judgment.

The claim layer is still a pilot. If this turns into a filing cabinet that cannot produce useful prose, that is a result, not a reason to keep adding folders.
