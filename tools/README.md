# Research Integrity Engine

This is the deliberately small executable layer under the Markdown research ledger.

The repo stays readable by humans. The first fenced `yaml` block in Source, EVD, CLM, and DEC records is also treated as structured data that can be checked mechanically.

## Run it

```bash
python -m pip install -r requirements-dev.txt
python tools/research_integrity.py
```

For machine-readable output:

```bash
python tools/research_integrity.py --json
```

Warnings do not fail CI in V1. To make them fatal locally:

```bash
python tools/research_integrity.py --fail-on-warn
```

## What V1 can actually know

The checker enforces deterministic invariants such as:

- duplicate or malformed IDs;
- invalid record statuses;
- broken Source -> EVD references;
- broken DEC dependencies;
- accepted decisions depending on candidate/rejected sources or merely extracted/superseded EVDs;
- a `supported` claim with no EVD-level support;
- evidence-index IDs that do not match the actual EVD files.

It also surfaces non-fatal provenance debt such as missing source hashes and missing evidence fingerprints.

## What V1 intentionally refuses to pretend it knows

It does **not** decide:

- whether a study is methodologically good;
- whether an EVD interpretation is fair;
- whether a research gap is semantically stale or closed;
- whether a claim is true;
- whether two model reviews are epistemically independent;
- whether a human judgment was correct.

Those are not currently deterministic invariants. Turning them into red/green CI checks without a defensible oracle would recreate the exact verification failure this project is documenting.

## Severity

- `ERROR` — a deterministic ledger invariant is broken; CI fails.
- `WARNING` — a meaningful integrity/provenance problem that may be legitimate during migration; CI reports it but passes.
- `INFO` — useful debt/health signal, not a failure.

The goal is not to make the repository green by weakening checks. The goal is to make every red check mean something precise enough that we trust the checker when it complains.

## EXP-0008 offline post-run preservation

`python tools/prepare_exp0008_analysis.py` verifies the canonical completed run's
raw byte hashes, schedule/envelopes, mechanical summary and blinded packet without
an API client or credential access. `--staged` also checks staged raw byte hashes
and scans staged additions/modifications for credential/path patterns. See the
[post-run documentation](../experiments/EXP-0008/analysis/README.md) for scope,
limitations, reproducibility and the adjudicator/reveal-map handoff boundary.
