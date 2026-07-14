---
name: student-beginner-toolkit
description: Build a personalized "Beginner AI Toolkit" for an AI-coaching student — a Notion task page holding a sectioned to-do list that takes a total beginner from no Claude account to a working, memory-primed setup, ending in a custom first prompt written for that student's industry, confidentiality obligations, and AI level. Use whenever Ry asks for a beginner toolkit, starter kit, onboarding checklist, or "getting started" material for a student (by student ID, e.g. "make a beginner toolkit for M101"). Personalizes from the student's intake-form responses and Ry's background notes, asking Ry for anything missing rather than inventing it.
---

# Build a student's Beginner AI Toolkit

The toolkit a coaching student works through on their own, before or just after session
one. It takes someone who has never opened Claude and leaves them with a desktop app,
memory turned on, standing confidentiality rules saved to that memory, and a verified
setup.

It is not generic. Its centerpiece (Section 3) is a **prompt written for that one
student** — their industry, their duty of confidentiality, their AI level, their goals.
Everything else is scaffolding around getting that prompt safely pasted.

## Two outputs, one set of content

Draft the sections **once**, then render them twice. They must not drift apart.

| Output | What it's for |
|---|---|
| **A standalone HTML page** in `students/<ID>/work/` | **What the student receives** — one self-contained file, brand-styled like the intake form, that Ry attaches to an email and that opens in any browser. Built by `tools/make-toolkit-page.py`; see [references/page-build.md](references/page-build.md). |
| **A Wolfpack Task in Notion** | **The tutor's side** — where the toolkit is tracked, linked to the student's client page and project, and where a tutor can see how far they got. |

The page is the deliverable; the task is the record.

---

## Rule 1 — Anonymity (read before anything else)

The repo's anonymity rule (`CLAUDE.md`) governs this skill, and it has one wrinkle worth
stating plainly: **the task lives in Notion, where the ID → name mapping is *supposed* to
live.** Linking the task to the student's Wolfpack Clients page is correct and intended.
What is *not* allowed:

- **The task title uses the student ID only** — `M101 — Beginner AI Toolkit`. Never
  the student's name.
- **The task body never uses the student's real name.** Write every section in the second
  person ("you"), addressed to the student. A toolkit written this way needs no name
  anywhere, which is exactly why this rule costs nothing.
- **Never write a student's real name into any file in this repo** — including this
  skill's own files, a draft in `work/`, or a commit message. If Ry says the name aloud
  while briefing you, keep using the ID.

The name-free body has a second payoff: the toolkit is reusable material. It can be
lifted into `teaching_tools/` as a template with no redaction pass.

---

## Rule 2 — Never invent the confidentiality regime

The most valuable thing in the toolkit is the standing confidentiality rule the student
saves to memory. It is also the thing that does real damage if it's wrong — a lawyer told
the wrong rule, or a teacher never told that a student roster is FERPA-protected.

So: **derive the regime from what the student actually does, or ask Ry.** Never guess from
a job title alone, and never write a rule you're not confident is real. See
[references/confidentiality-profiles.md](references/confidentiality-profiles.md) for the
profiles and their anchors.

Every toolkit ships the confidentiality section — **even for a student with no regulated
data at all.** For them it becomes a data-hygiene rule (customer information, anything
under an NDA, their own competitive material). Nobody gets a toolkit without it.

---

## Step 1 — Resolve *or provision* the student

The invocation identifies the student. **There are two starting points, and the common one
is a person who isn't a student yet** — a fresh intake lead has an Intake Responses row but
no client page, no student folder, and no project. Handle whichever you're in:

**A — The student already exists.** The invocation names a student ID (`M101`). Resolve it to
their **Wolfpack Clients** page: fetch the Clients data source
(`collection://399c70e5-c7b4-8034-854f-000b2347b1b6`), open the client pages and read their
**bodies** — the student ID lives in the page body, never a property. Find their student
folder under `students/<ID>/` and their `AI Student: <name>` project. Proceed to Step 2.

**B — The student is new (only an intake row, or just a name).** Three things must exist
before a toolkit can be built and linked, and none of them may be created as a silent side
effect — **each needs Ry's go-ahead** (ask once, together, presenting the plan). In order:

1. **A Wolfpack Clients page** — real name as `Account name`, the **student ID written into
   the page body, never a property** (anonymity, Rule 1). Use the `notion-create-client`
   skill.
2. **A student folder** — run `python tools/new-student.py <last-initial>`. **Never hand-make
   it** (`students/README.md`): the counter is a 3-digit global sequence starting at 101, and
   only the script stamps a folder that carries the scope guard. Record the resulting ID
   against the client page's body.
3. **A project** — the per-student `AI Student: <name>` project (they all share `Project
   Type: AI Student`, no priority, no repo, product = AI Coaching for Professionals). Use
   `notion-create-project`, linked to the new client.

If Ry declines any of the three, stop — a toolkit task can't carry its required Project and
Client links without them, and the anonymity scheme depends on the client page existing to
hold the name.

