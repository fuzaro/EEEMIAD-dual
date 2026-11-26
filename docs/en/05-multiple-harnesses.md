# 🎛️ 05 · Several harnesses in one project

*The dual mode with agents from different tools and models working in the same repository, coordinated by a terminal multiplexer. herdr is the reference instance*

> [!NOTE]
> The roles (who decides, builds, writes the oracle and checks) are in [doc 01](01-dual-agent-workflow.md); the closed packet and the two keys, in [doc 03](03-cross-session-communication.md); the harness-neutral installation, in [doc 04](04-harness-neutral-installation.md). This document adds what changes when the roles run **at the same time**, in different harnesses, and someone coordinates them.

---

## 1. Why several harnesses

A checker with the author's model and tool tends to err where the author erred: it reads the same passage the same way, takes the same shortcut and trusts the same output. The independence the disagreeable pair asks for (R2) grows when the checker comes from another vendor, with another harness and another context. This is the classic design-diversity argument of fault-tolerant systems ([Avižienis, 1985](https://doi.org/10.1109/TSE.1985.231893)), with the caveat the same literature measured: independent versions do not fail independently ([Knight & Leveson, 1986](https://doi.org/10.1109/TSE.1986.6312924)). So EEE does not assume the gain: it measures it. See §7.

| Transport | How packages move | When to use |
|---|---|---|
| **manual** | the operator copies the package path from one session to another | two agents, few exchanges; nothing to install |
| **herdr** | an orchestrator creates the panes, starts the agents, sends the line with the path and waits for the state | three or more agents, repeated rounds, cross-checking |

## 2. Rules

| # | Rule | Why |
|---|---|---|
| H1 | **No agent types into another's terminal.** Commands that send keys or text to another pane are denied by the harness configuration; where there is no lock, the playbook carries the rule. | Typing into a blocked pane is approving another agent's permission prompt. Approval belongs to the operator (doc 03, rule 5). |
| H2 | **Handoff in a file** (`eee/handoff/<arc or round>/`). The message carries one line and the path. | What only existed on a screen is not evidence. |
| H3 | **An agent's state is not a gate.** `done`, `idle` and `working` are detected from the screen or by an integration; they tell you when to look. | A "done" agent may have delivered the wrong thing; the re-run checker decides. |
| H4 | **One write context per role.** While reading, each agent writes only its own file; once there is code, each role gets its own worktree. | Concurrent writes to one file erase work silently. |
| H5 | **No secret on screen.** The checker fails any line shaped like a secret; pane history stays off. | One agent's screen is read by another. |
| H6 | **Minimal surface.** Integrations that edit each harness's configuration go in only after the operator reviews the diff. | They change the tool's behaviour outside this project. |

## 3. Topology

```mermaid
flowchart LR
    OP([operator]) -- answers every blocked --> A & B & C
    O[orchestrator] -- line + path --> A[reader A · harness 1]
    O -- line + path --> B[reader B · harness 2]
    O -- line + path --> C[reader C · harness 3]
    A -- r-A.md --> H[(eee/handoff/)]
    B -- r-B.md --> H
    C -- r-C.md --> H
    B -. checks A .-> H
    C -. checks B .-> H
    A -. checks C .-> H
```

The orchestrator neither builds nor approves. Checking goes round in a circle (B checks A, C checks B, A checks C), always with a harness different from the author's.

## 4. The first round: reading

Before giving work to a new agent, prove it read the project. The reading round is cheap and already exercises every rule.

1. **Install:** `python3 ~/EEEMIAD/starter/eee_init.py <folder> --herdr --harness claude,codex,antigravity --lang en`. On top of the dual mode, it installs the orchestrator playbook, the reading package in `eee/handoff/r1/`, the checker `tools/eee/check_reading.py` (with its disagreeable pair) and, for Claude Code, the H1 lock in `.claude/settings.json`.
2. **Start, in the project folder:** `herdr`; in the first pane, the orchestrator (for example, `claude`); paste the prompt `eee_init` printed.
3. **The package** asks each agent for three facts only a reader gets right: the single-gate command, how many hard rules `AGENTS.md` has, and which pending items are open in the state. The checker extracts the same facts from the repository at check time, with nothing fixed in its code.
4. **The cross-check** produces one verdict per answer (`v-<author>-by-<checker>.md`). The checker fails a verdict by the author itself, or by the same harness without `same_family: true` declared.
5. **Answer every permission prompt** that shows up in the panes yourself.

