# CLAUDE.md — ai-coaching

## Canonical repository
**`wolfpackdata/ai-coaching`** — always target this `owner/repo` for issues, PRs,
and labels. Resolve it from git (`gh repo view --json nameWithOwner`), never from the
selected subfolder name.

## GitHub workflow
This repo follows the Wolfpack GitHub SOP (the `github-gitflow` and `create-github-issue`
skills + the `wolfpackdata/wp-github-sop` repo) for commits, labels, and issue handling —
**with the lighter `main`-only branching profile**, because this is a business/content
repo, not a coding project:

- **`main` is the only permanent branch.** There is no `develop`.
- Work happens on a topic branch per **chunk of work** (a session's material, an asset
  batch, an app prototype). Merge it into `main` when Ry says to merge, or when the chunk
  is plainly finished — then start the next branch. No issue-per-branch requirement, no
  PR ceremony, no `fixed-on-develop` label.
- Commits still use **Conventional Commits with an area scope** (`docs(sessions): …`,
  `feat(tools): …`, `chore(assets): …`).
- **Issues stay open until Ry verifies them** — never use closing keywords.
- Coding elements that grow into real applications may graduate to their own repo; when
  that happens they follow the full SOP there.

## Notion workspace
Work that touches my Notion team space follows the Wolfpack Notion SOP (the
`notion-create-project` / `-task` / `-product` / `-client` and `notion-link-task-github`
skills + the `wolfpackdata/wp-notion-team` repo's `docs/notion-sop/`). Nothing here
overrides it — the live Notion team space is authoritative for icons, templates, and schema.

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
initial of the student's last name plus a 6-digit global enrollment counter — `M000001`.

**A student's real name never appears in this repository** — not in a folder name, not in
a file name, not in file contents, not in a commit message. Students are referred to only
by their ID. The ID → name mapping lives outside the repo, in the **Wolfpack Clients**
database in Notion, and only there.

Coaching sessions are run **scoped to one student**: Claude Code is launched with its
working directory set to that student's folder (`.\tools\coach.ps1 <ID>`), so it inherits
this file and the product's context but can see only that one student. A `PreToolUse` hook
(`tools/scope-guard.py`) hard-blocks any reach into another student's folder. Never work
two students in one session, and never defeat the guard. See
[students/README.md](students/README.md).