---

## Step 2 — Gather the personalization inputs

Six inputs decide what the toolkit says. Each one changes the output — if it didn't,
it wouldn't be on this list.

| Input | What it changes |
|---|---|
| **Industry + what they do day to day** | The confidentiality profile, and every worked example in the prompt |
| **Duty of confidentiality** (client data? regulated data? NDA?) | Section 3's standing rules — the load-bearing part |
| **AI level** (tier 0–4) | How much Section 1 explains, and how basic the prompt's questions stay |
| **Their computer** (Windows / Mac / Chromebook / tablet) | Section 1's downloads — a Chromebook student gets no desktop app |
| **Workplace AI policy** (free / approved-tools-only / blocked) | Whether the toolkit is framed around work at all, or leads with personal use |
| **What they want out of it**, work *and* personal | Section 5's first-week habits, and the goals written into the prompt |

Look for them in this order, and stop as soon as you have them:

1. **What Ry said when invoking the skill.** He often gives the background inline.
2. **The student's intake-form responses** — the **AI Coaching Intake Responses** database in Notion
   (`e60fbbb3-0ec8-497c-a4a8-01b2c35cf065`), on the AI Coaching for Professionals product
   page. It answers most of this directly: industry (Q8), day-to-day role (Q10), AI tools
   used (Q12), most-advanced-thing-done (Q14 — **this is the tier**), self-rated
   confidence (Q15), code/data comfort (Q16), workplace AI freedom (Q17), **regulated
   data (Q18 — the confidentiality signal)**, machine (Q19), desired wins (Q20), and their
   one open-ended answer (Q21). The intake spec, including how the tiers and role tracks
   are derived, is [planning/intake-form-plan.md](../../../planning/intake-form-plan.md) §4.
3. **The student's own material in the repo** — `students/<ID>/profile.md` and their
   session notes, if you're in a scoped session or Ry points you at them.

**If anything is still missing, ask Ry — once, with every gap in a single question.** Lead
with a best guess where you have one. The three worth asking about even when the intake
covers them thinly: **industry, AI-knowledge level, and duty of confidentiality.** Ry may
answer by pointing you at the intake row; take the pointer and read it.

Never fabricate a tier, an industry, or a confidentiality rule to avoid asking.

---

## Step 3 — Write the toolkit body

Build the sections from
[references/toolkit-template.md](references/toolkit-template.md). The template carries the
fixed scaffolding and marks the parts that must be personalized. Read it before writing.

The sections, and what each is for:

0. **Your student ID.** A header and a short blurb: this is the ID that stands in for their
   name on anything sent to or built with them, and why. **Never tells them to teach the ID
   to their own Claude** — see the template's build note; that would defeat the whole point.
1. **Start here — you have nothing yet.** Assumes no account, nothing downloaded. Account,
   plan, desktop app, mobile app, memory turned on.
2. **Before you paste the prompt.** The setup that makes Section 3 actually work. The
   critical one: **a regular new chat, NOT inside a Project** — memory written inside a
   Project stays in that Project, and these rules have to follow the student everywhere.
   Also: read your employer's/school's AI policy *first*, because it overrides us.
3. **The prompt.** Copy-paste, in a code block. The personalized piece. Rules below.
4. **Check that it worked.** *After* Claude's interview finishes — say so, or they'll break
   off mid-interview to do it. Brand-new chat → *"What do you know about me?"* If the
   confidentiality rules don't come back, it didn't save.

Then a two-sentence **sendoff**, and the page ends. **There is no Section 5.** The student
has just finished something; tell them so. Don't hand them a list of habits while the win
is still warm — those belong in a session with a tutor who can actually help.

### Writing Section 3 — the prompt

Four blocks, always in this order. The whole thing is addressed **from the student to
Claude**, in their voice, and it is written for a beginner — plain English, no jargon.

1. **Non-negotiable confidentiality rules.** Standing rules for every future conversation.
   Built from the student's profile in
   [references/confidentiality-profiles.md](references/confidentiality-profiles.md). Two
   lines are mandatory in every version, because they are what makes the rest work:
   - **"If I slip, stop me."** — if the student ever pastes in something that looks like
     real protected material, Claude must not analyze it; it says so plainly and helps
     restate it as an anonymized hypothetical. This is the highest-value line in the whole
     toolkit: it turns Claude from a passive recipient into a second check.
   - **"Help me abstract."** — strip the names, change the identifying details, reduce it
     to the underlying question. *The problem is what they need help with; the identity of
     the parties never is.* This is the habit the toolkit exists to install.
   - Also always: **the employer's / school's AI policy overrides anything Claude says.**
