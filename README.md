# AI Coaching

Wolfpack's AI coaching product line — tutoring professionals in the practical use of AI,
the material used to run those sessions, and the small tools built along the way.

This is a **business product repo**, not an application repo. Most of what lives here is
planning, curriculum, and assets; code is a supporting cast member.

## Layout

| Directory | What goes in it |
|---|---|
| `planning/` | Product and business planning documents — offerings, pricing, positioning, roadmap. |
| `sessions/` | Reusable tutoring material: session plans, curriculum, handouts, exercises. Not student-specific. |
| `students/` | One folder per student, named by **student ID**. Everything specific to a given student lives here. See [students/README.md](students/README.md). |
| `assets/images/` | The image library used in tutoring material. Kept in-repo so more can be produced from it and so it stays available as context. |
| `tools/` | Small coding elements. Two kinds: tools that help *run* the tutoring, and teaching tools built *for* students that become useful business tools for them. |
| `outreach/` | Prospect- and student-facing communications: reusable email templates and the like. |
| `social/` | Brand and social-media content. Placeholder for now — not in active use. |

A coding element that outgrows `tools/` graduates to its own repository.

## Students

Students are identified **only** by a student ID — a last initial plus a global
enrollment number, e.g. `M101`. No student's real name appears anywhere in this
repo; the ID → name mapping lives in the Wolfpack Clients database in Notion.

```powershell
python tools/new-student.py Miller   # create the next student folder
.\tools\coach.ps1 M101               # open a session scoped to that student
```

A scoped session can see the student it's scoped to and the shared product context — and
is hard-blocked from every other student's folder. See
[students/README.md](students/README.md).

## Working in this repo

`main` is the only permanent branch. Work happens on a topic branch per chunk of work and
merges into `main` when the chunk is done. See [CLAUDE.md](CLAUDE.md) for the full
convention.
