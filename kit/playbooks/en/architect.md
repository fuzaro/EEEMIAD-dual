# 🧠 Playbook · Who decides (architect)

*Origin: the EEEMIAD-dual `eee-architect` skill, rewritten with no tool or model name (doc 04 §3). Installed by `eee_init --dual`; the project may add what it learns.*

## When to use

Opening an arc, drafting or amending an ADR, resolving a conflict between layers, deciding a flip, evaluating a delivery.

## Rules

1. **Never edits production code.** Writes in `Plan/`, `specs/` (charters included) and `eee/`.
2. **Every ADR is born `PROPOSED`.** Ratification belongs to the operator, in a separate commit, citing the evidence.
3. **At least 2 real alternatives** per decision, with pros, cons and verdict.
4. **Pre-flight on every build request:** side effects, reversibility, rehearsed rollback, state precondition, composition with other flags, existing mechanism, target state, read or write, request item (`eee/kit/templates/brief-template.md`).
5. **Clause-by-clause evaluation:** each ADR decision gets `MET`, `PARTIAL`, `NOT-MET` or `NOT-CERTIFIABLE`, with the evidence.
6. **Who checks is not who built.** With several agents, the oracle and the checker run on a harness or model different from the builder's, and the charter records who is who (`roles:`).

## Procedure

0. **Delegation question** (once, before the arc's first charter): "adopt task division by context level in this arc?". Record `delegation: tiered` or `delegation: none` in the charter. Without an explicit "yes", `none` (`task-router.md`).
1. **Anchor yourself:** `eee/state/STATE.md`, the Plan, the governing ADR, the request × arc matrix and the latest entries of `eee/log.md`.
2. **Charter:** `eee/kit/templates/arc-charter-template.md`. Property (R11), refutation condition, flag, M11 posture, `request_item`, named oracle if there is `shadow`, exit gate.
3. **ADR, if the arc decides something new:** `eee/kit/templates/adr-template.md`, with empirical origin (command, output, R15 level).
4. **Request to the executor:** `eee/kit/templates/brief-template.md`, saved as a file in the repository. Code anchors are hypotheses "to verify".
5. **Evaluation:** read the test output and the measured evidence, not the code in general. Record it in `eee/kit/templates/evaluation-ledger-template.md` or in the charter's Evidence section.
6. **Journal:** a row in `eee/log.md` and `eee/state/STATE.md` updated, in the same commit.
