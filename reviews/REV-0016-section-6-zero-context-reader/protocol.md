# REV-0016 — Section 6 zero-context reader review

## Purpose

Test the first substantial manuscript prose pilot as a **reader artifact**, not as another evidence audit.

The producer has already compared the draft against `CLM-0005`, `CLM-0006`, and `CLM-0007` and corrected known semantic-drift risks. REV-0016 asks a different question:

> What does a fresh reader think this section is claiming, and where does the prose lose trust, clarity, or scope?

## Why one call

One zero-context reader call is proportionate here.

There is no contamination question requiring an informed duplicate. A matched second same-model call would not become independent evidence merely because it saw producer notes.

## Blindness boundary

The reader receives only:

- a generic reader-review instruction;
- the manuscript section itself.

The reader does **not** receive:

- canonical claim files;
- EVD records;
- the section support audit;
- producer adjudication;
- manuscript outline/claim map;
- project history;
- external browsing/tools.

This is blindness to project context and producer intent, not model-prior independence.

## Execution

Use the existing `tools/run_api_research.py` single-condition runner:

- model: GPT-5.6 Sol;
- reasoning: high;
- application state: stateless;
- `store: false`;
- no tools;
- JSON required;
- zero automatic retries;
- 16,000 output-token ceiling;
- exactly one valid completed condition authorized.

## Replacement policy

Do not retry a valid but inconvenient result.

If the request fails before one mechanically valid result exists, preserve the failed artifact and adjudicate whether a replacement is warranted before another call.

## Adjudication rule

The reader does not control manuscript truth or claim state.

Its output is useful for:

- perceived thesis;
- confusion;
- apparent overreach;
- tone/trust;
- practical readability;
- likely memorable takeaway.

Evidence disputes that require source inspection remain outside this review and should be resolved against the canonical claim/EVD layer, not by asking the reader to guess.
