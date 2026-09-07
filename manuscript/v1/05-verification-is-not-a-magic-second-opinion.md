# 5. Verification is not a magic second opinion

There is a comforting ritual in AI-assisted work:

1. ask the AI to do something;
2. ask another AI to check it;
3. feel better.

Sometimes that second pass is useful. What matters is the failure coverage it adds.

A fresh chat creates procedural separation. A different model creates a different configuration. A human creates another kind of reviewer. A test creates an executable check. Those labels describe the checker. **They do not tell you what the checker can actually establish.**

## Another reviewer is another observation, not automatically another defense

A second model may catch a contradiction, bring stronger domain knowledge, see evidence the producer missed, or respond differently under an adversarial prompt. It may also reproduce the same mistake.

The reviewed evidence gives several reasons to keep `another observation` separate from `another independent line of defense`. Self-review can inherit bias toward a model's own output. Critique ability differs from generation ability. More debating agents do not automatically beat strong simple baselines. Reviewer effectiveness changes by failure type, and individual LLM-judge calls can be unstable.

Adversarial review still has real value. It can surface objections the producer missed. Repeated sampling can expose variance. Calibrated reviewers can abstain or escalate uncertain cases.

The useful question is **marginal coverage**: what errors did this extra check catch that the existing checks would plausibly miss, and what new noise did it create?

This project therefore records fresh model calls as separate observations with separate provenance. Different windows are not magic independence machines.

## Deterministic checks are only as strong as the property they encode

Executable checks can be cheap, repeatable, scalable, and indifferent to persuasive prose.

A schema validator does not care how confident the model sounds. A checksum does not get talked into accepting a different file. A unit test can repeatedly check a behavior without getting tired.

The limit is the oracle.

One study in the reviewed corpus examined erroneous software patches that passed the original SWE-Bench tests. The tests executed correctly; the suite simply did not specify the issue completely enough to reject every bad patch.

A passing test proves the test passed. Whether that means the requirement was satisfied depends on whether the test actually represented the requirement.

Human review has the same basic problem. A person can misunderstand the requirement, skim, anchor on framing, or inspect the wrong property.

`Human`, `AI reviewer`, and `deterministic test` are categories. **Verification quality comes from the match between the failure and the check.**

## Start with the property

The most useful verification question I have found is:

> **What are we trying to establish, and what can this check actually observe?**

Malformed JSON has a cheap oracle: parse it. A code path with well-specified expected behavior may have a test. A research claim that might misrepresent a paper needs comparison with the source. An architectural assumption that was never encoded may require targeted judgment.

Reviewer selection follows the same logic. One study in the corpus found that cross-model auditor effectiveness varied by failure category; a selector calibrated to known bias types outperformed the strongest fixed auditor in that setting. That does not hand us a universal reviewer router. It shows why `use the strongest reviewer` is often the wrong abstraction.

Agreement needs the same care. Repeated judge calls can tell you that a judgment is becoming more stable. Stability tells you something about consistency, not factual correctness.

## Let uncertainty survive the check

Verification systems like PASS or FAIL because those outputs are easy to automate. Some cases deserve `uncertain`.

One reviewed evaluation approach calibrated LLM judges so uncertain preference judgments could be abstained on or escalated while maintaining a target human-agreement risk in that setting. The mechanism is specific, but the engineering move is broadly useful: **a verifier is allowed to admit that it cannot settle the case.**

The next step might be source comparison, a stronger automated check, another critic, human judgment, or simply holding the claim. Which route makes sense depends on the failure and the cost of letting it escape.

## Verification and outcome evaluation are different jobs

Verification asks whether an artifact, claim, decision, or output satisfies some property or reference: does the JSON parse, does the code meet the test, does the claim match the source?

Outcome evaluation asks whether the deployed arrangement produced the result the decision actually cares about: faster work, better quality, durable capability, fewer escaped errors, or organization-level change.

A workflow can be thoroughly verified and still solve the wrong problem. Section 6 handles that second question.

## What we kept in practice

The project sometimes summarizes its policy as **verification is routing, not a staircase**.

In practice: define the failure first, use the cheapest valid check that can observe it, compare with primary evidence when the property is evidentiary, use model critics as fallible detectors, and escalate ambiguity when cheaper checks cannot settle it.

If a simple oracle exists, use it. If another review pass mostly creates restatement and adjudication noise, stop buying reassurance.

The empirical core is simple enough to say without padding:

> **Verifier type alone does not determine verifier validity.**

A second opinion is useful when it is a better instrument for the failure you actually care about.
