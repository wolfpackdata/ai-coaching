#!/usr/bin/env python3
"""Create a new student folder from the template.

Usage (from the repo root):

    python tools/new-student.py M
    python tools/new-student.py Miller     # last name also works; the initial is taken

Student IDs are <last-initial><3-digit global counter> — e.g. M101. The counter
is a single enrollment sequence across all students that starts at 101, so the next
ID is always one past the highest number in use, whatever letter it carries.

The student's real name is never passed to this script and never written to disk.
Record the ID against the student in the Wolfpack Clients database in Notion.
"""

import datetime as dt
import re
import shutil
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
STUDENTS = REPO / "students"
TEMPLATE = STUDENTS / "_template"
ID_RE = re.compile(r"^([A-Z])(\d{3})$")
FIRST_NUMBER = 101


def next_number() -> int:
    """One past the highest number in use — never reuses a retired ID."""
    used = [
        int(m.group(2))
        for d in STUDENTS.iterdir()
        if d.is_dir() and (m := ID_RE.match(d.name))
    ]
    return max(used, default=FIRST_NUMBER - 1) + 1


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2

    raw = sys.argv[1].strip()
    if not raw or not raw[0].isalpha():
        print(f"error: '{raw}' does not start with a letter", file=sys.stderr)
        return 2
    initial = raw[0].upper()

    if not TEMPLATE.is_dir():
        print(f"error: template missing at {TEMPLATE}", file=sys.stderr)
        return 1

    number = next_number()
    if number > 999:
        print("error: the 3-digit counter is exhausted (999)", file=sys.stderr)
        return 1

    student_id = f"{initial}{number:03d}"
    dest = STUDENTS / student_id
    if dest.exists():
        print(f"error: {dest} already exists", file=sys.stderr)
        return 1

    shutil.copytree(TEMPLATE, dest)

    # The scope guard is wired in with absolute paths, deliberately. Claude Code
    # discourages relative hook commands, and $CLAUDE_PROJECT_DIR is not clearly
    # defined when the working directory is a subfolder — so nothing about the
    # guard's boundary is left for it to infer. sys.executable is whichever Python
    # is running this script, which is by definition one that exists on this box.
    fills = {
        "__STUDENT_ID__": student_id,
        "__ENROLLED_DATE__": dt.date.today().isoformat(),
        "__PYTHON__": Path(sys.executable).as_posix(),
        "__GUARD__": (REPO / "tools" / "scope-guard.py").as_posix(),
        "__STUDENT_DIR__": dest.as_posix(),
    }

    for path in dest.rglob("*"):
        if path.is_file() and path.suffix in {".md", ".json"}:
            text = path.read_text(encoding="utf-8")
            swapped = text
            for token, value in fills.items():
                swapped = swapped.replace(token, value)
            if swapped != text:
                path.write_text(swapped, encoding="utf-8")

    print(f"Created students/{student_id}")
    print()
    print("Next:")
    print(f"  1. Add the student to Wolfpack Clients in Notion — real name as the")
    print(f"     Account name, and write {student_id} into the PAGE BODY.")
    print(f"     Not a property: a Student ID property would print the ID beside the")
    print(f"     real name in every table view, which is the pairing we keep out of sight.")
    print(f"  2. Start a scoped session:  .\\tools\\coach.ps1 {student_id}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
