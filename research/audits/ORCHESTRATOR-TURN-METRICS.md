# Orchestrator Turn Metrics

## Scope

Descriptive metrics from the full ADAM 2 export only. ADAM 2 is used because its export is sequential enough to treat visible human/assistant pairs as turn pairs. ADAM 1 is not used for sequence metrics because its export has known ordering irregularities.

These metrics describe message shape, not contribution, cognition, autonomy, or causal value.

## Pair counts

The full ADAM 2 export contains **32 complete visible human -> ADAM pairs** plus one trailing human turn without a subsequent visible ADAM response in the export.

Across the 32 complete pairs:

- median human turn: **58 words**;
- median visible ADAM response: **757 words**;
- human turns at 25 words or fewer: **12 / 32**;
- human word-count range: **3 to 753**;
- visible ADAM word-count range: **47 to 2,047**;
- total visible human words across paired turns: **5,862**;
- total visible ADAM words across paired turns: **25,396**.

The asymmetry is large but must not be interpreted as a ratio of intellectual contribution. Many of the longest human turns are terminal/local execution receipts, while several of the shortest turns cause large project-state changes.

## Examples of tiny steering turns

- `Okay my dude, take a wheel` — 6 counted words in the export; followed by a work interval reporting closure/merge of the prior lane, opening of the next dependency, and a bounded local task.
- `Sounds good, please continue` — 4 words; followed by a long project update/work interval.
- `Great! Now what?` — 3 words; used as a sequencing delegation rather than a substantive task specification.
- `nice lets keep going!` — 4 words; another continuation signal rather than a full prompt.

## Examples of large human turns that are mostly receipts

Several 400–750-word human turns are PowerShell/Astra execution outputs. Their size reflects returned machine/process state, not a long human-designed specification.

This is why a raw token-share comparison would be especially misleading in this project: the human can contribute a six-word control signal or paste a 700-word terminal receipt, while ADAM may do substantial decomposition/tool work before the visible reply.

## Better attribution variables

For manuscript/process analysis, use these questions instead of word count:

1. **Who introduced or noticed the problem?**
2. **Who decomposed the problem into executable work?**
3. **Who executed each bounded part?**
4. **Who decided what the result changed?**
5. **What durable project state changed because of the turn?**
6. **Did a later human/external result accept, reject, or redirect that decomposition?**

## Timing caveat

The visible response is not the full ADAM work interval. The human reports that ADAM frequently spent substantial time using tools before responding. Commits or GitHub mutations within that interval can therefore be part of the response-producing work even if their timestamps precede the visible response text.

Likewise, local Astra/Codex commits should be treated as separate worker intervals when the chat explicitly routes work out to the local agent and later receives the receipt.

## Allowed manuscript use

Safe:

> In the sequential ADAM 2 export, the median human turn was 58 words and the median visible orchestrator response was 757; twelve of thirty-two human turns were twenty-five words or fewer. Several short turns nonetheless preceded substantial repository work, so token share was a poor description of who changed the project's direction.

Do not use these metrics to claim:

- the AI did `X%` of the thinking;
- the human contributed only a minority of the intellectual work;
- sparse steering is generally sufficient for autonomous research;
- long responses imply greater value or autonomy.
