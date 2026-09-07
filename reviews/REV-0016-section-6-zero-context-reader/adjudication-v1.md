# REV-0016 adjudication — Section 6 zero-context reader

Status: **completed**

Run: `20260906T234911Z-5bb3abfd`

The single reader condition was valid and completed under the frozen envelope: GPT-5.6 Sol, high reasoning, stateless application execution, no tools, `store:false`, zero retries.

This review is a **reader-comprehension / trust / prose-friction probe**, not independent empirical evidence and not an evidence adjudicator. Its value is whether a fresh reader detects ambiguity, overstatement, inaccessible machinery, or practical gaps that the producer support audit missed.

## Reader verdict

`revise`

The reader recovered the intended thesis accurately: a favorable AI metric can be real while answering a narrower question than the decision-maker later claims it answered. The reader also correctly recovered the two main non-equivalences:

- assisted performance versus later unaided performance;
- individual/local gain versus collective/organizational gain.

The reader did **not** interpret the section as anti-AI advocacy. It read the chapter as anti-hype / anti-category-error, with positive and countervailing evidence visible.

## Accepted revisions

### 1. Remove ambiguous precision from the Bastani passage

Accepted.

The draft said `17% worse than control` without defining whether the paper's percentage was relative, percentage-point, or another transformation in the reader-facing prose. The underlying EVD preserves the reported 17% result, but the prose pilot does not need the number to establish the non-equivalence.

Revision: use `performed significantly worse than control` in the body. Preserve exact quantitative provenance in the evidence layer / eventual citation apparatus.

The unexplained `127% better at math` flourish was also removed. It corresponded to the tutor's assisted-practice result in the evidence layer, but the joke made a real statistic look fabricated or contextless.

### 2. Replace `proves` with bounded language

Accepted.

Revision: `In that experiment, it shows...`.

Reason: the chapter itself argues against promoting bounded results into broader laws. Its diction should model that rule.

### 3. Bound the durable-capability synthesis

Accepted.

The sentence `The current evidence does not support one durable-capability effect in either direction` asked the reader to trust an unseen corpus-wide assertion.

Revision: `The examples discussed here do not justify one expectation about later unaided capability across settings.`

This remains consistent with CLM-0006 while making the visible basis clear.

### 4. Clarify outcome mismatch versus level mismatch

Accepted.

The Doshi & Hauser case remains the clean aggregation-level example: individual story ratings and distribution-level similarity are different outcomes at different levels.

The Microsoft 365 Copilot case is now explicitly described as a **messier** example. It is not represented as a pure worker-to-organization measurement ladder. The prose now says that local email-time savings coexist with no detected broad change in measured task quantity/composition, while acknowledging that these are different outcomes and partial telemetry.

### 5. Replace `higher level` with `level relevant to the decision`

Accepted.

Reason: organizational outcomes are not inherently more important than individual outcomes. The issue is inferential scope, not a normative hierarchy.

The revised practitioner rule also permits explicitly labeled proxy evidence where direct measurement is infeasible.

### 6. Remove unsupported or underdeveloped side arguments

Accepted.

The opening no longer introduces `human + AI beat human` -> `best available system`, because that CLM-0002 argument belongs in the configuration chapter and was not developed here.

The detailed worker-moderator mini-section was compressed into the broader conditionality discussion. The entrepreneurship reversal remains conceptually represented as counter-pressure against a universal `who benefits most` story, without asking this chapter to explain the full study.

### 7. Remove internal traceability codes from reader-facing prose

Accepted.

The `Draft traceability notes` block was removed from the chapter. Traceability remains in the producer support audit and repository evidence layer. Reader-facing prose should not end by dumping internal IDs on someone who cannot use them in the moment.

### 8. Add a bounded before/after success-claim example

Accepted.

The revised practical section now contrasts:

- `AI increased productivity.`
- a bounded statement specifying population, assistance design, outcome, measurement period, comparator, and unmeasured outcomes.

It also recommends defining the **decision question before choosing the metric**.

### 9. Apply the same anti-slippage rule to negative AI claims

Accepted.

The revised chapter explicitly says negative findings do not get a free pass to become broader anti-AI conclusions. This addresses a real trust risk: a methodology that only interrogates favorable AI results would be advocacy disguised as rigor.

### 10. Trim performative flourishes

Accepted selectively.

Removed / softened:

- `127% better at math` flourish;
- `same beige paste`;
- `reviewed corpus has become increasingly hostile`;
- `some of the most important failure modes`;
- broad reassurance `AI can work extremely well`.

Retained:

- `success do a bunch of unpaid conceptual labor`;
- `percentage in a slide deck`;
- `forty-seven-cell evaluation matrix`;
- `Better at what, exactly?`.

These retained lines carry the argument rather than merely decorating it.

## Not treated as evidence corrections

The reader asked for more operational guidance about resolving conflicting outcomes. Useful, but this chapter's evidence supports the narrower rule that outcomes must be specified and measured separately; it does not provide a universal multi-objective decision procedure.

No new claim was created for tradeoff resolution.

The reader also found the Copilot case less clean than the creativity case. That criticism changed the prose framing but does not invalidate CLM-0007, whose canonical scope already treats the two source families as unlike examples of lower-level results being insufficient by themselves to establish broader outcomes.

## Result

REV-0016 earned its cost.

It did not discover a broken central thesis. It found several places where technically supportable producer prose was **harder for a fresh reader to calibrate than the producer realized**:

- unexplained precision;
- corpus-wide authority language;
- hierarchy-ish wording;
- reader-inaccessible internal IDs;
- side arguments introduced without enough local development;
- practical guidance that could be made more concrete.

The resulting V1 draft is shorter, more bounded, more actionable, and less likely to be read as selectively skeptical of positive AI findings.

No second reader call is warranted for this pilot. Further reader testing should wait until multiple chapters exist and can be evaluated as an argument rather than one isolated section.
