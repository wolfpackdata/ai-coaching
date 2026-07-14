# CLAUDE.md — students/

This directory holds one folder per student, named by **student ID**. It is the
private, per-student side of the AI coaching product.

## The anonymity rule (non-negotiable)

**A student's real name never appears anywhere in this repository** — not in a
folder name, not in a file name, not in file contents, not in a commit message.
Students are referred to *only* by their student ID.

The ID → real name mapping lives **outside this repo**, in the Wolfpack Clients
database in Notion. If you need to know who a student ID belongs to, look it up
there; never write the answer back into a file here.

In Notion, the real name is the client page's `Account name` and the **student ID
is in the body of the page, not a property** — deliberately, so the two never sit
side by side in a table view. Wolfpack Clients:
<https://app.notion.com/p/399c70e5c7b480a686e8c181abb0be07>

If a student hands over material that carries their name inside it (a résumé, an
email thread, a screenshot), either redact it before it lands in `work/`, or keep
it out of the repo entirely.

## Student ID format

`<Last-initial><6-digit number>` — e.g. `M000001`.

- The letter is the **first initial of the student's last name**, uppercase.
- The number is a **single global enrollment counter**, zero-padded to 6 digits.
  It counts *all* students in order of signup, regardless of initial. So the
  third student ever enrolled is `#000003` whatever their last name is.
- IDs are permanent and are never reused, even if a student leaves.

Do not hand-create a student folder. Run `python tools/new-student.py <initial>`
from the repo root — it computes the next number and copies the template.

## One student per session

Work with a student is done in a **scoped session**: Claude is launched with its
working directory set to that one student's folder, and a `PreToolUse` hook
(`tools/scope-guard.py`) hard-blocks any attempt to touch a different student's
folder. Two students' work must never appear in the same session.

See [students/README.md](README.md) for how to start one.
