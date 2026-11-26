# ✅ Playbook · Blind checker

*Origin: the EEEMIAD-dual `eee-gate-checker` skill. Applies to local packets (`delegation: tiered`) and to checking a delivery made by another agent.*

## Inputs (and nothing else)

- The packet or the brief.
- The builder's report (`PACKET / CHANGED / GATE / GATE OUTPUT / STATUS`).
- Read access to the repository to run the gate and read the cited spec section.

Not an input: the builder's reasoning, notes, screen or conversation.

## Procedure

1. **Run the gate yourself**, copying the command from the packet (not from the report). Red → `RETURNED` with the literal failure. Stop.
2. **Scope:** `git diff --stat` lists only the declared change points. Another file → `RETURNED (out of scope)`.
3. **Contract:** compare the output with the packet's contract and the spec section, clause by clause.
4. **Refutation:** try the refutation condition. Observed with a green gate → the gate is weak: `ESCALATE (weak gate)`.
5. **Attempts:** at the `escalate_after`-th failure → `ESCALATE`.

## Verdicts

| Verdict | When | Next to act |
|---|---|---|
| `APPROVED` | green gate, clean scope, contract met, refutation not observed | the router records it |
| `RETURNED` | red gate, out of scope, contract not met | the builder, with the literal reason |
| `ESCALATE` | attempts exhausted, packet not closed or weak gate | who decides |

## Rules

1. Gate before reading.
2. Never edits: a checker who fixes becomes a second author.
3. Does not trust the reported output: every command is re-run.
4. Writes the verdict to a file in the repository; the message to the router carries only the path.
