# DR-0001 Intake Review

This file reviews the output of `DR-0001-core-evidence-gap-mapping.md` before any of its findings become canonical project evidence.

Deep Research did its job well: it found candidate primary sources that materially support, narrow, or attack the working framework. It also found several places where our current intuitions are ahead of the literature.

**Important:** this intake review is not an evidence record. Nothing below closes a research gap until the underlying primary source is opened, checked, normalized into `research/sources/`, and split into atomic `EVD` records.

## Overall verdict

DR-0001 was successful for exactly the reason the project wanted it to be successful: the most interesting findings are not the ones that say our framework is smart. They are the ones that force us to rewrite parts of it.

The biggest provisional corrections are:

1. **Verification should target the most objective *valid* layer available, not merely the cheapest deterministic layer.** A deterministic oracle with incomplete coverage can certify the wrong artifact.
2. **A second AI is not automatically independent verification.** Self-review bias is real, extra agents often fail to beat simpler baselines, and useful reviewer diversity appears failure-specific rather than guaranteed by a fresh session or different provider.
3. **COLLABORATE cannot be read as a maturity step everyone should pass through.** Several allocation studies suggest routing work to either the human or AI can outperform blanket human+AI assistance.
4. **“Challenge me” is more strongly supported as a persuasion mechanism than as an epistemic-improvement mechanism.** A critic can move beliefs and still be wrong.
5. **Modern context failure is not just a long-window problem.** Plausible distractors, stale state, and repeated long-horizon editing can actively degrade current frontier systems.
6. **COMPOUND cannot mean “remember more.”** Persistent memory needs supersession, invalidation, provenance, retrieval selectivity, and some way to forget.
7. **Productivity measurement becomes harder as agentic tools become more useful.** Parallelism, task substitution, selective task choice, review burden, and delayed maintenance costs are part of the effect rather than measurement noise we can simply wish away.

## Source-ingestion priority

### Batch A — framework breakers

Verify and ingest these first because they may change the operating model rather than merely decorate it.

| Candidate | Why first | Gap |
|---|---|---|
| Yu et al., **UTBoost** (ACL 2025) | Strong warning that deterministic tests can have incomplete oracles; hundreds of bad patches passed benchmark tests | GAP-002 |
| Zhang et al., **Stop Overvaluing Multi-Agent Debate** (2025) | Direct counterexample to “more agents/review = better”; tests model heterogeneity | GAP-001 / GAP-009 |
| Agarwal, Moehring & Wolitzky, **Designing Human-AI Collaboration** (rev. 2026) | Suggests selective automation/routing can beat blanket assistance | GAP-005 |
| Agarwal et al., **Radiology** (rev. 2026) | Human+AI did not automatically beat routing; correlated information and signal combination matter | GAP-005 |
| METR, **2026 productivity experiment design update** | Changes how the core 2025 slowdown result should be interpreted; task selection/parallel agents break simple timing designs | GAP-004 |
| Laban et al., **LLMs Corrupt Your Documents When You Delegate** (COLM 2026) | Direct challenge to long unattended delegation using current frontier models | GAP-005 / GAP-006 |
| Lee et al., **Lost in the Noise / NoisyBench** (rev. 2026) | Modern-model evidence that plausible distractors can cause large degradation | GAP-006 |
| Chao et al., **STALE** (2026) | Memory retrieval can succeed while stale state still wins; directly relevant to our second-brain design | GAP-006 / GAP-007 |

### Batch B — verification mechanics

| Candidate | Why | Gap |
|---|---|---|
| Lin et al., **CriticBench** (ACL 2024) | Treats critique/correction as separable capabilities and reviewer pairing as important | GAP-001 |
| Xu et al., **Pride and Prejudice** (ACL 2024) | Self-refinement can amplify self-bias; genuinely better external feedback matters | GAP-001 |
| Khan et al., **Debating with More Persuasive LLMs** (ICML 2024) | Strong controlled evidence that adversarial debate can improve weak oversight under specific information asymmetry | GAP-001 |
| Jung et al., **Trust or Escalate** (2024) | Useful evidence for abstention/selective escalation instead of all-or-nothing review | GAP-002 / GAP-005 |
| Cihan et al., **Evaluating LLMs for Code Review** (2025) | AI review useful but too inaccurate to treat as a standalone approval gate | GAP-002 |
| Wang et al., **Chain-of-Models** (2026 preprint) | Highly relevant cross-model auditing result, but provisional and failure-specific | GAP-001 |

