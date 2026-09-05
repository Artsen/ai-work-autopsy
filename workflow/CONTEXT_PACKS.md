# Context Packs

This project should be larger than any one model context window.

That is intentional.

The repository is the long-term memory. Individual model runs receive curated context packs containing only what they need for the current job.

## Principle

**Large project, small working context.**

Do not solve context limits by dumping the whole repository into every model call.

## Typical chapter context pack

```text
chapter-brief.md
global-thesis.md
relevant-framework.md
preceding-chapters-summary.md
source-extracts.md
case-study-extracts.md
current-claims.md
voice-guide.md
open-questions.md
```

## Pack construction rules

A pack should contain:

- the job to be done;
- relevant current decisions;
- the minimum evidence needed;
- definitions the writer must preserve;
- known disagreements or unresolved questions;
- explicit exclusions when useful.

A pack should avoid:

- stale decisions;
- unrelated research;
- giant transcripts when a reviewed extract will do;
- raw source dumps without explaining why they matter;
- persuasive framing that prevents independent review.

## Reviewer isolation

When using an independent critic, create a different context pack.

A critic may need:

- the artifact under review;
- source evidence;
- acceptance criteria;
- known claims;

It may *not* need the full chain of reasoning that produced the artifact. Sometimes hiding that history is the point: we want an independent reconstruction, not another participant in the same groupthink.
