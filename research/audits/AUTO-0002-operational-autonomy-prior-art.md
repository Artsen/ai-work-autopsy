# AUTO-0002 — operational autonomy vs epistemic human gates

Status: **product implementation prior art / no runtime dependency selected**  
Tracks: Issue #63  
Date: 2026-09-07

## Trigger

Mitchell, Ghosh & Passi's `AI Agents Push Humans Out of the Loop` cites approval fatigue as a concrete failure of naive human-in-the-loop design. That prompted a follow-up inspection of a production implementation that directly addresses permission fatigue:

- Anthropic Engineering, **How we built Claude Code auto mode: a safer way to skip permissions**, 25 Mar 2026.

This is product/engineering evidence from one deployed system, not a general scientific result.

---

# Important distinction added

AWA needs to separate two kinds of human interruption that are easy to accidentally merge:

## Operational authorization

> Is this action allowed to happen?

Examples:

- write inside the current workspace;
- execute shell command;
- access an external service;
- publish/send/delete data;
- modify shared infrastructure.

## Epistemic adjudication

> Given the evidence and uncertainty, what should the research state conclude?

Examples:

- accept/revise/reject a disputed evidence record;
- decide whether conflicting source identities are materially equivalent;
- adjudicate a material claim under counterevidence;
- approve a publication wording that cannot be resolved mechanically.

These are different control problems and should not share one generic `ask human` mechanism.

---

# Useful mechanisms from Claude Code auto mode

Anthropic reports that Claude Code users manually approve 93% of permission prompts, motivating a move away from blanket per-action confirmation.

Its architecture uses a tiered policy:

```text
known safe operations
  -> allow directly

project-local reviewable operations
  -> allow directly

higher-risk operations
  -> classifier / policy gate

repeated denied behavior
  -> human escalation or termination
```

Other useful principles:

- evaluate the **real-world action impact**, not only surface command text;
- preserve a trust boundary around the current project/environment;
- treat user authorization as narrower than `related to the user's goal`;
- separate prompt-injection screening of incoming content from action authorization of outgoing tool calls;
- make the action classifier reasoning-blind to the producing agent's persuasive prose where possible;
- use a cheap first-stage filter and a more expensive second-stage review only on flagged actions;
- on a blocked action, prefer `deny and continue with a safer path` over immediately interrupting the human;
- after repeated denials, escalate rather than letting the agent route around the policy.

The reported deployed classifier is imperfect; Anthropic reports a 17% false-negative rate on its small curated set of 52 real overeager actions. Do not treat the classifier as a substitute for careful human authorization on high-stakes operations.

---

# Adaptation for AWA

## 1. Add an operational policy layer outside the semantic ledger

The semantic ledger records what happened and why. It should not itself decide filesystem/network permissions.

Longer-term architecture:

```text
research controller
  -> operational policy adapter
       -> allow / deny / escalate
  -> tool / model / connector
  -> ExecutionAttempt receipt
  -> semantic state transition if successful
```

The operational policy implementation can change without redefining research truth semantics.

## 2. Preserve denied actions as attempts

A denied or blocked action should remain an `ExecutionAttempt` with a typed outcome such as:

```text
policy_denied
policy_escalated
policy_retry_safer_path
```

It must not disappear merely because the agent later found another route.

This preserves the difference between:

> first choice was outside policy, then recovered

and

> first choice was always acceptable.

## 3. Do not make human authorization the default retry mechanism

If a blocked operation has a safe alternative, the engine should attempt the safe alternative first.

Human escalation is appropriate when:

- the requested external action is material and truly needs authorization;
- the policy cannot resolve user intent;
- repeated denials suggest the agent is pushing against the boundary;
- the action has irreversible / externally consequential blast radius.

This is separate from the epistemic human gate for material claim adjudication.

## 4. Freeze authorization context

When operational policy is model-assisted, preserve a receipt containing at least:

```text
policy version
candidate action / tool call
relevant user authorization
trust-boundary configuration
decision
reason category
model/config if model-assisted
```

Do not let `the classifier allowed it` become epistemic authority. It is an operational receipt.

## 5. Risk-tier actions rather than risk-tier research claims

The operational gate should reason about action blast radius / reversibility / trust boundary.

The epistemic gate should reason about claim materiality / evidence conflict / uncertainty.

Do not create one universal risk scalar that mixes these.

---

# AUTO-0002 impact

The current SQLite semantic-spine baseline does **not** need a real permission classifier.

It should, however, avoid baking `human hold` into `ExecutionAttempt` as though all pauses have the same meaning.

Minimum change for V0 tests:

- preserve an `attempt_type` / outcome distinction capable of representing operational denial separately from epistemic adjudication;
- ensure a denied operational attempt can be followed by a successful safer retry without erasing the denial;
- ensure neither event creates fake independent research evidence;
- keep `held_for_adjudication` reserved for semantic/research state, not every denied tool call.

A later live-agent spike can compare deterministic allowlists + policy checks against a runtime such as Pydantic AI / DBOS / LangGraph / Temporal without changing the ledger model.

---

# Product principle

> The engine should interrupt the human when judgement or authorization is genuinely scarce, not because the software has no better state model.

That principle now has two independent motivations:

1. research quality: human judgement should be reserved for unresolved material epistemic decisions;
2. cognitive usability: repeated low-value approvals train the human to stop meaningfully reviewing them.
