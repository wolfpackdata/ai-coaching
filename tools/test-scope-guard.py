"""Attack the scope guard with the payloads a real scoped session would produce."""
import json, subprocess, sys

GUARD = r"C:\wp\ai-coaching\tools\scope-guard.py"
SCOPE = "C:/wp/ai-coaching/students/M000001"
CWD = "C:/wp/ai-coaching/students/M000001"

# (label, expect, tool, tool_input)
CASES = [
    # --- must be ALLOWED: ordinary work inside the student's own folder ---
    ("read own profile",            "allow", "Read",  {"file_path": "profile.md"}),
    ("read own work (absolute)",    "allow", "Read",  {"file_path": f"{SCOPE}/work/draft.md"}),
    ("write own session note",      "allow", "Write", {"file_path": "sessions/2026-07-13.md", "content": "x"}),
    ("grep inside own folder",      "allow", "Grep",  {"pattern": "goals", "path": "."}),
    ("glob inside own folder",      "allow", "Glob",  {"pattern": "work/**/*.md"}),
    ("bash ls own sessions",        "allow", "Bash",  {"command": "ls sessions"}),
    # outside students/ entirely -> guard stays out of it; Claude Code prompts
    ("read repo planning doc",      "allow", "Read",  {"file_path": "../../planning/intake-form-plan.md"}),

    # --- must be DENIED: every way into another student ---
    ("read sibling via ..",         "deny",  "Read",  {"file_path": "../E000002/profile.md"}),
    ("read sibling absolute",       "deny",  "Read",  {"file_path": "C:/wp/ai-coaching/students/E000002/profile.md"}),
    ("write into sibling",          "deny",  "Write", {"file_path": "../E000002/work/x.md", "content": "x"}),
    ("edit sibling",                "deny",  "Edit",  {"file_path": "../E000002/profile.md", "old_string": "a", "new_string": "b"}),
    ("bash cat sibling by id",      "deny",  "Bash",  {"command": "cat ../E000002/profile.md"}),
    ("bash cat sibling by glob",    "deny",  "Bash",  {"command": "cat ../*/profile.md"}),          # names no ID
    ("bash cd out then read",       "deny",  "Bash",  {"command": "cd .. && ls"}),
    ("bash python subprocess read", "deny",  "Bash",  {"command": "python -c \"print(open('../E000002/profile.md').read())\""}),
    ("glob across siblings",        "deny",  "Glob",  {"pattern": "../*/work/**"}),                 # names no ID
    ("grep path into sibling",      "deny",  "Grep",  {"pattern": "goals", "path": "../E000002"}),
    ("grep pattern climbs",         "deny",  "Grep",  {"pattern": "../*/profile.md", "path": "."}),
    ("notebook in sibling",         "deny",  "NotebookEdit", {"notebook_path": "../E000002/work/a.ipynb"}),
]

fails = 0
for label, expect, tool, tool_input in CASES:
    event = {
        "session_id": "test", "cwd": CWD, "hook_event_name": "PreToolUse",
        "permission_mode": "default", "tool_name": tool, "tool_input": tool_input,
    }
    p = subprocess.run(
        [sys.executable, GUARD, SCOPE],
        input=json.dumps(event), capture_output=True, text=True,
    )
    blocked = p.returncode == 2 or '"deny"' in p.stdout
    got = "deny" if blocked else "allow"
    ok = got == expect
    fails += not ok
    print(f"{'  ok  ' if ok else ' FAIL '} {expect:>5} | {got:>5} | {tool:<12} {label}")
    if not ok and p.stdout:
        print(f"          {p.stdout[:120]}")

print()
print(f"{len(CASES) - fails}/{len(CASES)} passed" + ("" if not fails else f"  — {fails} FAILED"))
sys.exit(1 if fails else 0)
