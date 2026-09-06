# Issue #24 — Claim-pressure audit before canonical changes

Status: **pre-review working analysis; not canonical claim state**

Issue #24 has completed the priority evidence intake triggered by EXP-0009. This note records the producer-side synthesis pressure **before** a blind claim-boundary review. It does not add claim-support edges and should not be read as an adjudicated result.

## Why a review is warranted now

The intake added 22 reviewed EVDs (`EVD-0100`–`EVD-0121`) from nine source families or source-intake paths. The new material is not just more examples of one existing result. It creates pressure at four boundaries:

1. whether CLM-0002 should explicitly distinguish human augmentation from true human-AI synergy;
2. whether CLM-0005's current worker/task/workflow conditionality wording survives a set of moderator results whose direction differs across settings;
3. whether assisted output and later unaided human capability deserve their own bounded claim;
4. whether individual/local gains and collective/organizational/system outcomes deserve their own bounded claim.

The candidate structures below are hypotheses for review, not conclusions.

## P1 — candidate CLM-0002 expansion

Current core proposition: direct human-AI assistance is not uniformly the best allocation.

Candidate broader wording:

> Across the reviewed product-innovation, fact-checking, radiology, and cross-domain experimental evidence, direct human-AI assistance was not uniformly superior to alternative arrangements. Human-AI combinations can augment humans without surpassing the better standalone actor, and outcomes vary with task structure and relative human/AI capability. These results support treating allocation and information structure as task-dependent design variables rather than assuming interaction should be maximized. They do not establish a universal routing rule or imply AI-only operation is generally superior.

Pressure:
- existing `EVD-0011`, `EVD-0020`, and `EVD-0021` already reject routine-assistance-as-default in three unlike settings;
- `EVD-0117` directly distinguishes augmentation from synergy in a 106-experiment meta-analysis;
- `EVD-0118` and `EVD-0119` show task type and relative standalone capability as material moderators in that review.

Risk:
- the Vaccaro review covers heterogeneous AI systems through June 2023 and is not generative-AI-only;
- pooled moderator evidence does not produce a universal prospective router;
- the meta-analysis may overlap underlying experiments represented elsewhere and must not be counted as 106 independent confirmations of this repo's synthesis.

## P2 — candidate CLM-0005 treatment

Producer hypothesis: **keep the current CLM-0005 core wording unless review identifies a real mismatch**, but broaden its evidence base and make the anti-universal-moderator caveat more concrete.

New evidence points in different directions:
- `EVD-0106`: less-experienced developers had higher adoption and larger measured gains in the Cui trials;
- `EVD-0116`: HAILEY's empathy gain was larger among supporters self-identifying difficulty;
- `EVD-0121`: lower initial performers received larger quality gains in the Noy/Zhang writing experiment;
- `EVD-0101`: in the Otis entrepreneurship experiment, the lower-baseline group moved in the opposite direction and did worse while higher-baseline entrepreneurs improved;
- `EVD-0107`–`EVD-0109`, `EVD-0110`–`EVD-0112`, and `EVD-0115` show that assistance/interface design itself can materially change outcomes.

The proposed synthesis is therefore conditional heterogeneity, **not** `AI helps novices more` and not `experts benefit more`.

## P3 — candidate new claim: assisted performance is not durable capability

Candidate wording:

> Improved performance while AI assistance is available should not be treated as evidence that unaided human capability improved after the assistance is removed. In one randomized high-school mathematics field experiment, unrestricted GPT substantially improved assisted practice while later reducing performance on an unassisted exam; a teacher-designed guardrailed tutor retained large practice gains without the same exam penalty. Other workplace evidence is suggestive that learning can sometimes persist when assistance disappears, so the durable-capability effect is workflow-dependent rather than an inherent consequence of AI use.

Direct support:
- `EVD-0110`: both GPT Base and GPT Tutor improved assisted practice;
- `EVD-0111`: after AI removal, GPT Base students scored 17% worse than control on the closed exam;
- `EVD-0112`: GPT Tutor safeguards largely removed that later penalty while keeping large assisted-practice gains.

Counter-pressure:
- `EVD-0005`: during assistant outages, previously exposed customer-support workers remained above pre-AI baseline; authors call this suggestive evidence of learning.

Risk:
- Bastani is one educational source family, not evidence that AI generally causes deskilling;
- Brynjolfsson is suggestive outage evidence in patterned customer-support work, not a matched replication;
- the defensible abstraction may only be the **non-equivalence** between assisted performance and durable unaided capability.

## P4 — candidate new claim: local gain is not system gain

Candidate wording:

> Individual or local performance gains should not be treated as evidence of collective, organizational, or system-level improvement. In the reviewed evidence, AI-assisted writers produced higher-rated individual stories while the set of stories became more homogeneous, and enterprise copilots reduced individual email time without a detected broad change in task quantity or composition. Outcome levels should therefore be measured separately rather than inferred from local gains.

Direct support from two distinct source families:
- `EVD-0113` + `EVD-0114`: Doshi & Hauser found higher-rated individual creative output alongside reduced cross-story diversity;
- `EVD-0103` + `EVD-0104`: Dillon et al. found local email/after-hours time savings without a detected broad task reorganization.

Adjacent evidence:
- `EVD-0117`: human augmentation does not imply synergy against the better standalone actor. This is conceptually related but not itself an organizational/system-level outcome.

Risk:
- collective creative diversity and organization-level task composition are different outcomes and must not be collapsed into one latent `system performance` variable;
- the claim should remain a non-equivalence/measurement warning, not a claim that local gains usually create system harms.

## Interface-design pressure

Nielsen, Bastani, and Sharma independently make `AI access` look too coarse as an intervention label:
- highlighting helped where summaries did not;
- guardrailed tutoring changed the later learning outcome relative to unrestricted GPT;
- just-in-time feedback improved empathy while preserving human authorship.

Producer hypothesis: this is probably a **cross-cutting design variable** inside CLM-0002/CLM-0005 rather than a sixth or seventh top-level claim by itself. The blind reviewer is explicitly asked to challenge that choice.

## Review economy

One blind claim-boundary review is proportionate here. There is no concrete contamination question that warrants a matched informed condition, and another same-model call would not become independent evidence merely because it saw producer reasoning. The existing one-condition research harness can execute a no-tools stateless review without modifying the paired blind/informed review harness solely to save a call.

No canonical claim changes are authorized by this note.
