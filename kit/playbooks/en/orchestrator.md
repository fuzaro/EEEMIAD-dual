# 🎛️ Playbook · Orchestrator of several harnesses

*Origin: EEEMIAD-dual docs 05. The orchestrator hands out packages, waits and checks; it does not build, does not approve and does not type into anyone's terminal. The reference commands are herdr's; another multiplexer works if it keeps the same rules.*

## Before starting

1. **Start in the project folder.** The harness reads its permission lock from the folder where the session starts; opened elsewhere, the lock does not apply.
2. **Test the lock before creating agents:** try to type into an empty shell pane (`herdr pane send-keys <pane> enter`). It must be denied. If it runs, stop and tell the operator.
3. Record the roles in the charter (`roles:`): name, harness, model, who checks whom. **Who checks is not who built:** a different harness; with a single harness, a different instance and `same_family: true` declared.

## The round

1. Create one pane per agent and start each one (`herdr agent start <name> --kind <harness> --pane <pane>`).
2. Send each agent **one line with the path** of the package (`herdr agent prompt <name> "<line>" --wait`). The content lives in the repository, in `eee/handoff/<round>/`.
3. Wait (`herdr agent wait <name> --until done`). **`done` is not green:** run the package's checker yourself on each answer.
4. Cross-check: send each checker only the paths of the package and of the answer, never the author's screen. The checker re-runs the checker script and writes `v-<author>-by-<checker>.md`:

   ```yaml
   author: <name>
   author_harness: <author's harness>
   checker: <name>
   checker_harness: <checker's harness>
   command: <the command it ran>
   verdict: APPROVED | RETURNED
   ```

5. Check the verdicts: `python3 tools/eee/check_reading.py verdict eee/handoff/<round>/v-*.md`.
6. Record in the charter (evidence §) and in `eee/log.md`, with the R15 level of each row.

## Never

- `herdr pane send-keys`, `pane send-text`, `pane run` or `agent send-keys`: they are how one agent approves another's prompt. A `blocked` agent belongs to the operator: stop and say so.
- Change a package already delivered. A new version = a new file (`01-…-v2.md`); the old answer is judged by the old contract.
- Treat an agent's state (`done`, `idle`) as a result.
