# REV-0015 — Issue #24 claim-boundary adjudication

Date: 2026-09-06

## Execution validity

The frozen REV-0015 run `20260906T230043Z-7eae052a` is mechanically valid and usable as one model-review artifact.

The manifest records exactly one scheduled, attempted, and valid condition. The request used GPT-5.6 Sol with high reasoning, stateless application execution, no conversation object, no previous response, no tools, `store: false`, zero automatic retries, and a 24,000-token output ceiling. The response completed normally and returned parseable JSON. No replacement run is authorized or needed.

This is a provenance-distinct critic, not independent evidence. The substantive evidence remains the reviewed EVD corpus; the model review is used to attack wording and synthesis boundaries.

## Reviewer result

Overall recommendation: **revise**.

- **P1 / CLM-0002:** `support`; keep the existing allocation claim, with the meta-analysis treated as additional bounded support rather than a separate claim.
- **P2 / CLM-0005:** `revise`; expand the existing conditional-effects claim so that outcome and time horizon are explicit and worker experience/baseline performance is not treated as a directional universal moderator.
- **P3 / assisted versus later unaided performance:** `revise`, then `new_claim` after narrowing.
- **P4 / local versus higher-level outcomes:** `revise`, then `new_claim` after narrowing.
- **Interface design:** keep as a cross-cutting variable rather than creating another top-level claim.

## Adjudication

### P1 — accept the support verdict; expand CLM-0002 evidence, not its ontology

Accepted.

The new meta-analysis materially strengthens the existing claim because it distinguishes two comparison standards that the old claim did not yet name: augmentation over humans alone and synergy over the better standalone actor. The pooled result supports the proposition that a human+AI combination can improve over humans without becoming the best available configuration. Its task-type and relative-capability moderators also fit the existing allocation/information-structure framing.

The meta-analysis does **not** establish a universal router, does not imply AI-only operation is generally superior, and must not be represented as 106 independent replications of CLM-0002. The right change is therefore to broaden CLM-0002's evidence and wording while preserving its existing bounded claim identity.

Action: revise CLM-0002 and add EVD-0117 through EVD-0119 as supporting evidence.

### P2 — accept both material objections; expand CLM-0005

Accepted.

The current claim already warns against universal transfer, but the new corpus makes two omissions material.

First, `effects` cannot be left at an unspecified level. The packet now spans immediate output quality, speed, completed tasks, later unaided exam performance, empathy, and policy-level performance. A deployment result that looks favorable on one outcome or horizon cannot silently stand in for another.

Second, worker experience or baseline performance has no stable directional relationship with benefit in the reviewed corpus. Several studies show larger gains among lower-experience or lower-baseline participants, while the entrepreneurship experiment shows the lower-baseline group worsening. That directly defeats any simple `novices benefit more` rule.

Action: expand CLM-0005 to tasks, populations, assistance designs, outcomes, and time horizons; explicitly state that experience/baseline performance is not a universal directional moderator; add the new bounded evidence families without pretending they share one effect size or outcome.

### P3 — accept the criticism; create a narrower CLM-0006

Accepted with the reviewer's narrowing.

The candidate wording overreached in two places. The guardrailed tutor avoided the unrestricted GPT condition's later exam penalty but did **not** improve the unassisted exam over control. It therefore cannot be described as positive evidence of durable learning. Also, `workflow-dependent durable-capability effect` names a general moderator more confidently than two unmatched source families warrant.

The narrower non-equivalence survives cleanly: **better performance while assistance is present does not by itself establish better later unaided performance.** The Bastani experiment is a direct counterexample to that inference. The Brynjolfsson outage evidence is useful counter-pressure against an anti-learning interpretation, but it is suggestive, observational, and not a matched replication.

Action: create CLM-0006 with the non-establishment wording. Keep EVD-0005 visible as counter-pressure. Do not claim that AI generally harms skill, that guardrails produce learning, or that a specific workflow variable has been established as the moderator.

### P4 — accept the criticism; create a narrower CLM-0007

Accepted with two scope corrections.

`Should not be treated as evidence of` was too absolute. A local gain can be relevant evidence; the warranted rule is that it does **not by itself establish** improvement at a higher aggregation level.

`System-level` was also unsupported by the supplied packet. The direct evidence covers a collective/set-level diversity outcome and organization-level telemetry/task composition. The claim should therefore stop at collective and organizational outcomes.

The two source families are heterogeneous but they instantiate the same inferential error: a favorable lower-level outcome is insufficient to establish a favorable higher-level outcome. They do not establish a common higher-level metric. Greater story similarity is not itself proof of welfare loss, and a null broad-task-reorganization result does not prove an organization cannot benefit from another deployment or redesign.

Action: create CLM-0007 using bounded non-establishment language and explicitly preserve those caveats.

### Interface design — do not create CLM-0008

Accepted.

The legal, mathematics, and peer-support studies make `AI access` visibly too coarse as an intervention label. But they do not establish one directional interface rule, one stable taxonomy, or one common outcome. Interface/assistance design is therefore a cross-cutting variable inside CLM-0002, CLM-0005, and CLM-0006 rather than another top-level `it depends` claim.

## Claim-proliferation check

The reviewer's proliferation warning is well taken. We are **not** creating separate claims for novice effects, interface form, guardrails, task type, relative capability, or every moderator exposed by the intake.

CLM-0006 and CLM-0007 survive because they are distinct non-equivalence rules:

- assisted-now performance versus later unaided performance is a temporal/assistance-state inference problem;
- local/individual outcome versus collective/organizational outcome is an aggregation-level inference problem.

Neither is merely another restatement of CLM-0005's generic heterogeneity warning, and neither entails the other.

## Canonical changes authorized by this adjudication

1. Revise CLM-0002 and add EVD-0117 through EVD-0119.
2. Revise CLM-0005 and add the relevant Issue #24 evidence families.
3. Create supported CLM-0006 with EVD-0110 through EVD-0112 and EVD-0005 preserved as counter-pressure.
4. Create supported CLM-0007 with EVD-0103, EVD-0104, EVD-0113, and EVD-0114.
5. Update the claim index.
6. Do not create a standalone interface-design claim.

These are evidence/claim-ledger changes only. They do not resurrect the retired five-verb framework and do not authorize a replacement framework.