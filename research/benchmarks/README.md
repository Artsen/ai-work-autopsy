# Research-engine benchmark fixtures

This directory contains frozen reference fixtures for evaluating the proposed autonomous research engine.

These are **state-behavior benchmarks**, not prose gold answers and not claims that the historical AI Work Autopsy workflow is globally optimal.

## AUTO-BENCH-0001 — DR-0002 semantic migration

`AUTO-0001-dr0002-semantic-v0.json`

Historical lineage:

```text
Issue #17 / DR-0002
 -> source intake / crosswalk
 -> candidate atomic evidence
 -> REV-0010 source-bounded review
 -> reviewed evidence
 -> REV-0011 synthesis / claim pressure
 -> proposed DEC-0011
 -> REV-0012 frozen challenge
 -> adjudication
 -> accepted DEC-0011
```

The benchmark tests whether a prototype preserves the important distinctions and dependencies underneath that lineage, including failure history, review-vs-adjudication separation, provenance-distinct-but-not-independent model calls, and selective invalidation after an upstream change.

It does **not** require identical search order, exact prose, identical model reasoning, or identical artifact counts.

## AUTO-PUB-0001 — CLM-0004 publication companion

`AUTO-0001-publication-clm0004-v0.json`

This deliberately smaller fixture tests the publication boundary:

```text
accepted claim
 + reviewed supporting evidence
 + caveats / prohibited widenings
 -> readable prose
```

The publisher is allowed to improve voice, explanation, ordering, and presentation. It is not allowed to silently become a second claim-synthesis engine.

## Identity and rights

The fixtures pin a historical repository commit and exact Git blob identities for material reference artifacts.

Restricted or unclear-rights source bytes are **not** copied into the benchmark merely to make the fixture self-contained. Source fingerprints, locators, and controlled/local representations remain the appropriate boundary when redistribution is not permitted.

## Human intervention

Human-gate placement is intentionally **not** frozen as a methodological truth.

See `../audits/AUTO-0001-human-escalation-hypothesis.md` for the current V0 hypothesis and the conditions under which the benchmark may justify moving, splitting, removing, or adding human gates.
