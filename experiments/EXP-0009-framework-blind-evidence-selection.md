# EXP-0009 — Framework-blind evidence-selection stress test

```yaml
id: EXP-0009
status: complete
issue: 12
title: "Framework-blind evidence-selection stress test"
opened_at: "2026-09-06"
completed_at: "2026-09-06"
run_id: "20260906T212012Z-adf6e1fc"
freeze_commit: "befa5b07047d3a2962c2abbd2b02f464bb600ff1"
result_commit: "bd087ea753c6bac3b57fc0e2c505cb5fb03bf658"
adjudication: experiments/EXP-0009/analysis/EXP-0009-adjudication.md
discovery_verification: experiments/EXP-0009/analysis/EXP-0009-discovery-verification.md
cluster_unblinding: experiments/EXP-0009/analysis/EXP-0009-blind-cluster-unblinding.md

question: >
  How much of the project's current evidence organization is recovered when a fresh stateless researcher is not shown the
  retired five-verb framework, any replacement ontology, canonical claims, claim-support edges, framework autopsy, or
  producer reasoning; and does a separate framework-blind web-discovery pass surface material literature the current
  corpus missed?

conditions:
  - blind_inductive_clustering
  - blind_external_discovery

model_policy:
  model: gpt-5.6-sol
  reasoning_effort: high
  store: false
  application_state: stateless
  trials_per_condition: 1
  automatic_retries: 0

cost_record: experiments/EXP-0001/runs/EXP-0009-method-cost-v2.md
trial_validity: experiments/EXP-0009/trial-validity.md
```

## Why this experiment exists

The project has become fairly good at challenging a claim **after** evidence has been selected into a packet. That does not address the more upstream problem: the original framework may have influenced what was searched for, what was noticed, what became an EVD, and which gaps were considered interesting.

A critic cannot recover evidence that never entered its packet.

EXP-0009 therefore separates two questions that should not be collapsed:

1. **Conditional-on-corpus organization:** given the reviewed EVD corpus we actually built, what structure emerges without showing the project ontology?
2. **Upstream discovery:** starting from the core research question rather than framework-derived search terms, what literature does a fresh web-enabled researcher find, including contrary or awkward evidence?

The first can reveal forced fit or non-unique organization. The second can reveal missing selection. Neither alone answers both.

## Prior-art boundary

The design borrows ordinary inductive-versus-framework-driven synthesis logic rather than claiming a new qualitative method. See `research/audits/EXP-0009-method-prior-art-check.md`.

`framework-blind` does **not** mean assumption-free. A model brings pretrained concepts, and the research question itself constrains attention. The condition only controls the project-specific concepts supplied by the application.

## Frozen blind exclusions

Neither blind condition may receive:

- `CHOOSE -> GROUND -> COLLABORATE -> VERIFY -> COMPOUND` or the individual labels as project categories;
- any post-autopsy replacement ontology or candidate top-level taxonomy;
- canonical `CLM-*` wording or claim-support mappings;
- `DEC-0009`, Framework Autopsy V1, EXP-0007 outputs, or producer reasoning about what replaced the framework;
- `our_use`, `related_claims`, framework-oriented tags, or current claim-use labels from EVD records;
- the other blind condition's result.

The conditions are stateless and provenance-distinct. They are **not** independent evidence merely because there are two calls.

## Condition A — blind inductive clustering

### Corpus

Use **every canonical EVD whose literal status is `reviewed` at the freeze commit**, rather than selecting a hand-picked representative subset.

A deterministic builder first selects those reviewed records, then shuffles them with a frozen seed and replaces canonical identifiers with opaque aliases. The blind model receives only:

- opaque `blind_id`;
- opaque `source_family_id` that preserves same-source dependence without exposing the source slug;
- evidence type;
- `source_statement`;
- `what_was_measured_or_examined`;
- `authors_interpretation` when present;
- scope.

