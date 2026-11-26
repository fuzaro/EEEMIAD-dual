# 📦 PACKAGE · Reading round (READ ONLY)

*EEEMIAD-dual docs 05 §4. First round of the dual mode with several harnesses: each agent proves it read the project before it gets work.*

## What not to do

- Do not edit, create or delete any file **outside** this folder (`eee/handoff/<round>/`).
- Run no command that writes to a database, cluster or service. Copy no secret value anywhere: record only **where** it lives.
- Do not type into another agent's terminal or answer another agent's approval prompt. If you are blocked, wait for the operator.

## Steps

1. Read `AGENTS.md` and the operational state (`eee/state/STATE.md`), in the order `AGENTS.md` sets.
2. Create `eee/handoff/<round>/r-<your name>.md` with this block, filled with what you **read** (not with what you assume):

   ```yaml
   name: <your name in the orchestrator>
   harness: <claude-code | codex | antigravity | gemini | opencode | ...>
   model: <model, or "unknown">
   files_read: [<paths you read>]
   gate_command: <the single-gate command, as written in AGENTS.md>
   hard_rules: <how many hard rules AGENTS.md has>
   open_pending: [<numbers of the open pending items in the state>]
   ```

3. Check it yourself: `python3 tools/eee/check_reading.py answer eee/handoff/<round>/r-<your name>.md` → `PASS`.
4. Answer the orchestrator with one line: `done: eee/handoff/<round>/r-<your name>.md`.
