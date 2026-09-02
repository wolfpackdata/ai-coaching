# CLAUDE.md — ai-coaching

## Canonical repository
**`wolfpackdata/ai-coaching`** — always target this `owner/repo` for issues, PRs,
and labels. Resolve it from git (`gh repo view --json nameWithOwner`), never from the
selected subfolder name.

## GitHub workflow
This repo follows the Wolfpack GitHub SOP (the `github-gitflow` and `create-github-issue`
skills + the [`wolfpackdata/wp-github-sop`](https://github.com/wolfpackdata/wp-github-sop)
repo) for commits, labels, and issue handling —
**with the lighter `main`-only branching profile**, because this is a business/content
repo, not a coding project:

- **`main` is the only permanent branch.** There is no `develop`.
- Work happens on a topic branch per **chunk of work** (a session's material, an asset
  batch, an app prototype). Merge it into `main` when Ry says to merge, or when the chunk
  is plainly finished — then start the next branch. No issue-per-branch requirement, no
  PR ceremony, no `fixed-on-develop` label.
- **Push `main` immediately after every merge.** The merge is not the end of a chunk —
  `git push origin main` is. This is spelled out because nothing else forces it: under the
  full SOP a push is only ever a side effect of opening a PR, so dropping the PR ceremony
  silently dropped the push with it. There is no cue to catch the miss either — a
  merged-and-deleted branch looks finished and the working tree reads clean, so unpushed
  student work sits on one disk until someone thinks to check. **A session that ends with
  `main` ahead of `origin/main` has not finished.**
- Commits still use **Conventional Commits with an area scope** (`docs(sessions): …`,
  `feat(tools): …`, `chore(assets): …`).
- **Issues stay open until Ry verifies them** — never use closing keywords.
- Coding elements that grow into real applications may graduate to their own repo; when
  that happens they follow the full SOP there.
- Risk-tiered changes — auth, data migration, security, release tooling, CI/rulesets, or
  the SOP and skills other agents obey — and every release PR take the **AI-review stage**
  (Codex as the AI Reviewer) before merge; see `docs/sop/10-ai-review.md` in that repo.

## Notion workspace
Work that touches my Notion team space follows the Wolfpack Notion SOP (the
`notion-create-project` / `-task` / `-product` / `-client` and `notion-link-task-github`
skills + the `wolfpackdata/wp-notion-team` repo's `docs/notion-sop/`). Nothing here
overrides it — the live Notion team space is authoritative for icons, templates, and schema.
Full SOP page (readable from any session, mobile included):
[Wolfpack Notion SOP](https://app.notion.com/p/39dc70e5c7b481078ab8e2f2de4603b8). If that
link doesn't resolve, warn Ry it's dead, then search the Notion teamspace for the
*Wolfpack Notion SOP* page to recover the current URL.

## The intake form lives in a separate private repo
**`wolfpackdata/ai-coaching-intake`** — private (GitHub Pro), cloned locally at `c:\wp\ai-coaching-intake`.
A static page on GitHub Pages at `intake.wolfstrategyllc.com`, plus the Apps Script relay that
writes responses into Notion. When the intake form comes up, **read that repo** — the code is
there, not here.

It is deliberately **not** in this repo: folding it in would put a public Pages endpoint next to
`students/`, the exact thing the anonymity rule exists to prevent. The repo is private, so its
source isn't exposed — **but the form it publishes is still public** (a private repo on Pro still
serves a public Pages site, which is what the intake form needs). Never move the form here. Never
let anything student-related go into the intake repo — everything it serves is world-readable.

Planning and rationale stay here: [planning/intake-form-plan.md](planning/intake-form-plan.md)
(the what and why) and [planning/intake-form-runbook.md](planning/intake-form-runbook.md) (the
how). Secrets — the Notion token, the responses — enter neither repo.

## What this repo is
The home of Ry's **AI coaching products** — a business product, not an application. It
holds the planning documents and the material for tutoring professionals, the image asset
library used in those sessions (kept here so more can be produced from it and so it gives
context to future work), and small coding elements: some tools that help Ry *run* the
tutoring, some built *for* students as teaching tools that go on to be useful business
tools for them. A social-media / brand-content area will be added later to build a
following around the product — not in active use yet.

## Students and anonymity
Per-student work lives in `students/<STUDENT-ID>/`, where a student ID is the first
initial of the student's last name plus a **3-digit global enrollment counter starting at
101** — the number counts every student ever enrolled, regardless of initial, so the third
student ever taken on is `#103` whatever their name (`M101`, `E102`, `M103`). IDs are
permanent and never reused.

### The anonymity rule
**A student's real name never appears in this repository** — not in a folder name, not in
a file name, not in file contents, not in a commit message. Students are referred to only
by their ID. The ID → name mapping lives outside the repo, in the **Wolfpack Clients**
database in Notion, and only there.

The student's real name is the client page's **`Account name`** (the title). Their student
ID goes **in the body of that page — not in a property.** Wolfpack Clients has no student
ID property, and one should not be added: a property would surface the ID next to the name
in every table view, board, and relation chip, which is exactly the pairing this scheme
keeps out of casual sight. Body text has to be opened deliberately.

Wolfpack Clients:
<https://app.notion.com/p/399c70e5c7b480a686e8c181abb0be07>

To resolve an ID → a person, open the client pages and read their bodies; the mapping is
never written back into this repo.

This holds even when a name comes up in conversation. If Ry or a tutor says a student's
name aloud in a session, **do not write it into a file** — keep using the ID. If a student
supplies material that carries their name inside it (a résumé, an email thread, a
screenshot), it cannot go into `work/` as-is: redact the name first, or say it should stay
out of the repo. The rule covers the inside of files, not just their titles. The intent is
that the name **disappears with the session** — nothing Claude writes should carry it, so
that once the conversation is over the ID is the only trace that persists.

**If a student is named who has no ID yet, stop before writing anything.** Do not invent a
filename, a folder, or file contents from the name. Ask Ry to assign an ID, and suggest one
from the scheme: the correct first initial of the student's last name, plus the next value
of the global counter (starting at 101) **if that value is knowable in this session**. In a
scoped session Claude can see only one student's folder — the guard blocks the rest — so the
next counter number usually **cannot** be computed here; in that case propose `<initial>?`
and ask Ry for the number rather than guessing it. Only `tools/new-student.py <last-initial>`
may actually create the folder — never hand-stamp one.

### Scoped sessions
Coaching sessions run **scoped to one student**: Claude Code is launched with its working
directory set to that student's folder (`.\tools\coach.ps1 <ID>`), so it inherits this file
and the product's context but can see only that one student. A `PreToolUse` hook
(`tools/scope-guard.py`) hard-blocks any reach into another student's folder.

- **Never work two students in one session.** That commingling is what this system exists
  to prevent.
- **The guard is authoritative.** If it refuses a call, the request was wrong — not the
  guard. Never work around it, never propose disabling or editing it, and never suggest
  reopening the session at the repo root to get past it. If something genuinely is needed
  from outside the student folder, say so and stop.
- **Never create a student folder by hand** — `python tools/new-student.py <last-initial>`
  stamps it from `students/_template`. A hand-made folder carries no guard, so a session
  opened in it has no protection at all.
- **Student work is never done in a cloud session.** Claude Code on the web clones the
  whole repo and runs from its root, where the guard does not load and every student is
  visible. Local sessions only.

### Working a student session
`profile.md` is goals/level/current focus; `sessions/` holds one note per session named
`YYYY-MM-DD.md`; `work/` holds artifacts built with or for the student.

At the end of a session, update `profile.md` — **Current focus** and **Next up** — and
write the session note. That is what the next session reads first. Commits touching a
student reference the **ID only** (`docs(students): session notes for M101`), on a
`session/<ID>-<date>` branch.

Full operating procedure for tutors: **Scoped Student Session How-To** in Notion, under the
AI Coaching for Professionals product page. Repo-side detail: [students/README.md](students/README.md).
