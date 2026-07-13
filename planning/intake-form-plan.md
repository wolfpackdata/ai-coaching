# Intake Form — Planning Document

**Status:** Draft for Ry's approval. No form built yet.
**Date:** 2026-07-13
**Feeds:** the first-wave friends + family coaching email ("Once you book, I'll send a quick
intake so I can tailor the session to you").

---

## 1. What this form is for

The email makes three promises that this form has to pay off:

1. **"I'll send a quick intake so I can tailor the session to you."** → The form must give Ry
   enough to walk into session one already knowing what to teach.
2. **"I'll immediately start sending a few videos + download links."** → The form must *route*
   each person to the right starter material without Ry hand-picking it every time.
3. **"I'm using these early sessions to gather feedback... before opening it up to the public."**
   → The form is also the first dataset about who this product actually serves.

So the intake is not a questionnaire — it's a **router**. Every question has to change what Ry
does next, or it gets cut.

### The four decisions it must make

| Decision | Driven by |
|---|---|
| **What ability tier is this person?** (so session one isn't too basic or over their head) | AI usage frequency + most-advanced-thing-done |
| **What role track are they on?** (builder vs. manager vs. operator) | Role, coding/data comfort |
| **What can they actually *use*?** (corporate AI policy, data sensitivity, their machine) | Constraints section |
| **What do we work on in session one?** | Time-sink baseline, desired win, open-ended answer |

---

## 2. Design constraints (from Ry)

- **Under 5 minutes, ideally 3.** Budget below.
- **Multiple choice wherever possible**, short text otherwise.
- **Minimal personal info:** first name, last name, email. Phone optional. Nothing else.
- **Industry is required.** Role (coder vs. project manager vs. …) is required.
- **Exactly one open-ended question, at the end** — specific AI tools they're curious about, or
  a project they want to point AI at.

### Time budget

| Section | Fields | Est. time |
|---|---|---|
| A. Who you are | 4 | ~30s |
| B. Your work | 5 | ~45s |
| C. Your AI today | 5 | ~60s |
| D. Constraints | 3 | ~25s |
| E. What you want | 2 | ~40s |
| **Total** | **19** | **~3:20** |

Sixteen of the nineteen fields are a single click. Only name, email, company, job title, and the
final open box require typing — and the open box is optional. Three minutes is realistic.

---

## 3. Question-by-question spec

Required unless marked optional. `→` notes explain why the question earns its place.

### Section A — Who you are

Intro copy: *"Two minutes, mostly clicks. This lets me tailor your first session instead of
spending it on discovery."*

1. **First name** — short text.
2. **Last name** — short text.
3. **Email** — short text (email validation).
4. **Phone** — short text, **optional**. Label it *"Optional — only if you'd rather I text you
   about scheduling."* Give the field a reason to exist or people wonder why it's there.

### Section B — Your work

5. **Company or organization** — short text. *"Self-employed" or "none" is a fine answer.*
6. **What industry are you in?** — single select:
   Software / Tech · Finance, Banking, or Insurance · Healthcare or Medical · Legal ·
   Real Estate · Construction, Trades, or Manufacturing · Marketing, Advertising, or Media ·
   Education · Retail or E-commerce · Professional Services / Consulting ·
   Nonprofit or Government · Other (short text)
7. **What's your job title?** — short text.
   → Free text on purpose. Titles are too messy to enumerate, and the *exact words* someone uses
   for their own job are useful raw material for session framing.
8. **Which best describes what you actually do day to day?** — single select. This is the
   coder-vs-PM axis:
   - I write code or build software (engineer, developer, data)
   - I manage projects, programs, or people
   - I run the business (owner, founder, executive)
   - I sell, market, or work directly with clients
   - I do operations, admin, finance, or HR
   - I do design or creative work
   - I do research or analysis
   - Other (short text)
   → Job title and this question are *not* redundant. "Director" tells Ry nothing; this tells him
   what the person touches all day.
9. **Roughly how many hours a week go to repetitive work you'd hand off if you could?** —
   single select: Under 2 · 2–5 · 5–10 · 10+ · Honestly, most of my week
   → This is the **ROI baseline**. The email promises to "multiply your output" and "reduce the
   tedious stuff." Asking this *now* is what makes it possible to say later, "you were at 8
   hours a week, where are you now?" — which is the backbone of both a testimonial and the
   anonymized case study the email floats.

### Section C — Your AI today

This section is the heart of the form. Self-rating alone is unreliable — beginners overestimate,
capable people undersell. So ability is measured **behaviorally** (what have you actually done),
with the self-rating kept as a *second, separate* signal.

10. **Which AI tools have you actually used?** — multi-select checkboxes:
    ChatGPT · Claude · Gemini · Microsoft Copilot · GitHub Copilot, Cursor, or another AI coding
    tool · Perplexity · Image tools (Midjourney, DALL·E, etc.) · NotebookLM · AI built into an app
    I already use (Notion, Slack, Salesforce, etc.) · **None yet**
11. **In a typical work week, how often do you use AI?** — single select:
    Never · A few times a month · A few times a week · Most days · Many times a day — it's part
    of my workflow
12. **What's the most advanced thing you've done with AI?** — single select. An ordered ladder;
    pick the highest rung reached:
    1. Nothing yet
    2. Asked it questions, or had it write or rewrite text
    3. Gave it my own documents or data and had it work with them
    4. Set up something reusable — a saved prompt, a custom GPT, a project, a template
    5. Automated a multi-step workflow, or connected AI to other tools
    6. Used an API, coded with an AI agent, or built an app
    → **This is the single most valuable question on the form.** It is the ability tier.
13. **How would you rate your AI confidence today?** — 1–5 scale.
    1 = total beginner · 5 = I teach other people
    → Kept *alongside* Q12, not instead of it. The **gap** between the two is itself coaching
    information: high behavior + low confidence means Ry's job is largely to give permission and
    vocabulary; low behavior + high confidence means session one needs a gentle reality check.
14. **Do you write code, or work heavily with spreadsheets and data?** — single select:
    I code regularly · I code a little, or I used to · No code, but I'm strong with spreadsheets
    or data · Neither, really
    → Sharpens the technical axis without needing a whole branching path.

### Section D — What you can actually use

Three questions that decide whether Ry's advice is *usable* or theoretical. Skipping these is how
a coach spends session one teaching a tool the person's IT department blocks.

15. **At work, are you free to use AI tools like ChatGPT or Claude?** — single select:
    Yes, freely · Yes, but only company-approved tools · Not sure · No — restricted or blocked ·
    N/A, I'm my own boss
16. **Do you regularly handle confidential or regulated information?** — single select:
    No · Yes — client or customer data · Yes — regulated data (health, financial, legal) · Not sure
    → Drives what can be pasted into which tool, and turns into a genuinely valuable 10-minute
    segment for anyone in finance, legal, or healthcare.
17. **What computer will you be on during our sessions?** — single select:
    Windows · Mac · Chromebook or mostly browser-based · iPad or tablet · Not sure
    → Determines whether desktop apps, local tooling, or Claude Code are even installable — and
    which of the promised download links to send.

### Section E — What you want out of this

18. **What would make these sessions a clear win for you?** — multi-select, *pick up to 3*:
    Save time on repetitive tasks · Write or edit faster · Analyze documents or data ·
    Automate a workflow · Build something (an app, a tool, a script) · Get genuinely good at
    prompting · Keep up — I don't want to fall behind · Use AI better with my team ·
    Other (short text)
19. **Anything specific you want to point AI at?** — long text, **optional**.
    Prompt copy: *"An AI tool you're curious about, a project you're working on, a workflow that
    drives you crazy — the more specific you are, the more your first session is about your actual
    work. One sentence is plenty."*
    → The one open-ended question Ry asked for. Placed last, where an open box costs the least
    completion risk, and framed so the answer is *usable* rather than "sounds cool!"

---

## 4. How the answers route

The point of the structure. Two derived axes, computed from answers, not asked directly.

**Ability tier** (from Q12, sanity-checked against Q11):

| Tier | Q12 rung | Session-one posture |
|---|---|---|
| **0 — Untouched** | 1 | Set up an account, first real win inside the session |
| **1 — Dabbler** | 2 | Prompt quality, stop treating it like Google |
| **2 — User** | 3 | Working with their own documents/data, context discipline |
| **3 — Operator** | 4 | Reusable assets — projects, saved prompts, templates |
| **4 — Builder** | 5–6 | Automation, tool-calling, agents, code |

**Role track** (from Q8 + Q14):

- **Builder** — codes regularly. Wants leverage on real engineering work.
- **Technical-adjacent** — no code, strong with data/spreadsheets/systems. The biggest and most
  underserved group; usually the fastest to show a dramatic win.
- **Non-technical** — manager, owner, creative, client-facing. Value comes from writing,
  synthesis, documents, and meeting/communication workflows.

**Tier × Track → the starter kit.** This is what makes the email's "I'll immediately start
sending a few videos + download links" a two-minute job instead of a bespoke decision every
time. Ry should end up with a small library keyed to this grid; it does not need to be complete
on day one, only the cells the first wave actually lands in.

**Constraints override everything.** A Tier 4 Builder at a bank that blocks public AI tools gets
a *different* session one than a Tier 4 Builder who is self-employed. Q15 and Q16 are checked
before the starter kit is chosen, not after.

---

## 5. Platform and mechanics

**Recommendation: Google Forms.** Free, already in the Google stack the scheduling link lives in,
responses land in a Sheet automatically, and it reliably takes 30 seconds on a phone. Tally or
Typeform look nicer and are worth revisiting if the form ever becomes public-facing marketing —
but for a friends-and-family wave, prettier is not better, and Google Forms is the fastest path to
sending the email this week.

Mechanics:

- **One page, five titled sections** — visible progress, no "next" clicks between pages.
- **No conditional/branching logic in v1.** It saves a handful of seconds and costs real build
  and maintenance time. Revisit only if the form gets long.
- **Collect email as a form field, not via Google sign-in.** Sign-in requirement is friction and
  some recipients won't have a Google account.
- **Confirmation screen** should restate what happens next: *"Thanks — I'll have your starter
  material out shortly, and I'll come to our first session having already read this."*
- **Responses → Sheet → Notion.** Manual copy is fine at first-wave volume; automate only if
  the volume justifies it.

## 6. Privacy note (short, on the form)

One line above the submit button, no consent checkbox:

> *I use this only to prepare your sessions. I won't share it, and nothing identifying you goes
> into any write-up without asking you first.*

This matches what the email already promised about anonymized case studies. Asking for case-study
consent *in the intake* would be premature — that ask belongs after a good session, not before the
first one.

---

## 7. Decisions I need from Ry

1. **Nineteen fields, ~3:20.** Right, or should it be shorter? The most defensible cuts are Q4
   (phone) and Q13 (self-rating), which would bring it to ~3:00.
2. **Google Forms** — agreed, or do you want it to look sharper (Tally) since it's the first thing
   these people see from the product?
3. **Q9 (hours on tedious work)** is the ROI baseline and the seed of every future case study. It
   is also the one question that could feel like a business survey rather than session prep. Keep?
4. **Company name required or optional?** Required as specced. Some friends-and-family recipients
   are between jobs or self-employed, and a required field can read as presumptuous.

## 8. Deliberately out of scope for v1

- Scheduling/timezone questions — the Google appointment link already handles that.
- Anything a session-one conversation covers better than a form.
- Consent checkboxes for reviews or case studies — earn those later.
- A post-session feedback form. It should exist, and it should reuse Q9 and Q13 verbatim so the
  before/after is directly comparable — but it is a separate piece of work.
