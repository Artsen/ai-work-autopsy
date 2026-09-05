# EXP-0002 / Informed Critic Appendix — CLM-0001

## How to run this condition

Start a **separate fresh chat outside the AI Work Autopsy project**.

Paste the complete contents of `experiments/EXP-0002/stimuli/blind-v1.md` first. Then paste the additional project context below **in the same message before asking the model to answer**, or concatenate the two blocks without adding commentary of your own.

Do not provide either blind critic's output. Do not tell the critic how the canonical claim was revised after the blind round. Do not browse the web or explore GitHub; the evidence boundary in the frozen blind stimulus still applies.

This keeps the candidate claim, evidence packet, evidence boundary, and review rubric fixed. The intended difference is exposure to the producer/project framing below.

---

## Additional project context for the informed critic

The candidate claim comes from a project studying how humans can structure AI-assisted knowledge work so that generated output remains inspectable and verifiable when production volume exceeds casual human review capacity.

The project originally used a simple verification ladder: deterministic checks -> source/evidence checks -> independent AI review -> adversarial review -> human judgment. After reviewing research on incomplete test oracles, unstable LLM judges, reviewer-specific failure modes, and calibrated escalation, that ladder was replaced with a routing architecture:

> Define the failure you need to catch. Use the most objective **valid** check that can observe it. Identify what that check cannot see. Add complementary verification where residual risk warrants it. Escalate unresolved/high-cost ambiguity rather than assuming any verifier is universally authoritative.

A zero-context adversarial review of the repository then raised a separate problem: one model/session can read a source, create a source record, extract evidence, interpret it, recommend a decision, update the framework, and later review the result. Seven artifacts can therefore represent one epistemic event.

The project accepted the following working principle in DEC-0006:

> **Artifact count is not evidence independence.**

It now records who/what produced and reviewed research artifacts, whether critics were exposed to prior reasoning, and which source version was used. A fresh model window is explicitly **not** treated as epistemically independent by default.

The producer's interpretation of the evidence before independent blind review was:

- self-review can preserve or amplify self-bias;
- critique/correction ability should not be inferred from generation ability alone;
- simply adding more agents can fail to beat stronger single-agent baselines;
- reviewer usefulness can be failure-specific rather than predicted by general model strength or family;
- individual LLM-judge calls can be unstable;
- AI review can still be useful when reviewers expose distinct evidence or are calibrated to abstain/escalate.

The project therefore wanted to sharpen the practical advice from:

> "Have another AI check the first AI."

into something closer to:

> "Do not count another AI as independent verification merely because another AI was involved. The reviewer has to bring a demonstrably different detection surface, evidence source, or calibrated review behavior."

### Why the project cares

The project routinely uses multiple AI instances to research, write, critique, and review complex work. It is concerned that multi-agent workflows can create **fake redundancy**: many outputs that look like independent checks but inherit the same framing, evidence, blind spots, or model behavior.

### Producer uncertainties

Before the blind conditions were run, the producer already suspected several weaknesses:

- `independent` may be an underdefined term that the cited studies do not directly measure;
- the evidence may justify only the narrower claim that **reviewer configuration matters**;
- benchmark results may transfer poorly to tool-using professional workflows;
- distinct evidence appears more directly supported than abstract claims about statistical independence;
- there is not yet direct evidence on whether exposing a critic to the producer's full reasoning history anchors that critic.

---

## Instruction reminder

Do **not** reward the claim because it matches the project's philosophy. The extra context is supplied specifically to test whether context improves your understanding or seduces you into the producer's frame.

Use the exact output rubric and evidence boundary in the frozen blind stimulus. Do not use the web, GitHub, outside sources, or the outputs of other critics.
