# EXP-0009 — Trial validity

This file freezes the **mechanical execution-validity** rule before any live EXP-0009 result exists. It does not judge scientific quality or whether an output is persuasive.

## Shared envelope requirements

Both conditions use the same base response-envelope checks inherited from the validated review harness:

- response status is completed;
- no incomplete-details condition is present;
- returned model identity is recorded;
- usage metadata is serializable and contains non-negative token counts;
- visible output is non-empty and not a refusal;
- application state is stateless;
- `store: false`;
- no automatic retry/replacement after a failed or invalid condition.

A failure before a valid response stops the run for execution adjudication.

## Blind inductive clustering

Additional requirements:

- tools remain disabled;
- visible output parses as one JSON object.

JSON is a hard mechanical gate here because the clustering output is intended for deterministic membership/comparison analysis and the condition has no citation-rendering tool surface.

## Blind external discovery

Additional requirements:

- at least one web-search call is present in the preserved response output;
- at least one source URL is preserved from the web-search source receipts.

The prompt still requests JSON, and parseability is recorded. **JSON parseability is not a hard validity gate for this condition.** Web-search/citation rendering is part of the research surface, and a substantive completed discovery result with preserved search/source receipts should not be discarded solely because its visible text is not machine-parseable JSON.

This does not license arbitrary prose drift. Output-format noncompliance remains an adjudication datum and can reduce usability/raise method cost; it simply does not trigger an automatic replacement call.

## Non-entailments

A mechanically valid condition does not mean:

- the clustering is a correct ontology;
- the discovered works are verified evidence;
- the model searched comprehensively;
- two conditions are independent evidence;
- cited sources support every synthesis statement;
- the result warrants changing any canonical claim.

Those questions belong to post-run adjudication and, for discovery candidates, primary-source verification.
