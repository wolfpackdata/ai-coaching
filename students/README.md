# students/

One folder per student, named by student ID. This is where all per-student
coaching work lives.

## Student IDs

`<Last-initial><6-digit number>` — e.g. `M000001`.

The letter is the first initial of the student's **last name**. The number is a
**single global enrollment counter** across all students, so it reads as "the Nth
student I ever took on," regardless of initial:

| Enrolled | Last name | ID |
|---|---|---|
| 1st | Miller | `M000001` |
| 2nd | Ellis | `E000002` |
| 3rd | Marsh | `M000003` |

IDs are permanent and never reused.

## The one rule

**No student's real name appears anywhere in this repo** — not in a folder name,
not in a file name, not in file contents, not in a commit message.

The ID → name mapping lives in the **Wolfpack Clients database in Notion**, and
only there. That keeps this repository fully anonymized: it can be shared, opened,
or handed to a collaborator without exposing a single client.

On the Notion side, the student's real name is the client page's `Account name`
(its title), and the **student ID lives in the body of that page — not in a
property.** There is deliberately no student-ID property: a property would print
the ID beside the name in every table view, board, and relation chip. Keeping it
in the body means someone has to open the page on purpose to connect the two.

Wolfpack Clients: <https://app.notion.com/p/399c70e5c7b480a686e8c181abb0be07>

## Adding a student

From the repo root:

```powershell
python tools/new-student.py Miller     # or just: python tools/new-student.py M
```

It works out the next ID, copies `_template/` into place, and stamps the ID into
the new folder's files. Then add the student to Wolfpack Clients in Notion — real
name as the `Account name`, and the new **student ID written into the page body**.
Don't create the folder by hand — the template carries the scope guard, and a
hand-made folder won't have it.

## Running a scoped session

When you're live with a student:

```powershell
.\tools\coach.ps1 M000001
```

That launches Claude Code **with its working directory set to that student's
folder**, which is what does the scoping. Two things follow from it:

**It still knows where it is.** Claude Code reads `CLAUDE.md` from the working
directory *and every parent directory*, so the session picks up
`students/M000001/CLAUDE.md`, `students/CLAUDE.md`, and the repo-root `CLAUDE.md`.
It knows it's inside the AI coaching product and follows its conventions — it just
can't see the other students.

**It can't cross into another student.** The working directory alone is only a
speed bump — Claude Code will still *ask* to read outside it, and some shell reads
don't even prompt. So each student folder ships a `PreToolUse` hook
(`tools/scope-guard.py`, wired up in `students/<ID>/.claude/settings.json`) that
hard-blocks any tool call reaching into a different student's folder. It fails
closed, and it covers the shell as well as the file tools. Cross-student
commingling isn't a matter of anyone remembering to be careful.

Everything *outside* `students/` — `planning/`, `assets/`, `tools/` — is left
reachable-with-a-prompt, so you can pull in a lesson plan or an asset mid-session
if you want to. Only cross-student access is refused outright.

## What's in a student folder

```
students/M000001/
  CLAUDE.md      how a session for this student behaves
  profile.md     goals, level, current focus — read first, updated last
  sessions/      one file per session, YYYY-MM-DD.md
  work/          artifacts built with or for this student
  .claude/       the scope guard for this folder
```

## Note on cloud sessions

This scoping is **local only**. Claude Code on the web clones the *whole* repo and
runs from its root, so a subfolder guard never loads there. Don't run student
sessions in the cloud. If you ever need to, the student's material has to move to
its own repository first.
