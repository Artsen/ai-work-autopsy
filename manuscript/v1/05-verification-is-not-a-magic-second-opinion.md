# 5. Verification is not a magic second opinion

There is a comforting ritual in AI-assisted work:

1. ask the AI to do something;
2. ask another AI to check it;
3. feel better.

Sometimes that second pass is useful. The useful part is the failure coverage it adds, not the fact that a second opinion exists.

A fresh chat creates procedural separation. A different model creates a different configuration. A human creates another kind of reviewer. A test creates an executable check. Those labels describe the checker; they do not establish what the checker can validly conclude.

## Another reviewer can help without being independent

A second model may catch a contradiction, bring stronger domain knowledge, see evidence the producer missed, or respond differently under an adversarial prompt. It may also reproduce the same mistake.

The reviewed evidence gives several reasons to keep `another observation` separate from `another independent line of defense`. Self-review can inherit bias toward a model's own output. Critique ability differs from generation ability. More debating agents do not automatically beat strong simple baselines. Reviewer effectiveness changes by failure type, and individual LLM-judge calls can be unstable.

There is positive evidence too. Adversarial review can surface objections the producer missed. Repeated sampling can be useful when variance matters. Automated reviewers can help when they are calibrated to abstain or escalate uncertain cases.

So the useful question is **marginal coverage**: what errors did the extra review catch, what did both reviewers miss, and what false positives or adjudication work did the extra pass create?

This project records fresh model calls as separate observations with separate provenance. It does not upgrade them into independent empirical confirmation merely because they happened in different windows.

## Deterministic checks are excellent when the oracle is good

Executable checks can be cheap, repeatable, scalable, and indifferent to persuasive prose.

A schema validator does not care how confident the model sounds. A checksum does not get talked into accepting a different file. A unit test can repeatedly check a behavior without getting tired.

The limit is the oracle.

One study in the reviewed corpus examined erroneous software patches that passed the original SWE-Bench tests. The tests executed correctly; the suite did not specify the issue completely enough to reject every bad patch.

A passing test therefore establishes what the test actually checked. The same boundary applies to human review: people can misunderstand the requirement, skim, anchor on framing, or inspect the wrong property.

`Human`, `AI reviewer`, and `deterministic test` are categories. Validity comes from the relationship between the check and the property being checked.

## Start with the property

The most useful verification question I have found is simple:

> **What are we trying to establish, and what can this check actually observe?**

Malformed JSON has a cheap oracle: parse it. A code path with well-specified expected behavior may have a test. A research claim that might misrepresent a paper needs comparison with the source. An architectural assumption that was never encoded may require targeted judgment.

Reviewer selection follows the same logic. One study in the corpus found that cross-model auditor effectiveness varied by failure category; a selector calibrated to known bias types outperformed the strongest fixed auditor in that setting. That result does not give us a universal reviewer router. It shows why `use the strongest reviewer` can be too coarse.

Agreement also needs care. Repeated judge calls can tell you that a judgment is becoming more stable. Stability tells you something about consistency, not factual correctness.

## Let uncertainty survive the check

Verification systems like PASS or FAIL because those outputs are easy to automate. Some cases deserve `uncertain`.

One reviewed evaluation approach calibrated LLM judges so uncertain preference judgments could be abstained on or escalated while maintaining a target human-agreement risk in that setting. The mechanism is specific to that evaluation design, but the engineering lesson is useful: a verifier does not need to pretend every case is equally decidable.

The next step might be source comparison, a stronger automated check, another critic, human judgment, or simply holding the claim. Which route makes sense depends on the property and the cost of escape.

## Verification is not outcome evaluation

Verification asks whether an artifact, claim, decision, or output satisfies some property or reference: does the JSON parse, does the code meet the test, does the claim match the source?

Outcome evaluation asks whether the deployed arrangement produced the result the decision actually cares about: faster work, better quality, durable capability, fewer escaped errors, or organization-level change.

Those are different jobs. Section 6 handles the second one.

## What we kept in practice

The project sometimes summarizes its policy as **verification is routing, not a staircase**. That is engineering shorthand, not a literature-proven architecture.

In practice, it means defining the failure first, using the cheapest valid check that can observe it, comparing with primary evidence when the property is evidentiary, using model critics as fallible detectors, and escalating ambiguity when cheaper checks cannot settle it.

If a simple oracle exists, use it. If another review pass mostly creates restatement and adjudication noise, stop buying the reassurance.

The empirical boundary underneath that policy is narrower:

> **Verifier type alone does not determine verifier validity.**

Everything beyond that is local workflow design.