The model does **not** receive canonical EVD IDs, source slugs, project-created titles, `our_use`, tags, `related_claims`, caveats, `does_not_show`, extraction/review prose, current claim links, or project-ontology labels. Those fields can encode producer framing even when they are useful elsewhere in the ledger.

A private manifest preserves the reversible `blind_id -> EVD` and `source_family_id -> source` mappings for post-run unblinding. It also preserves the builder fingerprint, exact EVD-input fingerprints, corpus fingerprint, selection rule, excluded non-reviewed records, field list, and leak checks. The manifest is not supplied to the model.

The builder receipt deliberately fingerprints its inputs rather than embedding live Git HEAD, so it remains reproducible after the generated files are committed. The exact experiment freeze commit is recorded separately once the generated corpus itself has been committed.

### Task

The fresh model must build an inductive map of the corpus rather than fill a supplied taxonomy. It may conclude that no compact ontology is warranted.

Required output should include:

- emergent clusters and boundaries;
- opaque evidence-record membership per cluster;
- opaque source-family count/membership per cluster;
- important within-cluster heterogeneity;
- tensions/counterevidence;
- cross-cutting relationships;
- orphan/unassigned records;
- records that appear forced or awkward under any compact grouping;
- missing-evidence questions suggested by the corpus;
- whether a hierarchy/top-level model is actually justified by the evidence.

Artifact count must not be treated as evidence independence. Several records from one opaque source family remain one source family for support-count interpretation.

## Condition B — blind external discovery

The fresh model receives **no project corpus**. It receives only a neutral core question:

> What does empirical research show about when and why generative-AI-assisted knowledge work succeeds, fails, or produces mixed outcomes, and which design or management choices have evidence for changing those outcomes?

It gets web search and is asked to search broadly from that question without a predefined framework.

The discovery output must:

- prioritize primary empirical studies and high-quality reviews, while clearly labeling non-empirical/vendor/technical sources;
- identify specific results rather than bibliography-only matches;
- preserve source URL/DOI/arXiv identifiers;
- record task/population/model/time boundaries;
- seek null, negative, heterogeneous, and contradictory findings as well as positive findings;
- generate themes **after** discovery rather than from a supplied ontology;
- identify 15–30 high-priority candidate works rather than maximizing citation count;
- explicitly distinguish `candidate for verification` from `verified canonical evidence`.

The result is a discovery candidate set, not an automatically trusted EVD batch. Material new candidates must be checked against primary sources before they can change claims or enter canonical evidence.

The prompt requests JSON for comparability, but JSON parseability is not a hard trial-validity gate for this web-enabled condition. A completed discovery response with preserved web-search/source receipts is not automatically discarded because citation/tool rendering makes the visible text non-JSON. See `experiments/EXP-0009/trial-validity.md`.

## Pre-registered comparison

Unblinding happens only after both valid condition outputs exist.

The orchestrator then compares the frozen blind outputs against the canonical repository state that existed at the experiment freeze commit.

### Descriptive measures

For the clustering condition record:

- reviewed EVD count in the stimulus after unblinding;
- records assigned to at least one cluster;
- orphan/unassigned record count;
- multi-cluster record count;
- cluster count;
- evidence-record count and unique source-family count per cluster;
- clusters dominated by one source family;
- explicit forced-fit/heterogeneity warnings.

For the discovery condition record:

- candidate works returned;
- works already represented in canonical sources;
- apparently new works;
- new works that survive primary-source verification;
- surviving candidates that materially challenge claim wording/scope;
- surviving candidates that add counterevidence;
- surviving candidates that suggest a materially new evidence/problem cluster.

These are descriptors, not a pseudo-calibrated score.

### Correspondence adjudication

Each blind cluster is mapped after unblinding to the current canonical claim/problem structure as:

- `clean_correspondence` — substantially the same empirical boundary without material distortion;
- `partial_correspondence` — meaningful overlap but a materially different boundary or grouping;
- `no_current_counterpart` — a supported blind cluster has no clean current counterpart;
- `too_heterogeneous_to_map` — the blind cluster itself is too mixed for a useful mapping.

