#!/usr/bin/env python3
"""PreToolUse hook: keep a scoped student session inside its own student folder.

Wired up by students/<ID>/.claude/settings.json, which every student folder gets
from the template. It runs before every file-touching tool call in a session whose
working directory is a student folder, and blocks the call if it reaches across
into a *different* student's folder.

    Usage: scope-guard.py <scope-root>        # hook event arrives as JSON on stdin

The scope root (the student folder this session is allowed to touch) is passed in
explicitly rather than derived. Claude Code's $CLAUDE_PROJECT_DIR is not clearly
defined when the working directory is a subfolder of a repo, and a guard that
guesses its own boundary is not a guard.

The rule it enforces, and the only one:

    In a session scoped to students/<ID>, nothing under students/ may be touched
    except students/<ID> itself.

Everything outside students/ (planning/, assets/, tools/, the repo README) is left
alone — Claude Code already prompts for those because they sit outside the working
directory, and that prompt is Ry's to answer. Cross-student access is the thing
that must never be a judgement call, so it is the thing this refuses outright.

Two deliberate design choices:

* It fails CLOSED. Any unexpected error exits 2, which blocks the call. A broken
  guard makes the session useless, which is loud; a guard that waves calls through
  on error is silent, and silence is how students' work gets commingled.
* It is coarse about the shell. There is no reliable way to parse every path out
  of an arbitrary Bash line, so any command that climbs with `..` is refused, even
  the innocent ones. The false positives are cheap; a leak is not.
"""

import json
import os
import re
import sys
from pathlib import Path

ID_RE = re.compile(r"^[A-Z]\d{6}$")
ANY_ID_RE = re.compile(r"\b[A-Z]\d{6}\b")

# Where each tool keeps the thing it is about to touch. Anything not listed here
# takes no path and is none of this guard's business.
PATH_KEYS = ("file_path", "path", "notebook_path")


def deny(reason: str) -> None:
    """Refuse the tool call, and tell Claude why."""
    json.dump(
        {
            "hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": "deny",
                "permissionDecisionReason": reason,
            }
        },
        sys.stdout,
    )
    sys.exit(0)


def real(path: Path) -> Path:
    return Path(os.path.realpath(path))


def reaches_other_student(target: Path, scope: Path) -> str | None:
    """The student ID `target` reaches into, if it is not the scoped one."""
    students_root = scope.parent
    try:
        rel = real(target).relative_to(real(students_root))
    except (ValueError, OSError):
        return None  # not under students/ at all — not our business
    top = rel.parts[0] if rel.parts else ""
    if ID_RE.match(top) and top != scope.name:
        return top
    return None


def check(event: dict, scope: Path) -> None:
    tool = event.get("tool_name", "")
    args = event.get("tool_input") or {}
    cwd = Path(event.get("cwd") or os.getcwd())
    active = scope.name

    def foreign_ids(text: str):
        return [i for i in ANY_ID_RE.findall(text) if i != active]

    # Bash gets the blunt treatment. Its whole command line is one string, and
    # picking the paths out of it reliably is not a thing anyone can do — quoting,
    # variables, compound commands, and any subprocess that opens a file itself
    # (python -c "open(...)") all defeat parsing. So: no climbing, and no naming
    # another student, whatever the surrounding syntax.
    if tool == "Bash":
        command = str(args.get("command", ""))
        for other in foreign_ids(command):
            deny(
                f"This session is scoped to student {active}; the command names "
                f"{other}. Cross-student access is not permitted."
            )
        if ".." in re.split(r"[\s/\\'\"]+", command):
            deny(
                f"This session is scoped to student {active}. Shell commands may "
                f"not climb out of the student folder with '..'. Work within it, "
                f"or ask Ry to run the command himself."
            )
        return

    # Glob and Grep can name their target in `pattern` while leaving `path` unset,
    # and a pattern can climb or fan across siblings without naming anyone.
    pattern = str(args.get("pattern", ""))
    if pattern:
        for other in foreign_ids(pattern):
            deny(
                f"This session is scoped to student {active}; the {tool} pattern "
                f"names {other}. Cross-student access is not permitted."
            )
        if ".." in re.split(r"[/\\]+", pattern):
            deny(
                f"This session is scoped to student {active}. The {tool} pattern "
                f"'{pattern}' searches outside the student folder."
            )

    for key in PATH_KEYS:
        raw = args.get(key)
        if not raw:
            continue
        target = Path(str(raw))
        if not target.is_absolute():
            target = cwd / target
        other = reaches_other_student(target, scope)
        if other:
            deny(
                f"This session is scoped to student {active}. {tool} tried to "
                f"reach student {other} ({raw}). Cross-student access is not "
                f"permitted."
            )


def main() -> None:
    if len(sys.argv) != 2:
        print("scope-guard: expected a scope root argument", file=sys.stderr)
        sys.exit(2)  # fail closed

    scope = Path(sys.argv[1])
    if not ID_RE.match(scope.name):
        print(f"scope-guard: '{scope}' is not a student folder", file=sys.stderr)
        sys.exit(2)  # fail closed

    try:
        event = json.load(sys.stdin)
        check(event, scope)
    except SystemExit:
        raise
    except Exception as exc:  # noqa: BLE001 — any failure at all must fail closed
        print(f"scope-guard failed, blocking to be safe: {exc}", file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
