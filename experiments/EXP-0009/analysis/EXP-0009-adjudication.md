# EXP-0009 — Adjudication

```yaml
experiment: EXP-0009
run_id: 20260906T212012Z-adf6e1fc
status: complete
verdict: useful_material_disagreement
framework_action: keep_replacement_ontology_deferred
claim_action: no_immediate_canonical_claim_rewrite
discovery_action: separate_follow_up_ingestion_required
```

## Verdict

EXP-0009 succeeded as a framework-blind stress test because it produced decision-relevant disagreement and omission evidence without requiring convergence.

The result is **not** `the blind model discovered the true framework`. The result is narrower:

1. Given the reviewed corpus, a fresh stateless clustering condition did not justify one compact top-level ontology. It found a layered, cross-cutting structure and returned `ambiguous` on whether a compact ontology was warranted.
2. The current five canonical claims were mostly recoverable as bounded empirical problem clusters, especially CLM-0002, CLM-0003, and CLM-0005, but they did not exhaust the blind map and should not be mistaken for an ontology.
3. The blind map exposed at least one material claim-set gap: critical thinking/trust/metacognition (C14).
4. A separate framework-blind web-discovery pass surfaced multiple materially relevant studies outside the reviewed EVD corpus. Primary/first-party verification confirmed several of the most consequential candidates.

## What changes

### Replacement framework

Do **not** canonize one now.

The original five-verb framework remains dead. EXP-0009 does not resurrect it, and it does not nominate a replacement. The useful structure is better represented for now as bounded claims, evidence clusters, architecture decisions, and cross-cutting relations that can overlap.

### Existing claims

Do not rewrite CLM-0001 through CLM-0005 in this PR.

The blind clustering creates no direct wording mismatch serious enough to require an immediate change, and the external-discovery candidates have not yet been extracted into reviewed EVDs. Revising claims first would reverse the project's evidence-first discipline.

### Research queue

Create a separate, bounded follow-up intake for the primary-verified EXP-0009 candidates. Prioritize evidence that changes the shape of the synthesis rather than merely adding another positive productivity result:

- Otis et al. — heterogeneous/reversing worker effects in open-ended entrepreneurship;
- Dillon et al. — local time savings without broad task reorganization;
- Cui et al. — already a candidate source but absent from reviewed EVDs;
- Nielsen et al. — assistance/interface form matters;
- Bastani et al. — assisted performance versus later unaided capability;
- Doshi & Hauser — individual creativity versus collective diversity;
- Sharma et al. — just-in-time feedback design;
- Vaccaro et al. — augmentation does not imply synergy.

Noy & Zhang is also worth ingesting as a strong bounded positive benchmark, but it is less likely than the items above to create a new synthesis boundary.

## What does *not* change

- A second model call is still not independent evidence.
- The blind result does not receive extra authority because it was blind.
- Source/evidence record counts are not independent replications.
- The 15-cluster output is not a score against the five-claim ledger.
- Search candidates do not become EVDs merely because a web-enabled model found them.
- No order-sensitivity or replication claim is made; only one frozen shuffled clustering trial was preregistered.
- No post-hoc extra blind run is authorized to see whether a prettier answer appears.

## Methodological lesson

The experiment reveals a useful role for framework-blind work, but **periodically**, not as default ceremony.

The clustering condition was most valuable as a check against forced ontology compression. The discovery condition was more valuable as a check against source-selection closure: once a project has a mature internal corpus, ordinary informed synthesis can become excellent at interrogating the evidence it already has while remaining blind to evidence it never selected.

That suggests a risk-tiered practice:

> Use framework-blind reclustering/discovery at major synthesis transitions or after substantial corpus growth, not on every claim or edit.

## Issue disposition

Issue #12's core question is answered. The experiment should be closed as completed once this adjudication, the cost record, and the verified-discovery receipt are committed and CI is green.

The omitted-evidence ingestion work should remain separate so EXP-0009's raw result and adjudication are not rewritten by the downstream evidence changes it triggered.
