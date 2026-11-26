#!/usr/bin/env python3
"""
check_reading · reading round of the dual mode with several harnesses (EEEMIAD-dual docs 05).

    python3 tools/eee/check_reading.py answer  eee/handoff/<round>/r-<name>.md [...]
    python3 tools/eee/check_reading.py verdict eee/handoff/<round>/v-<author>-by-<checker>.md [...]

answer:  each agent read AGENTS.md and the operational state and wrote what it found. The expected facts
         are extracted from the repository at check time (never fixed here): the gate command, the number of
         hard rules and the open pending items. Any line shaped like a secret fails the answer.
verdict: the cross-check. Fails when the checker is the author, or when both use the same harness without
         declaring `same_family: true` (then the check proves only context independence, not harness independence).

Exit: number of failed files (0 = all pass) · 2 usage error.
Origin: piloted on a real project in 2026-11 with Claude Code (two instances), Codex and Antigravity over herdr.
"""
import os
import re
import shutil
import sys
from pathlib import Path

if sys.version_info < (3, 8) and __name__ == "__main__":  # started through the shebang by an old python3: re-exec
    for c in (os.environ.get("PYTHON"), "python3.13", "python3.12", "python3.11", "python3.10", "python3.9", "python3.8"):
        exe = c and shutil.which(c)
        if exe and os.path.realpath(exe) != os.path.realpath(sys.executable):
            os.execv(exe, [exe, os.path.abspath(__file__)] + sys.argv[1:])
    sys.exit("check_reading.py: Python >= 3.8 required; export PYTHON=<path>")
elif sys.version_info < (3, 8):
    raise ImportError("check_reading.py: Python >= 3.8 required")

ROOT = Path(__file__).resolve().parents[2]  # installed at tools/eee/check_reading.py
ANSWER_FIELDS = ["name", "harness", "model", "files_read", "gate_command", "hard_rules", "open_pending"]
VERDICT_FIELDS = ["author", "author_harness", "checker", "checker_harness", "command", "verdict"]
VERDICTS = {"APPROVED", "RETURNED", "APROVADO", "DEVOLVIDO"}
SECRET_RES = [
    re.compile(r"(?i)\b(password|passwd|senha|secret|segredo|token|api[_-]?key)\s*[:=]\s*['\"]?[^\s'\"`]{6,}"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(r"\b(ghp|gho|github_pat|glpat|xox[bap])[-_][A-Za-z0-9_]{16,}"),
    re.compile(r"\bsk-[A-Za-z0-9_-]{20,}"),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(r"(?i)\b[a-z][a-z0-9+.-]*://[^\s:/@]+:[^\s@/]{3,}@"),  # credentials inside a URL
]


def section(text: str, titles) -> str:
    for t in titles:
        m = re.search(rf"^## {re.escape(t)}\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
        if m:
            return m.group(1)
    return ""


def find_state(root: Path) -> Path:
    for p in (root / "eee/state/STATE.md", root / "eee/state/state.md"):
        if p.exists():
            return p
    return root / "eee/state/STATE.md"


def expected(root: Path = ROOT) -> dict:
    agents = (root / "AGENTS.md").read_text(encoding="utf-8")
    state_p = find_state(root)
    state = state_p.read_text(encoding="utf-8") if state_p.exists() else ""
    gate = [l.split("#")[0].strip() for l in section(agents, ("Comandos", "Commands")).splitlines()
            if re.match(r"\s*\S*gate\S*(\s|$)", l) and not l.lstrip().startswith("#")]
    rules = re.findall(r"^\d+\. ", section(agents, ("Regras duras", "Hard rules")), re.M)
    pending = sorted(int(n) for n in re.findall(r"^\| (\d+) \|", section(state, ("Pendências", "Pending")), re.M))
    return {"gate_command": gate[0] if gate else None,
            "hard_rules": str(len(rules)) if rules else None,
            "open_pending": pending or None}


def parse(text: str) -> dict:
    m = re.search(r"```ya?ml\s*\n(.*?)\n```", text, re.S)
    out = {}
    for line in (m.group(1).splitlines() if m else []):
        if ":" in line and not line.lstrip().startswith("#"):
            k, v = line.split(":", 1)
            out[k.strip()] = v.split(" #")[0].strip().strip("`\"'")
    return out


def norm(v: str) -> str:
    return re.sub(r"\s+", " ", v.replace("`", "")).strip()


def numbers(v: str) -> list:
    return sorted(int(n) for n in re.findall(r"\d+", v or ""))


def secrets(text: str) -> list:
    return [f"line {i}: shaped like a secret" for i, l in enumerate(text.splitlines(), 1) if any(r.search(l) for r in SECRET_RES)]


def check_answer(path: Path, root: Path = ROOT) -> list:
    text = path.read_text(encoding="utf-8")
    got, exp = parse(text), expected(root)
    errs = secrets(text) + [f"missing field: {f}" for f in ANSWER_FIELDS if not got.get(f)]
    if got.get("name") and path.name != f"r-{got['name']}.md":
        errs.append(f"name {got['name']!r} does not match the file {path.name} (expected r-<name>.md)")
    missing = [k for k, v in exp.items() if v is None]
    if missing:
        errs.append(f"fact not extractable from the repository: {missing} (AGENTS.md sections Commands/Hard rules, STATE Pending)")
    for k in ("gate_command", "hard_rules"):
        if got.get(k) and exp[k] is not None and norm(got[k]) != norm(exp[k]):
            errs.append(f"{k}: answered {got[k]!r}, the repository says {exp[k]!r}")
    if got.get("open_pending") and exp["open_pending"] is not None and numbers(got["open_pending"]) != exp["open_pending"]:
        errs.append(f"open_pending: answered {numbers(got['open_pending'])}, the repository says {exp['open_pending']}")
    return errs


def check_verdict(path: Path) -> list:
    text = path.read_text(encoding="utf-8")
    got = parse(text)
    errs = secrets(text) + [f"missing field: {f}" for f in VERDICT_FIELDS if not got.get(f)]
    a, c = got.get("author"), got.get("checker")
    if a and c and path.name != f"v-{a}-by-{c}.md":
        errs.append(f"file {path.name} does not match author/checker (expected v-{a}-by-{c}.md)")
    if a and c and a == c:
        errs.append("the checker is the author")
    ah, ch = got.get("author_harness"), got.get("checker_harness")
    same = got.get("same_family", "").lower() in ("true", "yes", "sim")
    if ah and ch and ah == ch and not same:
        errs.append(f"checker and author use the same harness ({ah}); declare same_family: true, which proves context independence only")
    answer = path.parent / f"r-{a}.md" if a else None
    if answer and answer.exists() and ah and parse(answer.read_text(encoding="utf-8")).get("harness") != ah:
        errs.append(f"author_harness {ah!r} differs from the harness in {answer.name}")
    if got.get("verdict") and got["verdict"].upper() not in VERDICTS:
        errs.append(f"verdict {got['verdict']!r} not in {sorted(VERDICTS)}")
    return errs


def main(argv) -> int:
    if len(argv) < 2 or argv[0] not in ("answer", "verdict"):
        print(__doc__.strip().splitlines()[2] + "\n" + __doc__.strip().splitlines()[3])
        return 2
    failed = 0
    for a in argv[1:]:
        p = Path(a)
        errs = check_answer(p) if argv[0] == "answer" else check_verdict(p)
        print(f"{'PASS' if not errs else 'FAIL'}  {a}")
        for e in errs:
            print(f"      - {e}")
        failed += bool(errs)
    return failed


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