## 5. Configurations

| Configuration | Checker rule | What the check proves |
|---|---|---|
| **Mixed** (different harnesses) | harness ≠ author's | independence across tools and models |
| **One harness, N instances** | instance ≠ author's; declare `same_family: true` | context independence only; a systematic model error passes both ends |
| **With an alternative** (an open harness in any role) | harness ≠ author's | same as mixed |

## 6. herdr as the reference instance

Tested with **herdr 0.9.5 (TUI)**, Claude Code, Codex and Antigravity, with no integrations installed (state detected from the screen).

| Action | Command |
|---|---|
| guide for the orchestrator agent | `herdr --skill` (works only inside herdr) |
| start an agent in a pane | `herdr agent start <name> --kind <claude\|codex\|agy\|opencode\|…> --pane <pane>` |
| send the line | `herdr agent prompt <name> "<line>" --wait` (refuses a blocked agent) |
| wait | `herdr agent wait <name> --until done` |
| read the screen | `herdr agent read <name>` |
| worktree per role | `herdr worktree create` |
| **forbidden (H1)** | `herdr pane send-keys`, `pane send-text`, `pane run`, `agent send-keys` |

**Known limits:**
- In Claude Code, the H1 lock is the `deny` in `.claude/settings.json`, and Claude Code reads that file **from the folder where the session starts**. Opened in another folder, the orchestrator ran the forbidden command. To hold in any folder, the rule must go into the user configuration or a hook; that is the operator's decision.
- Codex and Antigravity got no equivalent lock in this version: the playbook carries the rule.
- Without integrations, an agent may look idle while working in the background. Hence H3.

## 7. What the pilot showed

A reading round with four agents (two Claude Code instances, Codex and Antigravity) on a real project. The defects, by their form:

| Defect | Who caught it | Rule that stayed |
|---|---|---|
| The checker demanded the exact spelling of a field and failed two right answers (a secret's location written with the resource type before the path). | comparing the answers and reading them | **Compare form, not spelling.** The disagreeable pair needs right answers written in more than one way. |
| The checker, called directly as the charter said, fell on the machine's old Python and broke. | the checker that followed the playbook literally; the other two worked around it without recording | The script re-executes itself on a compatible Python. **Prefer checkers that run the command literally:** a workaround hides the defect. |
| The package was fixed after delivery, and one answer was judged by the new contract. | the checker | **A delivered package does not change.** A new version is a new file. |
| The orchestrator, opened outside the project folder, ran the forbidden command. | the lock test (T3) | **Test the lock before creating agents.** |
| Two parallel sessions picked the same arc, item and journal number from local memory. | the `push` | **Fetch the remote before numbering.** The gate should fail repeated numbers. |

Result of the round: three right answers out of three, after the checker fix, and three verdicts, all from a harness different from the author's. The H1 lock failed outside the folder and held inside it.

**Not proven:** that independence across harnesses catches more defects **in code** (the round was reading); that every harness has an H1 lock; that state detection without integrations is reliable for all.

## 8. Checklist

```markdown
- [ ] Orchestrator started in the project folder; H1 lock tested before the agents (denied)
- [ ] Roles in the charter (`roles:`): name, harness, model, who checks whom
- [ ] Every package and answer in `eee/handoff/<round>/`; message = line + path
- [ ] Package checker with a disagreeable pair, including right answers written in different ways
- [ ] Check by a different harness (or `same_family: true` declared)
- [ ] Every `blocked` answered by the operator
- [ ] Charter and `eee/log.md` with the result, the R15 level and what is not proven
```
