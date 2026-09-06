# EXP-0009 — Blind clustering unblinding and correspondence

## Execution receipt

This analysis unblinds only after both frozen EXP-0009 conditions completed successfully.

- run: `20260906T212012Z-adf6e1fc`
- harness commit: `befa5b07047d3a2962c2abbd2b02f464bb600ff1`
- result commit: `bd087ea753c6bac3b57fc0e2c505cb5fb03bf658`
- blind corpus: 98 reviewed EVD records across 73 opaque source families
- clustering condition: GPT-5.6 Sol / High, stateless, no tools, `store: false`, zero retries
- output: 15 clusters, 0 orphans, 10 cross-cutting relations, 6 forced-fit warnings, 11 missing-evidence questions
- compact-ontology verdict returned by the blind condition: `ambiguous`

The blind output is one model-produced synthesis, not a human qualitative-analysis gold standard and not an independent replication of any other model result.

## What the blind map actually did

The clustering did **not** recover one small top-level framework. It produced two broad areas with many internal distinctions:

1. technical/methodological mechanisms for provenance, claim/evidence semantics, integrity, evaluation, memory, and observability; and
2. empirical human-AI work involving oversight, allocation, workplace performance, trust/metacognition, and adoption practice.

That shape is unsurprising in one respect: the frozen corpus includes the large DR-0002 prior-art batch, so a substantial portion of the blind map is a map of methodological infrastructure rather than a taxonomy of human-AI work alone. The result therefore cannot be read as `15 blind clusters beat 5 canonical claims`. The five canonical claims are bounded synthesis claims, not an asserted exhaustive ontology.

## Post-unblinding correspondence

| Blind cluster | Closest current project object | Correspondence | Adjudication |
| --- | --- | --- | --- |
| C01 Claim and evidence semantics | DEC-0007/DEC-0012 and evidence architecture | no current claim counterpart | Methodological/architecture cluster. Do not manufacture a CLM merely to make the ledgers line up. |
| C02 Workflow provenance models and interchange | DR-0002 / DEC-0011 boundary work | no current claim counterpart | Prior-art/architecture cluster; not a human-AI-effect claim. |
| C03 Runtime telemetry and observability | architecture work | no current claim counterpart | Useful implementation family, but the blind output itself notes absence of comparative evidence that telemetry improves outcomes. |
| C04 Research packaging and reproducible compendia | auditability/research-package architecture | no current claim counterpart | Infrastructure cluster. |
| C05 Artifact identity and attestations | DEC-0007 / DEC-0011 integrity boundary | no current claim counterpart | Reinforces the existing distinction that identity/integrity does not establish truth or support. |
| C06 Provenance-based runtime enforcement | one Agent-Sentry source family | no current claim counterpart | Too source-concentrated to promote into a general project claim. |
| C07 Temporal memory and state revision | CLM-0003 plus source-state architecture | `partial_correspondence` | Cleanly recovers the stale-state/persistent-memory part of CLM-0003 while keeping it distinct from long-context/noise mechanisms. |
| C08 Evidence-aware evaluation methods | CLM-0004 plus evidence architecture | `partial_correspondence` | Supports property/reference-aware evaluation but is also about evaluation decomposition and evidence semantics, so it should not be collapsed into verifier routing. |
| C09 Evaluator and benchmark reliability | CLM-0001 and CLM-0004 | `partial_correspondence` | Recovers reviewer/judge unreliability and calibration concerns without treating call count, reviewer type, or benchmark result as authority. |
| C10 Context and workflow accumulation failures | CLM-0003 | `clean_correspondence` at the umbrella level | Strong recovery of availability-versus-reliable-use, while the blind output independently preserved long-context, noise propagation, repeated-edit accumulation, and stale-state mechanisms as distinct. |
| C11 Model-mediated oversight and debate | CLM-0001 and CLM-0004 | `partial_correspondence` | Oversight methods are not interchangeable; this is consistent with both claims' existing caveats. |
| C12 Selective human-AI allocation | CLM-0002 | `clean_correspondence` | Strong recovery of allocation/information structure as task-dependent design variables. |
| C13 Workplace performance and task fit | CLM-0005 | `clean_correspondence` | Strong recovery of heterogeneous AI effects and task/workflow dependence. |
| C14 Critical thinking, trust, and metacognition | no single current canonical claim | `no_current_counterpart` | Material gap in the current claim set. The corpus supports a real problem family, but a new claim needs a separate synthesis packet rather than automatic promotion from this clustering. |
| C15 Intentional adoption and user practice | guidance/field-practice material | no clean current claim counterpart | Potentially useful practice theme, but current evidence roles are too mixed to justify a canonical claim from clustering alone. |

## Cross-cutting findings that matter

The blind condition reproduced several distinctions the project already treats as non-negotiable without being given the project ontology:

- structural traceability, artifact integrity, and semantic truth/support are different propositions;
- confidence/uncertainty can be useful for routing but does not itself establish correctness;
- more agents, tools, reviewers, or interaction are conditionally useful rather than uniformly beneficial;
- long context, noisy multi-step workflows, repeated-edit corruption, and stale persistent state are related but different failure mechanisms;
- perceived productivity/trust can diverge from measured behavior or outcomes;
- evidence-record count is not source independence.

These are descriptive correspondences, not independent corroboration. The same model family produced the blind clustering.

## Material disagreement / claim pressure

### Existing claims

No current CLM requires immediate wording revision from the clustering result alone.

- **CLM-0001** already says another model call does not establish independent or more reliable scrutiny and already preserves calibration/failure-mode caveats.
- **CLM-0002** is recovered unusually cleanly by C12.
- **CLM-0003** already states that the represented context/state failures are distinct mechanisms. C07+C10 strengthen the reason to keep that sentence rather than split the claim merely for tidiness.
- **CLM-0004** already separates verifier adequacy from verifier category and treats the broader routing architecture as a project decision rather than a theorem.
- **CLM-0005** is recovered cleanly by C13 and already rejects a common scalar `AI productivity` effect.

### New pressure

C14 is the important claim-set omission: the reviewed corpus contains a coherent problem family around critical thinking, trust, metacognition, perceived versus measured performance, and cognitive offloading that is not represented by one current canonical claim. That is a **candidate synthesis gap**, not permission to draft the conclusion first and backfill evidence later.

## Framework consequence

EXP-0009 gives no warrant to canonize a replacement for the retired five-verb framework.

The blind result explicitly found a compact ontology ambiguous, and its own useful structure is layered and cross-cutting rather than a clean staircase. The appropriate action is therefore:

> keep the replacement ontology deferred; retain bounded claims and problem clusters; allow multiple cross-cutting views when they answer different questions.

That is a positive result of the stress test even though it does not produce a shiny new framework.
