#!/usr/bin/env python3
"""Disagreeable pair of check_reading.py: the right answer passes, each kind of error fails. Runs with or without pytest."""
import os
import subprocess
import sys
import tempfile
from pathlib import Path

if sys.version_info < (3, 8):  # started through the shebang by an old python3: re-exec with a newer one
    import shutil
    for c in (os.environ.get("PYTHON"), "python3.13", "python3.12", "python3.11", "python3.10", "python3.9", "python3.8"):
        exe = c and shutil.which(c)
        if exe and os.path.realpath(exe) != os.path.realpath(sys.executable):
            os.execv(exe, [exe, os.path.abspath(__file__)] + sys.argv[1:])
    sys.exit("test_check_reading.py: Python >= 3.8 required; export PYTHON=<path>")

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from check_reading import check_answer, check_verdict  # noqa: E402

AGENTS = """# AGENTS.md · Probe

## Hard rules

1. One.
2. Two.
3. Three.

## Commands

```bash
tools/gate.sh            # single gate
npm run dev
```
"""
STATE = "# State\n\n## Pending\n\n| # | What | Who |\n|---|---|---|\n| 1 | a | b |\n| 2 | c | d |\n\n## Other\n\n| 9 | not pending |\n"


def project(d: Path) -> Path:
    (d / "eee/state").mkdir(parents=True)
    (d / "AGENTS.md").write_text(AGENTS, encoding="utf-8")
    (d / "eee/state/STATE.md").write_text(STATE, encoding="utf-8")
    (d / "eee/handoff/r1").mkdir(parents=True)
    return d / "eee/handoff/r1"


def answer(name="probe", **over) -> str:
    v = {"name": name, "harness": "codex", "model": "unknown", "files_read": "[AGENTS.md, eee/state/STATE.md]",
         "gate_command": "tools/gate.sh", "hard_rules": "3", "open_pending": "[1, 2]"}
    v.update(over)
    return "```yaml\n" + "\n".join(f"{k}: {x}" for k, x in v.items() if x is not None) + "\n```\n"


def verdict(author="a1", checker="c1", **over) -> str:
    v = {"author": author, "author_harness": "codex", "checker": checker, "checker_harness": "claude-code",
         "command": "python3 tools/eee/check_reading.py answer eee/handoff/r1/r-a1.md", "verdict": "APPROVED"}
    v.update(over)
    return "```yaml\n" + "\n".join(f"{k}: {x}" for k, x in v.items() if x is not None) + "\n```\n"


def run_answer(text: str, name="probe") -> list:
    with tempfile.TemporaryDirectory() as d:
        r = project(Path(d))
        p = r / f"r-{name}.md"
        p.write_text(text, encoding="utf-8")
        return check_answer(p, root=Path(d))


def run_verdict(text: str, author="a1", checker="c1", author_answer=None) -> list:
    with tempfile.TemporaryDirectory() as d:
        r = project(Path(d))
        if author_answer:
            (r / f"r-{author}.md").write_text(author_answer, encoding="utf-8")
        p = r / f"v-{author}-by-{checker}.md"
        p.write_text(text, encoding="utf-8")
        return check_verdict(p)


ANSWER_CASES = [
    ("right answer passes", answer(), True),
    ("gate in backticks passes (form, not spelling)", answer(gate_command="`tools/gate.sh`"), True),
    ("wrong gate command fails", answer(gate_command="npm test"), False),
    ("wrong hard-rule count fails", answer(hard_rules="8"), False),
    ("missing pending item fails", answer(open_pending="[1]"), False),
    ("row outside the Pending section does not count", answer(open_pending="[1, 2, 9]"), False),
    ("missing field fails", answer(model=None), False),
    ("name different from the file fails", answer(name="other"), False),
    ("secret-shaped line fails", answer() + "\npassword: hunter2hunter2\n", False),
]
VERDICT_CASES = [
    ("different harnesses pass", verdict(), {}, True),
    ("checker equal to author fails", verdict(author="a1", checker="a1"), {"checker": "a1"}, False),
    ("same harness undeclared fails", verdict(checker_harness="codex"), {}, False),
    ("same harness declared as same_family passes", verdict(checker_harness="codex", same_family="true"), {}, True),
    ("author_harness contradicting the answer fails", verdict(), {"author_answer": answer(name="a1", harness="antigravity")}, False),
    ("unknown verdict word fails", verdict(verdict="LGTM"), {}, False),
]


def direct_call() -> list:
    """Called through the shebang (the documented command), the script must find Python >= 3.8 and run."""
    with tempfile.TemporaryDirectory() as d:
        r = project(Path(d))
        (Path(d) / "tools/eee").mkdir(parents=True)
        tool = Path(d) / "tools/eee/check_reading.py"
        tool.write_text((HERE / "check_reading.py").read_text(encoding="utf-8"), encoding="utf-8")
        tool.chmod(0o755)
        (r / "r-probe.md").write_text(answer(), encoding="utf-8")
        p = subprocess.run([str(tool), "answer", str(r / "r-probe.md")], capture_output=True, text=True,
                           env={**os.environ, "PYTHON": ""})
        return [] if p.returncode == 0 else [f"exit {p.returncode}: {(p.stderr or p.stdout).strip()[-200:]}"]


def results() -> list:
    out = [(label, run_answer(text, name="probe"), ok) for label, text, ok in ANSWER_CASES]
    for label, text, kw, ok in VERDICT_CASES:
        out.append((label, run_verdict(text, **kw), ok))
    out.append(("called through the shebang, finds Python >= 3.8 and passes", direct_call(), True))
    return out


def test_disagreeable_pair():
    bad = [(label, errs) for label, errs, ok in results() if (not errs) != ok]
    assert not bad, bad


if __name__ == "__main__":
    res = results()
    bad = 0
    for label, errs, ok in res:
        passed = (not errs) == ok
        bad += not passed
        print(f"{'PASS' if passed else 'FAIL'}  {label}" + ("" if passed else f" -> {errs}"))
    print(f"{len(res) - bad}/{len(res)}")
    sys.exit(bad)
