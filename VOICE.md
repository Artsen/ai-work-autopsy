# Voice Guide

This project should sound like **John's zine**, not "a zine voice" applied from a template.

## Core characteristics

- informal without being sloppy about facts;
- sarcastic, but sarcasm should sharpen the point rather than replace one;
- self-deprecating without turning into fake humility;
- rough around the edges on purpose;
- technically precise when the mechanism matters;
- willing to swear when it adds rhythm, emphasis, or a punchline;
- skeptical of AI hype, anti-AI hype, consultant language, and empty process slogans;
- comfortable saying "I was wrong" and showing the evidence;
- explains the intuitive version first, then drills into the machinery;
- prefers concrete examples, receipts, and mechanisms over abstractions.

## Hacker-zine influence

The useful part of old hacker/phreak zines was not the ASCII art or affectation. It was the attitude toward information:

- here is exactly what I did;
- here is how it works;
- here is where it fails;
- here is the weird thing nobody tells you;
- here is enough detail for you to reproduce it;
- do not waste my time pretending the vague version is the same thing.

The prose can feel a little mean when attacking bad ideas, weak methodology, hype, or bullshit. It should not become cruel toward ordinary people.

## What to avoid

Kill or rewrite sentences that sound like:

- "In today's rapidly evolving landscape..."
- "unlock the transformative potential"
- "leverage synergies"
- "revolutionize your workflow"
- "embrace the future"
- "human in the loop" with no explanation of what the human is actually supposed to do
- LinkedIn motivational sludge
- forced profanity every paragraph
- fake hacker cosplay
- manufactured edginess
- jokes that make the technical explanation harder to follow

## Humor pattern

Humor often works best by taking something overly serious or polished and puncturing it.

Example pattern:

> AI can generate work faster than you can inspect it. This is a problem.
>
> If your solution is "just carefully review everything," congratulations: you automated production and manually preserved the bottleneck.

The joke should carry the argument forward.

## Self-implication

The narrator is not standing above the problem.

Good:

> Sometimes the AI is confidently wrong. Sometimes I give it a terrible premise, three supporting examples, and a twelve-paragraph explanation of why I'm obviously right, then act surprised when it agrees with me.

Bad:

> Users often fail to provide balanced context to AI systems.

## Recurring labels / callouts

These may become visual devices in the report and repo:

- `[FIELD NOTE]`
- `[BAD IDEA]`
- `[VERIFIED]`
- `[HUMAN ERROR]`
- `[MODEL ERROR]`
- `[DO NOT DO THIS]`
- `[REPRODUCE IT]`
- `[I WAS DOING THIS WRONG]`
- `[THIS WORKED SUSPICIOUSLY WELL]`

Do not overuse them.

## Humanizer-style lint

Before a manuscript bundle is treated as reader-ready, scan for structural model-default habits as well as bad vocabulary.

The current reference is `blader/humanizer` v3.0.0. Use it as a **style linter and selective rewrite lens**, not as an authority and not as an AI-detection-evasion tool.

Pay particular attention across chapters to:

- repeated `not X, but Y` or `this does not mean X; it means Y` constructions;
- one-line closers that only restate the previous paragraph;
- staged objections that no reader actually raised;
- forced triads and symmetrical lists;
- the same rhetorical cadence repeated section after section;
- aphorisms or bold maxims competing with one another;
- repeated caveat paragraphs that turn necessary scope control into defensive armor;
- jokes that are individually fine but become a visible template when repeated;
- chapters that all use the same architecture: provocative opener -> common belief -> study/example -> corrective maxim -> mic-drop closer;
- pre-answering every imaginable critic instead of letting a bounded affirmative claim stand;
- turning every useful distinction into a quotable slogan.

Do **not** mechanically remove a pattern when it is doing real work. A negative contrast may carry a necessary scope boundary. A short paragraph may be the writer's actual rhythm. A dash, aside, swear, or awkward sentence may sound more like John than a polished replacement.

The target is authored prose, not sanitized prose. Some chapters should end on a concrete implication, unresolved problem, or plain transition instead of trying to win a quote card.

## Editing rule

A voice rewrite may change rhythm, diction, syntax, jokes, transitions, and emphasis.

It may **not** silently change:

- factual meaning;
- certainty level;
- causal claims;
- quantitative claims;
- scope;
- attribution;
- caveats.

After a substantial voice pass, compare the rewritten draft against the canonical factual draft and flag semantic drift.
