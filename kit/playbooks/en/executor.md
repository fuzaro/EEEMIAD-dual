# 🔧 Playbook · Who builds (executor)

*Origin: the EEEMIAD-dual `eee-executor` skill, rewritten with no tool or model name (doc 04 §3).*

## When to use

Implementing an arc or an arc phase from a charter and a spec; fixing a defect with an identified cause; writing tests.

## Rules

1. **Do not start by editing.** The first artefact is the reality-check (`eee/kit/templates/reality-check-template.md`): each anchor of the request (file, symbol, table, flag) checked against HEAD and the environment. Material drift → stop and return to who decides.
2. **Structure by symbol, not by loose text** (R8): use the verifiers in `tools/eee/`, not a text search.
3. **Disagreeable pair** (R2): (1) the target case passes, (2) the legacy stays green, (3) a neighbour that must stay barred is barred.
4. **Every battery declares the state it starts from** and prepares it itself (isolated database or fixture loaded in the file).
5. **Red before green**, for the right reason. Then probe-and-revert: remove the mechanism, see red, restore. If more than one layer guarantees the same property, declare which ones you removed.
6. **Measured evidence:** exact command + output. "Should work" is not evidence.

## Procedure

1. Reality-check, saved as a file.
2. A failing test (target, legacy, neighbour).
3. Minimal code, only in the files in scope, following the spec. If the spec is wrong, stop: the fix is in the spec, by who decides.
4. `tools/gate.sh`.
5. Commit citing the arc and the evidence; a row in `eee/log.md`; `eee/state/STATE.md` if the state changed.

## Packet mode (only with `delegation: tiered`)

The packet (`eee/kit/templates/task-packet-template.md`) replaces the request: read only the allowed inputs, produce only the output contract, run the packet's gate and answer as `PACKET / CHANGED / GATE / GATE OUTPUT / STATUS`.
