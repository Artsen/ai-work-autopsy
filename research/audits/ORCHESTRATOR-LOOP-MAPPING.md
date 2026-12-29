# Human-Orchestrator Action Mapping

## Purpose

Map recurring conversational inputs to orchestrator actions and downstream project changes observed in the two exported orchestrator sessions.

This is a descriptive case artifact. It does **not** claim these interaction types are optimal, universal, or causal.

## Mapping

| Human input pattern | Immediate meaning in context | Typical orchestrator action | Typical downstream effect |
|---|---|---|---|
| `great, now what` / `please continue` | delegate local sequencing | inspect current repo/CI/open work; choose next dependency | issue/PR closure, new issue/branch, next bounded task |
| `take the wheel` | explicit transfer of operational control | finish currently earned work; move immediately to next dependency | PR merge, issue closure, next policy/experiment opened |
| `dumb it down` / `what happened, what did we learn` | comprehension/governance check | re-summarize formal project state in ordinary language | human verifies the process still corresponds to intended project |
| methodological hunch (`should we use API instead of copy/paste?`) | human identifies uncontrolled variable | formalize concern into experiment/harness/control requirement | EXP-0008/API harness path |
| novelty hunch (`are we rebuilding things people already solved?`) | human questions bespoke infrastructure | open prior-art/wheel-audit research line | DR-0002 / build-vs-borrow decisions |
| resource constraint (`Astra costs money`) | human sets economic boundary | restrict Astra to local/private/mechanical work | revised tool-routing policy and fewer Astra calls |
| publication constraint (`repo should show the sauce`) | human defines end-state/product value | preserve receipts; treat repo as reader-facing audit trail | stronger provenance/publication motivation |
| raw terminal/Astra output | local observation/execution receipt | validate result envelope and interpret failure/result | next experiment state, code fix, adjudication, or no-op |
| `CI is failing on all recent commits` | anomaly report | inspect whether failures share one cause | historical receipt/live-state test semantics corrected |
| accidental rerun / wrong command | execution mistake | classify as redundant/invalid observation; avoid hiding it | failure preserved; next diagnostic narrowed |
| pushback on interpretation (`this is just because it did not know the paper was already there`) | human challenges narrative inflation | narrow interpretation to ordinary context/state failure | prevents turning incidental event into grand causal proof |
| `are we side-tracked? how much longer?` | stop/proportionality pressure | reassess remaining research vs writing value | shift toward synthesis/manuscript rather than more infrastructure |

## High-leverage human contributions visible in the logs

The human contribution is easy to underestimate because many turns are short. Several major project branches begin with human-originated observations rather than orchestrator-originated plans:

1. **Controlled-review context:** concern that copy/pasted ChatGPT windows do not tightly control memory/system context -> API-harness experiment.
2. **Prior-art pressure:** concern that the project may be rebuilding established standards/tools -> DR-0002 wheel audit.
3. **Astra cost boundary:** request to reserve paid local agent work for cases that actually require it -> explicit tool-routing discipline.
4. **Public-repo goal:** desire to eventually expose how the work was made -> stronger durable-receipt/publication orientation.
5. **Comprehension checks:** repeated requests for plain-English recaps -> periodic validation that the formal project still makes sense to its producer.
6. **Narrative correction:** rejection of V2's formalized retrospective story -> current log autopsy and reconstruction of the actual conversational operating model.

## What the orchestrator adds

The orchestrator most consistently contributes:

- dependency ordering;
- bounded next-step selection;
- conversion of vague concerns into tests/decisions/issues;
- GitHub state reconciliation;
- experiment freeze and validity rules;
- tool routing;
- interpretation of local execution receipts;
- refusal to count invalid/redundant runs as evidence;
- translation from chat into durable research state;
- restartability across model/session boundaries.

## What the human adds

The human most consistently contributes:

- project direction;
- taste and publication goals;
- cost constraints;
- anomaly detection;
- skepticism about overformalization;
- intuitive methodological concerns;
- willingness to execute local/manual steps;
- periodic comprehension checks;
- stop/continue authority;
- editorial judgment about what actually matters.

## Working interpretation

The logs do not support the simple story that either party independently decomposed the whole project.

A more faithful description is:

> The human repeatedly supplied high-level intent, constraints, anomalies, and taste. The orchestrator repeatedly transformed those inputs into operational decomposition, formal records, experiments, and next actions. The human then executed the pieces requiring local/manual access and returned the resulting receipts. Durable GitHub state allowed the loop to survive context changes and new orchestrator instances.

This makes task decomposition **distributed across the interaction** rather than attributable to one actor.
