# 5. Verification is not a magic second opinion

Status: **prose pilot V3 — reader-facing draft, not final manuscript**

There is a comforting ritual in AI-assisted work:

1. ask the AI to do something;
2. ask another AI to check it;
3. feel better.

Sometimes the second pass is useful. The extra confidence is justified only to the extent that the check covers a failure that matters.

A fresh chat window creates procedural separation. A different model creates a different configuration. A human creates a different kind of reviewer. A test creates an executable check. Those labels tell you what the checker is. They do not tell you what it can establish.

## Another reviewer can help without being independent

A second model may catch a contradiction, bring stronger domain knowledge, see evidence the producer never saw, or respond differently under an adversarial prompt. It may also reproduce the same mistake.

The reviewed evidence gives us several reasons to keep `another observation` separate from `another independent line of defense`. Self-review can inherit bias toward a model's own output. Critique ability is not identical to generation ability. More debating agents do not automatically beat strong simpler baselines. Reviewer effectiveness can vary by failure type, and individual LLM-judge calls can be unstable.

There is useful positive evidence too. Adversarial review can surface objections the producer missed. Repeated sampling can add value when variance matters. Automated reviewers can be useful when they are calibrated to abstain or escalate uncertain cases.

The practical question is therefore about **marginal coverage**. What new errors did the extra review catch? What did both reviewers miss? What false positives and adjudication work did the extra pass create?

This project treats its own model reviews that way. Separate runs get separate provenance. They do not become independent empirical confirmations because they happened in different windows.

## Deterministic checks are excellent when the oracle is good

Executable checks are attractive for good reasons. They can be cheap, repeatable, scalable, and indifferent to persuasive prose.

A schema validator does not care how confident the model sounds. A checksum does not get talked into accepting a different file. A unit test can rerun the same property all day without getting bored.

The limit is the oracle.

One study in the reviewed evidence examined erroneous software patches that passed the original SWE-Bench tests. The tests executed correctly. The problem was that the test suite did not specify the issue completely enough to reject every bad patch.

A passing test therefore establishes what the test actually checked. It does not certify every property implied by the human requirement.

Human review has the same basic constraint. A person may be exactly what the workflow needs when intent, architecture, incomplete evidence, or expensive ambiguity matter. A person can also misunderstand the requirement, skim, anchor on the model's framing, or inspect the wrong property.

`Human`, `AI reviewer`, and `deterministic test` are categories. Validity comes from the relationship between the check and the property being checked.

## Start with the property

A more useful verification question is:

> **What are we trying to establish, and what can this check actually observe?**

Malformed JSON has a cheap oracle: parse it. A code path with well-specified expected behavior may have an executable test. A research claim that might misrepresent a paper needs comparison with the primary source. An architectural assumption that was never encoded in a test may require targeted judgment.

The same logic applies to reviewer selection. One study in the corpus found that cross-model auditor effectiveness varied by the failure category being tested; a selector calibrated to known bias types outperformed the strongest fixed auditor in that setting. That result does not give us a universal reviewer router. It does show why `use the strongest reviewer` can be too coarse a rule.

Agreement needs the same care. Repeated judge calls can tell you that a judgment is becoming more stable. Stability is useful information about consistency; it is not the same thing as factual correctness.

## Let uncertainty survive the check

Verification systems often prefer PASS or FAIL because those outputs are convenient for automation. Reality is frequently less cooperative.

One reviewed evaluation approach calibrated LLM judges so uncertain preference judgments could be abstained on or escalated while maintaining a target human-agreement risk in that setting. The mechanism is domain-specific, but the design lesson is straightforward: a verifier does not have to pretend every case is equally decidable.

`I don't know` can be operationally useful.

The next step might be primary-evidence comparison, a stronger automated check, repeated evaluation, a different critic, human judgment, or simply holding the claim until better evidence exists. Which route makes sense depends on the property and the cost of being wrong.

## Verification is not outcome evaluation

This distinction matters for the next chapter.

**Verification** asks whether an artifact, claim, decision, or output satisfies some property or reference: does the JSON parse, does the code meet the test, does the claim match the source, did the reviewer detect a specified failure?

**Outcome evaluation** asks whether the deployed arrangement produced the result the decision actually cares about: faster work, better quality, durable capability, fewer escaped errors, organization-level change, or something else.

A workflow can pass every production check and still be ineffective in deployment. A deployment can improve one outcome while leaving another unchanged. `Verified` and `effective` are different judgments.

## How this project handles verification

The project sometimes summarizes its own policy as **verification is routing, not a staircase**. That is engineering shorthand, not a literature-proven architecture.

In practice, it means we try to define the failure or property first, use the cheapest valid check that can observe it, compare with primary evidence when the property is evidentiary, use model critics as fallible detectors, and escalate ambiguity when cheaper checks cannot settle it.

If a simpler oracle exists, use it. If another review pass mostly creates false positives and adjudication work, stop buying the reassurance.

That policy is allowed to change because the empirical boundary underneath it is narrower and more durable:

> **Verifier type alone does not determine verifier validity.**

That is the part the evidence needs to carry. Everything else is workflow design.