### Batch C — productivity and allocation

| Candidate | Why | Gap |
|---|---|---|
| Cui et al., **Effects of Generative AI on High-Skilled Work** (Management Science 2026) | Large randomized developer field experiments; strong counterweight to simplistic METR reading | GAP-004 |
| Dillon et al., **Shifting Work Patterns with Generative AI** (2025) | Objective time-use changes without obvious equivalent increase in broad work output | GAP-004 |
| Xu et al., **Maintenance Burden** (2025 preprint) | Candidate evidence that generation gains may shift review/rework onto core maintainers | GAP-004 |
| Caplin et al., **ABCs of Who Benefits from Working with AI** (2024) | Calibration and self-knowledge appear important to extracting value | GAP-005 |
| Biswas et al., **Belief Updating and Delegation** (2026) | Users may carry global AI beliefs across domains instead of recalibrating to the jagged frontier | GAP-005 |

### Batch D — antagonistic AI / persuasion

These matter, but they should not be allowed to quietly turn “belief change” into “better reasoning.”

- Boissin et al., PNAS Nexus 2025
- Salvi et al., Nature Human Behaviour 2025
- Ashktorab et al., CHIWORK 2025
- Buçinca et al., CSCW 2021
- Costello et al., Science 2024 only with the 2026 Expression of Concern attached to the source record

## Proposed framework changes — do not merge into canonical guidance yet

These are decision candidates pending primary-source ingestion:

### VERIFY

Current wording:

> Use the cheapest reliable verification layer available.

Proposed correction:

> Use the most objective **valid** verification layer available, then escalate based on residual uncertainty, error cost, and what the previous layer cannot observe.

Why the distinction matters: cheap deterministic checks are excellent only for properties their oracle actually specifies. Passing tests is not equivalent to correctness if the tests are incomplete.

### COLLABORATE

The five verbs should not accidentally read as a required sequential maturity ladder.

`CHOOSE` may choose:

- human only;
- AI only / automation;
- ask;
- explore;
- collaborate;
- delegate;
- route/escalate dynamically.

Collaboration is one allocation strategy, not the moral center of the framework.

### VERIFY — independent critics

Replace the intuitive rule “use a separate model/context” with a narrower hypothesis:

> A reviewer is valuable to the extent that it contributes independent evidence, different failure sensitivities, or adversarial incentives.

A fresh window is not epistemic independence.

### COMPOUND

`COMPOUND` should eventually mean preserving **useful, revisable state**, not accumulating history.

Any project-memory recommendation should account for:

- provenance;
- freshness;
- supersession;
- invalidation/deletion;
- retrieval selectivity;
- negative transfer;
- conflict resolution.

## Research holes that remain open after DR-0001

DR-0001 found useful literature, but it also made several holes cleaner rather than closing them.

### The cleanest experimental hole in the project

We still do not have a convincing factorial comparison of:

- producing model self-review;
- fresh-session same-model blind review;
- same-model review with the full prior conversation;
- different-model same-family review;
- cross-family review;
- heterogeneous committee;
- expert human review.

The especially interesting variable is **critic context contamination**. Does seeing the user's/model's prior reasoning expose bad assumptions, or anchor the critic into the same frame?

### Verification economics

We still lack an end-to-end cost/recall comparison of deterministic checks, AI review, selective human escalation, and full human review across different error classes.

### Devil's advocate versus truth tracking

We found persuasion and overreliance work. We still need objectively scoreable decision/forecast studies where a critic can be measured on whether it moves a human **toward truth rather than merely away from their starting belief**.

### Project memory

We now have much better evidence that stale/noisy memory can hurt. We still do not have good longitudinal professional evidence that our preferred versioned source/evidence/decision/context-pack architecture improves months-long work.

That is fine. The repo itself can become a field case study, but it must be labeled as such.

## Next action

Do **not** write claims from this report yet.

Next pipeline:

`DR candidate -> open primary source -> verify methods/results/locator -> source record -> atomic EVD records -> update gap -> propose/review claim`

Start with Batch A. Only after those sources are ingested should we decide whether to modify `workflow/VERIFICATION.md`, `PROJECT_CHARTER.md`, or the five-part operating model.
