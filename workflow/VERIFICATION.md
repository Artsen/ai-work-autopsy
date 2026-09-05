# Verification Pipeline

The goal is not "humans must review everything." That does not scale once AI can produce more work than a person can reasonably inspect.

Use the cheapest reliable verification layer available, and reserve human attention for ambiguity, intent, tradeoffs, and judgment.

## Verification ladder

1. **Deterministic checks**
   - unit tests
   - integration tests
   - CI
   - schemas
   - type checks
   - linters
   - reproducible commands
   - known-good fixtures
   - structured diffs

2. **Primary-evidence checks**
   - compare claims against the actual paper, dataset, code, transcript, screenshot, or measurement
   - prefer direct evidence over summaries of evidence

3. **Independent model review**
   - use a separate model/context when practical
   - do not merely ask the producing model to reassure itself
   - isolate the critic from unnecessary persuasive framing

4. **Adversarial review**
   - challenge the human premise and the AI answer
   - separate observation from interpretation
   - construct the strongest competing explanation
   - identify evidence that would falsify the current conclusion

5. **Human judgment**
   - architecture
   - intent
   - product judgment
   - ethics
   - nuanced tradeoffs
   - decisions where no deterministic or evidentiary check can settle the issue

## Core rule

**Question yourself as hard as you question the AI.**

The human can be the original hallucination source.

## Artifact review

For large AI-generated artifacts, use tools and agents to narrow the review surface rather than asking a human to reread everything blindly.

Examples:

- test generated code instead of eyeballing every line;
- diff claims against cited sources;
- ask an independent reviewer to flag suspicious sections;
- run a semantic-drift review after voice rewriting;
- surface only failed checks and unresolved ambiguity to the human.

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
