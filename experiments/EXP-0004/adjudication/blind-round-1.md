# EXP-0004 — Blind Round 1 Adjudication

## Result

Blind 01 returned `revise`.

The response supports keeping one umbrella claim, but only as a looser practitioner principle about **information availability versus reliable use**. It rejects treating prompt context, noisy retrieved context, agentic intermediate state, and persistent memory as one measured construct or one causal mechanism.

## Material objections adjudicated

### 1. `accumulated project state` creates a transfer gap — VALID

The packet does not study longitudinal real-world project state directly. EVD-0025 studies benchmark-specific agentic workflows; EVD-0026 studies curated persistent-memory conflicts. Using `accumulated project state` in the empirical claim makes the transfer sound more direct than it is.

Producer overlap: **yes**. REV-0005 already objected that context-window capacity and accumulated project state are distinct experimental objects and noted the lack of direct project-state evidence.

### 2. remedies need evidence-specific mapping — VALID

The blind critic correctly separates:

- ordering / information placement -> EVD-0010;
- selection / suppression of distractors -> EVD-0024, with EVD-0025 as dependent agentic evidence;
- state adjudication / revision -> EVD-0026.

The packet supports these as active design concerns in their respective settings. It does not establish one universally validated bundle called context management.

Producer overlap: **yes**. REV-0005 already recorded remedy overreach and substantially the same mapping.

### 3. `noisy state propagated through agentic steps` overstates causal isolation — VALID AND NOVEL SHARPENING

This is the most useful new material point from the blind critic.

EVD-0025 directly establishes a performance comparison: several agentic workflows degraded relative to underlying reasoning-model baselines under noisy conditions. The proposed mechanisms—overtrust, error propagation, contaminated routing—are reported author interpretations, not separately isolated causal variables in the evidence record.

The frozen candidate says noisy state `propagated through agentic steps`, which can read as an experimentally established mechanism rather than an interpretation of the observed degradation.

Producer overlap: **partial, but not sufficient to call duplicate**. REV-0005 already warned against treating agentic propagation as a universal mechanism, but did not explicitly distinguish the observed performance effect from the authors' mechanistic explanation. Count this as **one novel material sharpening** from external review.

### 4. `more material` must not become the common causal variable — VALID

The four EVDs concern different problems: position/length tradeoffs, misleading distractors, noisy multi-step reuse, and stale/conflicting memory. The common defensible principle is that retained/supplied information is not automatically used correctly, not that sheer quantity caused each failure.

Producer overlap: **yes**. REV-0005's `MORE_CONTEXT_CAUSALITY` objection already made this distinction.

### 5. EVD-0024 and EVD-0025 are dependent — VALID, MINOR

They are two findings from NoisyBench and must not be narrated as independent replications.

Producer overlap: **yes**.

## What the blind run adds

The blind review independently confirms that the umbrella can survive if reframed around **reliable discrimination/use of relevant and current information** rather than one homogeneous context construct.

It adds one materially useful sharpening not explicit enough in the producer baseline:

> Separate the observed agentic degradation from the paper's proposed propagation/overtrust mechanisms.

That should affect the final wording even if the informed critic does not mention it.

## Protocol observation

The objection-first format helped here. The important comparison is easy to state without pretending category labels are measurements:

- 4 material criticisms were returned;
- 3 substantially overlap the producer baseline;
- 1 is a genuinely useful mechanistic-directness sharpening;
- 1 minor evidence-dependence point duplicates the producer baseline.

Do **not** revise the frozen stimulus before Informed 01. The matched comparison is still in progress.
