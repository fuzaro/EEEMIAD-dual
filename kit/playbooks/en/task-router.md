# 🧭 Playbook · Task division by context level (optional)

*Origin: the EEEMIAD-dual `eee-task-router` skill and EEEMIAD ch. 08 §6. Levels are of **context**, not of model brand: each harness maps "small", "intermediate" and "large" to the models it has, in its own adapter.*

## Only with a "yes"

Ask once, before the arc's first charter. Without an explicit "yes" from the operator, record `delegation: none` and stop here.

## Levels

| Level | Reach | Executes | Checks |
|---|---|---|---|
| Local | one spec section and up to two files, with a mechanical gate | small model | intermediate, **against the gate** (`gate-checker.md`) |
| Module | one charter, its spec and the module's code | intermediate | who decides, at the gates (probe-and-revert, pair 3) |
| System | decisions: contract, flag, ADR, conflict between layers, pre-flight | large | the operator (`done@gate`) |

## Classifying each line of the charter checklist (in this order)

0. Needs a credential, network or machine only another session has → **remote packet** (`cross-session.md`).
1. Needs a decision → **system**.
2. Reads more than one module → **module**.
3. Has no mechanical gate → cannot be local → **module**.
4. Otherwise → **local**.

An arc's oracle is a packet of its own, written by a model **different** from the builder's, without reading the implementation.

## Record

One row per packet in the "Delegation record" section (`eee/kit/templates/evaluation-ledger-template.md`): level, harness and model, gate on the 1st attempt, attempts, escalation, cost when the harness reports it. At closing, compare the local escalation rate with the charter's limit; above it, the classification rule is what gets corrected.
