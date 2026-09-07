# REV-0017 — zero-context manuscript-bundle reader boundary

## Purpose

This is a **reader test**, not an evidence review.

The project now has four substantial evidence-heavy reader-facing sections. REV-0017 asks whether those sections form a coherent, trustworthy emerging argument when read together by a fresh reader.

## Frozen review object

The reader bundle contains, in manuscript order:

1. Section 2 — `The framework we wanted to be true`
2. Section 3 — `Configuration is a hypothesis, not a default`
3. Section 5 — `Verification is not a magic second opinion`
4. Section 6 — `Success can answer the wrong question`

Sections 0, 1, and 4 are not yet drafted and are therefore not supplied. The bundle header states this explicitly.

The bundle is generated deterministically from the committed manuscript files by `build_reader_bundle.py`. The live trial is authorized only after the generated bundle itself is committed and the builder's `--check` passes.

## Withheld from the reader

The reader does **not** receive:

- claim records;
- EVD records;
- source records;
- producer support audits;
- project outline or claim map;
- framework kill criteria;
- review history;
- producer reasoning;
- desired interpretation;
- repository browsing or tools.

Any project history visible to the reader is visible only because the manuscript prose itself explains it.

## Execution envelope

Exactly one planned condition:

- model: `gpt-5.6-sol`
- reasoning: `high`
- application state: stateless
- tools: none
- `store: false`
- retries: zero
- JSON required
- max output tokens: 24,000

No informed duplicate is planned.

A completed valid trial is never retried because its verdict is inconvenient.

If the trial is invalid/incomplete, preserve it and adjudicate replacement eligibility separately.

## What this review can establish

It can establish what **one fresh model reader under this frozen condition** perceived about:

- thesis;
- continuity;
- redundancy;
- hidden-framework smell;
- tone/trust;
- practical value;
- apparent overstatement;
- memorable takeaways;
- reader friction.

It does not establish:

- factual truth of the manuscript;
- adequacy of the underlying evidence;
- independent replication of any claim;
- how human readers generally will respond;
- statistical reader preference;
- that the reader's rewrite suggestions should be accepted.

## Adjudication rule

Treat each criticism by its underlying reader problem, not by label count.

Before changing prose, ask:

1. Is this a genuine comprehension/trust/continuity problem in the supplied text?
2. Would the proposed fix preserve canonical claim scope and evidence boundaries?
3. Is the reader asking for evidence or closure the project does not actually have?
4. Would the fix accidentally smuggle in a replacement framework?
5. Is the problem likely to be solved by an omitted bridge section, or is it structural inside the drafted material itself?

Reader feedback may be accepted, narrowed, deferred, or rejected.

## Independence note

REV-0017 is a distinct execution receipt, not independent empirical evidence. The same model family has participated elsewhere in the project. Its value here is fresh-reader perspective under withheld project context, not epistemic independence.