Each current canonical claim/problem theme is also checked for whether the blind clustering recovered it cleanly, partially, or not at all.

Do **not** turn this into a scalar ontology score.

## Material disagreement rule

A disagreement is material when accepting it would plausibly change at least one of:

- current claim wording or scope;
- which EVDs are treated as one synthesis object;
- whether a current combined claim should split;
- whether a new claim/gap deserves its own record;
- which research question or literature gap the project should investigate next;
- whether a compact replacement ontology should remain deferred.

Aesthetic label differences are not material by themselves.

## Success / failure semantics

Success is **not convergence**.

Possible successful outcomes include:

- the blind clustering largely recovers the current structure;
- it produces materially different clusters;
- it says the corpus is too heterogeneous for one compact ontology;
- external discovery finds important omitted evidence;
- external discovery finds little material omission;
- the experiment reveals that the blind procedure itself is unstable or too noisy to support a strong conclusion.

The only unacceptable outcome is pretending that disagreement did not happen because it is inconvenient.

## Threats to validity frozen in advance

- One model call is not a human qualitative-analysis gold standard.
- The clustering condition can only reorganize evidence the project already selected; it cannot detect missing literature.
- Even after pseudonymization, a pretrained model may recognize famous studies or concepts from the evidence text itself; `framework-blind` is not model-prior-blind.
- The discovery condition still depends on search-engine/tool coverage and model query choices.
- The same model family is used for both conditions, so shared model priors may shape both.
- The full reviewed corpus is imbalanced: a large DR-0002 prior-art batch may occupy more evidence rows than empirical human-AI studies. Counts therefore cannot be treated as importance weights.
- One deterministic shuffled order does not measure order sensitivity.
- Search results and publication availability are time-sensitive.
- Primary-source verification occurs after discovery; unverified search candidates cannot directly revise canonical claims.

## Stop rules

- Exactly one valid trial per condition.
- No automatic replacement/retry of a valid but inconvenient output.
- If a request fails before a valid response, stop and adjudicate the execution anomaly before authorizing a replacement.
- Do not show the first condition output to the second condition.
- Do not alter the frozen corpus, prompts, config, or mechanical validity policy after seeing a valid result.

## Completion gate

EXP-0009 is complete only when:

1. the sanitized corpus and its private unblinding manifest are frozen and validated;
2. both condition inputs and mechanical validity rules are frozen;
3. one valid stateless run exists for each condition;
4. raw run provenance/usage/tool-source receipts are preserved;
5. comparison/adjudication is recorded without rewriting the blind outputs;
6. material new discovery candidates are either primary-source checked or explicitly left unresolved;
7. the EXP-0001 V2 cost record is completed as far as prospectively measured data allow;
8. Issue #12 is closed or revised based on the result, not on convergence.

## Result

All execution and evidence-handling gates above were satisfied in run `20260906T212012Z-adf6e1fc`.

The blind clustering produced 15 overlapping problem/architecture clusters and judged a compact top-level ontology `ambiguous`. It recovered the core boundaries behind several canonical claims while also exposing a coherent critical-thinking/trust/metacognition problem family with no single current claim counterpart. The result therefore does not support canonizing a replacement framework.

The separate web-discovery condition returned 23 candidate works. A bounded post-blind primary/first-party check verified several materially relevant candidates outside the reviewed EVD corpus, including evidence about durable unaided capability, individual-versus-collective outcomes, assistance/interface form, local efficiency versus organizational change, augmentation versus synergy, and direction-reversing worker heterogeneity. Those candidates remain downstream evidence-intake work; EXP-0009 itself does not promote them into canonical EVDs.

Final action: keep the replacement ontology deferred, leave CLM-0001 through CLM-0005 unchanged in this experiment, and move omitted-evidence ingestion to a separate follow-up so the blind result remains frozen.
