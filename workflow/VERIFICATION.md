# Verification Pipeline

The goal is not "humans must review everything." That does not scale once AI can produce more work than a person can reasonably inspect.

The old version of this file used a neat five-step verification ladder. The research ruined it. Good.

Verification is **routing**, not a staircase.

That sentence is the project's **operating architecture**, not an empirical theorem that routing universally beats every possible fixed hierarchy. `CLM-0004` supports the narrower evidence-backed principle that verifier type alone does not determine verifier validity. The choices below about complementary checks, escalation destinations, residual risk, and cost of escape are engineering policy informed by that evidence.

## Start with the failure, not the tool

Before choosing a verifier, ask:

1. What property are we trying to establish?
2. What failure class are we trying to catch?
3. Which available check can actually observe that failure?
4. What can that check *not* observe?
5. What is the cost if the failure escapes?

A verifier is useful only for the part of reality it can validly inspect.

Question 5 is a project risk-management choice, not a quantity directly validated by the verification studies currently in the ledger.

## Prefer objective checks when the oracle is valid

Examples:

- unit and integration tests;
- CI;
- schemas;
- type checks;
- linters;
- reproducible commands;
- known-good fixtures;
- property/invariant checks;
- structured diffs;
- deterministic comparisons against expected output.

These are excellent because they are cheap, repeatable, and scalable.

They are not magic.

`EVD-0019` documents hundreds of erroneous SWE-Bench patches that passed the benchmark's original deterministic tests because the tests did not adequately specify the issue. Passing the test proves what the test tested. It does not retroactively make the test complete.

Treat **oracle adequacy** as part of verification.

## Check primary evidence where the property is evidentiary

For research, factual writing, analysis, and similar work, compare the output against the actual thing:

- paper;
- dataset;
- code;
- transcript;
- screenshot;
- measurement;
- requirement;
- source artifact.

Prefer direct evidence over summaries of evidence. Preserve locators and provenance so the comparison can be reproduced later.

## Use AI reviewers as fallible detectors

AI review can cheaply narrow a large review surface, but a critic does not become an oracle because it has a different chat window.

Current evidence gives us several guardrails:

- self-refinement can amplify a model's bias toward its own output (`EVD-0027`);
- critique/correction ability is not identical to generation ability (`EVD-0028`);
- extra debating agents often fail to beat strong simple baselines (`EVD-0022`);
- cross-model auditor effectiveness depends on the failure type (`EVD-0031`);
- controlled code reviewers are useful but nowhere near unattended approval reliability against the study labels (`EVD-0032`);
- a single LLM-judge verdict can be stochastic and prompt-sensitive (`EVD-0033`).

So this project selects reviewers by **functional diversity and observed effectiveness** where those properties are known, rather than by model count, provider branding, or the comforting feeling that "another AI checked it."

A reviewer should ideally contribute at least one of:

- independent evidence;
- a different capability;
- a different failure sensitivity;
- an adversarial incentive;
- a genuinely different framing.

Those are design heuristics, not a claim that every one has been independently validated as a universal source of error independence.

The clean research hole is still critic-context contamination: sometimes the reviewer needs prior reasoning to find the mistake; sometimes that same context may anchor it into the mistake. Do not pretend we have solved that yet.

## Let uncertain reviewers abstain and escalate

A verification system does not need to force every check to return PASS/FAIL.

`EVD-0030` shows a selective-evaluation approach where calibrated judges handle cases they can evaluate confidently and abstain/escalate the rest while maintaining a human-agreement risk target in the studied domain.

The general design lesson is narrower than the paper's specific guarantee:

**uncertainty can be a routing decision.**

Possible routes in this project include:

- stronger/different automated check;
- primary-evidence comparison;
- repeated/aggregated model review;
- adversarial review;
- targeted human inspection;
- reject/hold until more evidence exists.

The evidence does not establish one universally optimal escalation destination.

## Adversarial review challenges both sides

When the problem is reasoning rather than a machine-checkable property:

- challenge the human premise and the AI answer;
- separate observation from interpretation;
- construct the strongest competing explanation;
- identify what evidence would falsify the current conclusion;
- ask whether the critic is correcting an error or merely being persuasive.

Controlled debate can help when competing agents expose evidence a weaker judge lacks (`EVD-0029`). That is not proof that debate helps when everyone starts from the same contaminated premise.

## Human attention goes where ambiguity remains expensive

Humans are valuable for things that cannot be reduced to a valid automatic oracle or cheap evidentiary check, including:

- architecture and system-level intent;
- product judgment;
- ambiguous requirements;
- ethical/value tradeoffs;
- novel edge cases;
- high-cost failures with unresolved uncertainty;
- deciding whether the verification system itself is looking at the right thing.

Human review is not automatically perfect either, and the current evidence does not establish humans as a universal final verifier. The project uses human attention where judgment is still doing work.

## Core rule

**Question yourself as hard as you question the AI.**

The human can be the original hallucination source.

## Artifact review at scale

For large AI-generated artifacts, use checks and agents to narrow the review surface instead of asking a human to reread everything blindly.

Examples:

- test generated code instead of eyeballing every line;
- test the tests when oracle completeness matters;
- diff claims against cited sources;
- run invariant/schema checks over structured output;
- use one or more calibrated critics to flag suspicious sections;
- aggregate/repeat model judgments when stochastic judge variance matters;
- surface failed checks, disagreements, and unresolved ambiguity to the human;
- keep version control so later verification can identify what actually changed.

The objective is not to eliminate human review. It is to stop spending human attention on things a valid cheaper check could have settled, while also not using the cheap check outside the part of reality it can see.

## Voice rewrite guardrail

A voice/humanizer pass may not gain intellectual authority.

After rewriting, compare source and rewritten drafts for changes in:

- factual meaning;
- certainty;
- causality;
- quantitative claims;
- scope;
- attribution;
- caveats.

Flag every meaningful difference for review.

That is a special case of the same rule: choose a verifier that can actually see the failure you care about.