2. **Who I am.** Role, industry, AI level ("I'm new to AI — assume I don't know the
   jargon"), what they want out of it, and the personal-life half if they have one. Leave
   **bracketed placeholders** — `[Fill in: how big your team is]` — for anything only the
   student can answer. **The student does not fill these in.** They paste the prompt
   unedited; Claude draws the answers out through its Section-4 questions. Word each bracket
   as a plain question Claude can ask back, not a worksheet blank.
3. **How I'd like you to work with me.** Be direct; don't flatter; ask when context is
   missing rather than guessing; keep it short unless asked to go deep.
4. **Now ask me about myself.** Claude interviews the student — **one question at a time,
   conversational, high-level.** Suggest five or so starter questions drawn from their
   actual life (workload, biggest time-sink, where they want to end up, personal goals,
   how they like things explained), **and one line telling Claude to also ask about
   anything left in [square brackets] above** — that line is what makes the paste-as-is flow
   deliver on the key note's promise. For a beginner: **intuitive questions only, nothing
   granular.** Say so in the prompt — "don't interrogate me."

The **key note** directly under the code block (a coral `.note--key`) carries fixed copy,
changed 2026-07-14: *"Read the prompt but do not change it. Claude will ask you followup
questions to fill-in the blanks or address missing info denoted by square brackets in the
prompt."* Don't reword it, and don't reintroduce the old "fill in the blanks yourself"
framing — the whole point is that the least-confident person at the least-confident moment
is not asked to edit a prompt.

**Order matters and is not negotiable: confidentiality before memory.** Memory makes a
confidentiality slip *worse*, not better — a one-time paste becomes persistent and can
resurface in a later chat. The redaction habit gets taught before the student is told how
to make things stick.

---

## Step 4 — Render the student's page

The file Ry actually sends. Full instructions and the class vocabulary:
[references/page-build.md](references/page-build.md). In short:

1. Write the sections as an HTML **fragment** at
   `students/<ID>/work/beginner-toolkit.body.html`, using only the documented classes.
2. Run `python tools/make-toolkit-page.py --id <ID> --body <that file>`. It wraps the
   fragment in the brand shell and inlines the stylesheet, both fonts, and the banner as
   data URIs, so the single file survives being emailed.
3. **Open the result in a browser and look at it.** It is going to a client.

The fragment is the editable source — Ry edits it and re-runs the script. The generated
HTML is never hand-edited.

Don't try to write the finished HTML yourself. It carries ~400KB of base64; that is the
script's job, and the script also refuses to render a fragment with an unfilled
placeholder, a leaked build note, or an external reference.

---

## Step 5 — Create the Notion task

Use the **`notion-create-task`** skill — don't hand-roll the create. It carries the
template, the icon, and the required-relation rules. What this toolkit fixes:

| Property | Value |
|---|---|
| `Task name` | `<STUDENT-ID> — Beginner AI Toolkit` (ID only — Rule 1) |
| `Wolfpack Clients` | The student's client page, from Step 1 |
| `Wolfpack Projects` | The student's own project — they exist as **`AI Student: <name>`** in Wolfpack Projects. Find it via the client relation. If the student has no project yet, **ask Ry** — never create one as a side effect. |
| `Wolfpack Products` | **AI Coaching for Professionals** (`375c70e5-c7b4-8089-a4e2-ef48aa90371e`) by default; **AI Coaching for Coders** (`375c70e5-c7b4-8016-9cb5-fd4b6d378bd0`) if the student is on the Builder track (they code regularly). |
| `Task type` | `Client Interaction` + `Documentation` |
| `Status` | Leave the template's **Not started** — this is work *for the student*, not work Claude is doing. Don't drive it to `AI Done`. |
| `Priority`, `Due date`, `Assignee` | Leave empty unless Ry states them. |

The task template and custom `content` can't be passed in the same call: create with
`template_id` + properties, then add the sections with a follow-up `notion-update-page`
(`insert_content`).

**Section 0 is a heading plus a short paragraph** — nothing to tick.
**Sections 1, 2, and 4 are Notion to-do checkboxes** — the student ticks them off.
**Section 3's prompt is a code block**, so it copies cleanly with one click and no smart
quotes. It closes with the fixed key-note line ("Read the prompt but do not change it…") as
a Notion callout (`> 💡 …`), and the page ends on the sendoff.

> ⚠️ **Notion auto-labels a fenced code block's language** — it guessed `javascript` for the
> prompt on the first real run (`Y101`). It's **cosmetic**: the student copies the text
> regardless, and it doesn't touch the HTML page, which is the actual deliverable. There's no
> reliable way to force "plain" through the markdown fence, so don't fight it — just know the
> Notion mirror may show a stray language tag. If it bothers you, clear it by hand in Notion
> (the `•••` on the block → language → Plain Text).

---

## Step 6 — Hand it back

Report **the path to the HTML page** (the thing Ry sends) and **the task URL** (the record).
**Print Section 3's prompt into the chat as well** — that's the part Ry will want to read
and edit before the student ever sees it. Say in one line which confidentiality profile you
used and which inputs, if any, you had to guess at.

Commits touching a student go on a `session/<ID>-<date>` branch and reference the **ID
only** (`docs(students): beginner toolkit for M101`).
