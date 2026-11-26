# Changelog

All notable changes to EEEMIAD-dual are documented here. Format follows [Keep a Changelog](https://keepachangelog.com/).

## [0.6.0] — 2026-11-26

Several harnesses in one project, with herdr as the reference transport (operator decision after the pilot; installed by `eee_init --herdr`, EEEMIAD 2.0.0).

### Added
- `docs/{pt,en}/05-*`: several harnesses in one project. Why (design diversity, with its measured caveat), rules H1–H6, topology, the first round (reading), configurations (mixed, one harness with N instances, with an alternative), herdr 0.9.5 as the reference instance with its known limits, and what the pilot showed, told by the form of each defect.
- `kit/playbooks/{pt,en}/orchestrator.md`: the orchestrator hands out packages, waits and checks; never builds, approves or types into another terminal. Adapter `eee-orchestrator`.
- `kit/herdr/`: reading package (PT/EN); `check_reading.py`, which checks answers against facts extracted from the repository at check time and fails a verdict by the author or by the same harness without `same_family: true`; its disagreeable pair (16 cases, including right answers written in different forms and a direct call through the shebang); `claude-settings.json` denying the commands that type into another pane.

### Changed
- Proposal `propostas/2026-11-26-multi-harness-herdr.md`: status `ACEITA`, with the pilot result.

## [0.5.0] — 2026-11-26

EEEMIAD-dual becomes EEE's *dual mode of use*, installable by the EEEMIAD starter (EEEMIAD 1.8.0).

### Added
- **`kit/`**: what `eee_init --dual` installs into a project.
  - `kit/playbooks/{pt,en}/`: the five roles (architect, executor, gate-checker, task-router, cross-session) rewritten with no tool or model name (doc 04 §3), with every path pointing to the installed project.
  - `kit/adapters/{pt,en}/claude/`: Claude Code skills and agents as thin adapters (≤ 20 lines, pointer to `eee/playbooks/`, model mapping only here).
- Cross-session playbook: **no agent answers another agent's approval prompt**; the handoff is a file in the repository (`eee/handoff/<arc>/`) and the channel carries only the path; an agent's state (finished, idle) is a signal to look, not a gate.
- `propostas/2026-11-26-multi-harness-herdr.md`: dual mode across harnesses, with herdr as an optional transport (part 1 accepted; part 2 as pilot arc).

## [0.4.1] — 2026-11-17

### Changed
- Brief template (PT/EN): pre-flight gains *target state* (6), *live reproduction read or write* (7) and *request item* (8), following EEEMIAD 1.6.0.
- `eee-executor` 1.2.0: every stateful battery declares and prepares its starting state; probe-and-revert declares the layers it removes, with one test per redundant layer.
- `eee-module-builder`: report lines for the layers removed and the starting state.

## [0.4.0] — 2026-11-17

### Added
- **Harness-neutral installation** guide (`docs/pt/04-instalacao-neutra.md`, `docs/en/04-harness-neutral-installation.md`): how to install this repository's roles in a project so that another tool, model or person continues from the repository. `AGENTS.md` as entry point; skills rewritten as neutral playbooks in `eee/playbooks/`; Claude Code skills and agents as adapters of at most 20 lines checked by the single gate; operational state and evidence journal in the repository; session memory as a shortcut. Mapping table, adapter example, anti-patterns, checklist.

### Changed
- `eee-architect` 1.1.0: step 1 seeds from the repository (`AGENTS.md`, operational state, journal); new step 5, record the journal line and the state in the same commit.
- `eee-executor` 1.1.0: step 4 runs the project's single gate; journal line on state changes.
- `eee-gate-checker` 0.3.0: the packet's gate is a subset of the single gate, never a weaker command.
- `eee-task-router` 0.3.0: agents installed as adapters in harness-neutral projects; journal line at the arc's closure.
- Agents: read the project's `AGENTS.md` first; its hard rules prevail.
- Cross-session guide and message template: the source of a remote credential is recorded in the operational state (where, never the value); rounds that change an environment get a journal line.

Principle (tool-neutral) in EEEMIAD 1.5.0, ch. 08 §8.

## [0.3.0] — 2026-11-15

### Added
- **Cross-session communication** guide (`docs/pt/03-comunicacao-entre-sessoes.md`, `docs/en/03-cross-session-communication.md`): the protocol used to run a pre-flight, a deploy and a timed rollback from a second Claude Code session (Remote Control) that held the cluster credential. Closed-packet messages, two keys for writes, secrets that do not travel, restart of the remote session, correction protocol, verification of what comes back, anti-patterns.
- `templates/{pt,en}/cross-session-message-template.md`.
- `eee-task-router`: criterion 0, remote packet.

Principle (tool-neutral) in EEEMIAD 1.4.0, ch. 08 §7.

## [0.2.0] — 2026-11-14

### Added
- **Optional delegation by context level**, enabled only by the operator's *yes* at the questions phase and recorded in the charter (`delegation: tiered`); default `none`. Guide in `docs/pt/02-delegacao-por-nivel.md` and `docs/en/02-tiered-delegation.md`.
- `agents/`: Claude Code agent definitions with declared model and tools: `eee-local-executor` (haiku), `eee-local-checker` (sonnet, no edit tools), `eee-module-builder` (sonnet), `eee-oracle-writer` (a model different from the builder's).
- Skills `eee-task-router` (ask, classify, dispatch, record) and `eee-gate-checker` (gate before reading, never edits).
- `eee-architect` step 0 (the question) and `eee-executor` packet mode.
- Evaluation ledger: "Delegation record" section (level, models, gate on first attempt, attempts, escalation, cost).

Principle (tool-neutral) in EEEMIAD 1.3.0, ch. 08 §6, and its `task-packet-template.md`.

## [0.1.0] — 2026-11-13
- Foundations: dual-agent workflow (PT/EN), brief and evaluation-ledger templates, `eee-architect` and `eee-executor` skills.
