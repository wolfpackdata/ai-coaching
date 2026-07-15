# Intake Form — Planning Document

**Status:** Approved by Ry (2026-07-13). In build.
**Date:** 2026-07-13 · **Platform revised 2026-07-13** — Google Forms → a hand-built page on
GitHub Pages (§5, §8).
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
| **What role track are they on?** (builder vs. manager vs. operator) | Role, coding/data comfort, GitHub link if given |
| **What can they actually *use*?** (corporate AI policy, data sensitivity, their machine) | Constraints section |
| **What do we work on in session one?** | Time-sink baseline, desired win, open-ended answer |

---

## 2. Design constraints (from Ry)

- **Under 5 minutes, ideally 3.** Budget below.
- **Multiple choice wherever possible**, short text otherwise.
- **Minimal personal info:** first name, last name, email. Phone, LinkedIn, and GitHub optional.
  Nothing else.
- **Industry is required.** Role (coder vs. project manager vs. …) is required.
- **Exactly one open-ended question, at the end** — specific AI tools they're curious about, or
  a project they want to point AI at.

### Time budget

| Section | Fields | Est. time |
|---|---|---|
| A. Who you are | 6 (3 optional) | ~40s |
| B. Your work | 5 | ~45s |
| C. Your AI today | 5 | ~60s |
| D. Constraints | 3 | ~25s |
| E. What you want | 2 | ~40s |
| **Total** | **21** | **~3:30** |

Sixteen of the twenty-one fields are a single click. Only name, email, company, and job title
require typing — plus the three optional links and the optional open box at the end. Three and a
half minutes is realistic; someone who skips the optional fields is done in under three.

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
5. **LinkedIn profile** — short text (URL), **optional**. *"Optional — saves you explaining your
   background to me."*
   → Cheap for them to paste, and it does the work of several questions Ry would otherwise have
   to ask: career history, seniority, what the company actually does. Purely a convenience field;
   nothing in the routing depends on it.
6. **GitHub profile** — short text (URL), **optional**. *"Optional — only if you have one."*
   → Doubles as a signal. Anyone who *has* a GitHub link to give is almost certainly on the
   Builder track, and the profile itself shows what languages and tooling they actually live in.
   It cross-checks the technical axis without costing a question.

### Section B — Your work

7. **Company or organization** — short text, **optional**. *"Self-employed" or "none" is a fine
   answer.*
   → Optional by Ry's call: some first-wave recipients are between jobs or self-employed, and a
   required field reads as presumptuous to them.
8. **What industry are you in?** — single select:
   Software / Tech · Finance, Banking, or Insurance · Healthcare or Medical · Legal ·
   Education · Real Estate · Construction, Trades, or Manufacturing ·
   Marketing, Advertising, or Media · Retail or E-commerce ·
   Professional Services / Consulting · Nonprofit or Government · Other (short text)
9. **What's your job title?** — short text.
   → Free text on purpose. Titles are too messy to enumerate, and the *exact words* someone uses
   for their own job are useful raw material for session framing.
10. **Which best describes what you actually do day to day?** — **multi-select, pick up to 3**
    (changed from single-select 2026-07-14). This is the coder-vs-PM axis:
    - I write code or build software (engineer, developer, data)
    - I manage projects, programs, or people
    - I run the business (owner, founder, executive)
    - I sell, market, or work directly with clients
    - I do operations, admin, finance, or HR
    - I do design or creative work
    - I teach, train, or work in education
    - I do research or analysis
    - Other (short text)
    → Job title and this question are *not* redundant. "Director" tells Ry nothing; this tells him
    what the person touches all day.
    → **Up to 3, because people wear more than one hat** (Ry, 2026-07-14). A founder sells, runs
    ops, and manages people in the same afternoon; a manager who still codes is a different
    student from one who doesn't. Forcing a single answer made everyone look more specialised
    than they are, and it threw away the hats — which is exactly the information session one
    needs. The cap is 3 rather than unlimited: past three, the answer stops being *what you
    actually do* and becomes a job description.
11. **Roughly how many hours a week go to repetitive work you'd hand off if you could?** —
    single select: Under 2 · 2–5 · 5–10 · 10+ · Honestly, most of my week
    → This is the **ROI baseline**, and Ry has confirmed it stays. The email promises to "multiply
    your output" and "reduce the tedious stuff." Asking this *now* is what makes it possible to say
    later, "you were at 8 hours a week, where are you now?" — which is the backbone of both a
    testimonial and the anonymized case study the email floats.

### Section C — Your AI today

This section is the heart of the form. Self-rating alone is unreliable — beginners overestimate,
capable people undersell. So ability is measured **behaviorally** (what have you actually done),
with the self-rating kept as a *second, separate* signal.

12. **Which AI tools have you actually used?** — multi-select checkboxes:
    ChatGPT · Claude · Gemini · Microsoft Copilot · GitHub Copilot, Cursor, or another AI coding
    tool · Perplexity · Image tools (Midjourney, DALL·E, etc.) · NotebookLM · AI built into an app
    I already use (Notion, Slack, Salesforce, etc.) · **None yet**
13. **In a typical work week, how often do you use AI?** — single select:
    Never · A few times a month · A few times a week · Most days · Many times a day — it's part
    of my workflow
14. **What's the most advanced thing you've done with AI?** — single select. An ordered ladder;
    pick the highest rung reached:
    1. Nothing yet
    2. Asked it questions, or had it write or rewrite text
    3. Gave it my own documents or data and had it work with them
    4. Set up something reusable — a saved prompt, a custom GPT, a project, a template
    5. Automated a multi-step workflow, or connected AI to other tools
    6. Used an API, coded with an AI agent, or built an app
    → **This is the single most valuable question on the form.** It is the ability tier.
15. **How would you rate your AI confidence today?** — 1–5 scale.
    1 = total beginner · 5 = I teach other people
    → Kept *alongside* Q14, not instead of it. The **gap** between the two is itself coaching
    information: high behavior + low confidence means Ry's job is largely to give permission and
    vocabulary; low behavior + high confidence means session one needs a gentle reality check.
16. **Do you write code, or work heavily with spreadsheets and data?** — single select:
    I code regularly · I code a little, or I used to · No code, but I'm strong with spreadsheets
    or data · Neither, really
    → Sharpens the technical axis without needing a whole branching path.

### Section D — What you can actually use

Three questions that decide whether Ry's advice is *usable* or theoretical. Skipping these is how
a coach spends session one teaching a tool the person's IT department blocks.

17. **At work, are you free to use AI tools like ChatGPT or Claude?** — single select:
    Yes, freely · Yes, but only company-approved tools · Not sure · No — restricted or blocked ·
    N/A, I'm my own boss
18. **Do you regularly handle confidential or regulated information?** — single select:
    - No
    - Yes — client or customer data
    - Yes — student or education records
    - Yes — regulated data (health, financial, or legal)
    - Not sure
    → Drives what can be pasted into which tool, and turns into a genuinely valuable 10-minute
    segment for anyone in education, finance, legal, or healthcare. **Student records belong on
    this list**: anyone teaching or working in a school is handling FERPA-protected data, often
    without thinking of it as "regulated," and they are exactly the people most likely to paste a
    roster or a struggling kid's essay into a public chatbot. It's a real trap and worth catching
    at intake.
19. **What computer will you be on during our sessions?** — single select:
    Windows · Mac · Chromebook or mostly browser-based · iPad or tablet · Not sure
    → Determines whether desktop apps, local tooling, or Claude Code are even installable — and
    which of the promised download links to send.

### Section E — What you want out of this

20. **What would make these sessions a clear win for you?** — multi-select, *pick up to 3*:
    Save time on repetitive tasks · Write or edit faster · Analyze documents or data ·
    Automate a workflow · Build something (an app, a tool, a script) · Get genuinely good at
    prompting · Keep up — I don't want to fall behind · Use AI better with my team ·
    Other (short text)
21. **Anything specific you want to point AI at?** — long text, **optional**.
    Prompt copy: *"An AI tool you're curious about, a project you're working on, a workflow that
    drives you crazy — the more specific you are, the more your first session is about your actual
    work. One sentence is plenty."*
    → The one open-ended question Ry asked for. Placed last, where an open box costs the least
    completion risk, and framed so the answer is *usable* rather than "sounds cool!"

---

## 4. How the answers route

The point of the structure. Two derived axes, computed from answers, not asked directly.

**Ability tier** (from Q14, sanity-checked against Q13):

| Tier | Q14 rung | Session-one posture |
|---|---|---|
| **0 — Untouched** | 1 | Set up an account, first real win inside the session |
| **1 — Dabbler** | 2 | Prompt quality, stop treating it like Google |
| **2 — User** | 3 | Working with their own documents/data, context discipline |
| **3 — Operator** | 4 | Reusable assets — projects, saved prompts, templates |
| **4 — Builder** | 5–6 | Automation, tool-calling, agents, code |

**Role track** (from Q10 + Q16, corroborated by Q6 if a GitHub link is given):

Q10 now returns **up to three hats**, so the track is decided by whether *building software is
among them* — not by whether it's the only one. A founder who also writes code is a **Builder**:
that's the hat the coaching has to be pitched at, because it's the one the other two tracks
don't cover. The remaining hats aren't discarded — they're what session one actually talks
about.

- **Builder** — codes regularly. Wants leverage on real engineering work.
- **Technical-adjacent** — no code, strong with data/spreadsheets/systems. The biggest and most
  underserved group; usually the fastest to show a dramatic win.
- **Non-technical** — manager, owner, creative, client-facing, educator. Value comes from writing,
  synthesis, documents, and meeting/communication workflows.

**Tier × Track → the starter kit.** This is what makes the email's "I'll immediately start
sending a few videos + download links" a two-minute job instead of a bespoke decision every
time. Ry should end up with a small library keyed to this grid; it does not need to be complete
on day one, only the cells the first wave actually lands in.

**Constraints override everything.** A Tier 4 Builder at a bank that blocks public AI tools gets
a *different* session one than a Tier 4 Builder who is self-employed. Q17 and Q18 are checked
before the starter kit is chosen, not after.

---

## 5. Platform and mechanics

**A standalone web page, hand-built, hosted free on GitHub Pages** (Ry, 2026-07-13). This
replaces the earlier Google Forms decision, and it replaces the plan to iframe that form into a
Wix page. Both of those were shaped by the same thing — accepting somebody else's form product
and then trying to make it look like ours. The page removes the constraint instead of working
around it.

What that buys:

- **Total design control.** No theme picker, no single accent colour applied to every control,
  no forced light background. The page can be the site's dark navy, with the site's own art and
  type, because it's our CSS. The form doesn't *resemble* wolfstrategyllc.com — it's built from
  the same values.
- **No third party in the middle.** Nothing says "Google" or "Wix" to the person filling it in.
- **It's ours, and it's in git.** The form is code. It gets reviewed, versioned, and reused —
  the post-session feedback form (§9) becomes a fork of this rather than a fresh build.

What it costs: the parts a form product gives you free — validation, storage, spam handling —
we now own. That's the honest trade, and it's the reason for the relay in §5.2.

### 5.1 The page

- **Its own private repo** (GitHub Pro), `wolfpackdata/ai-coaching-intake`, served by GitHub Pages.
  It stays out of this repo: folding it in would put a public Pages endpoint next to `students/` —
  the exact thing the anonymity rule exists to prevent. The repo is private so its source isn't
  exposed, but the form it publishes is still public (a private repo on Pro still serves a public
  Pages site) — which is the right shape for an intake form anyway.
- **URL: `intake.wolfstrategyllc.com`**, via one CNAME record pointed at GitHub Pages. The link
  in the coaching email is on Ry's own domain and says nothing about GitHub.
- **One page, five titled sections.** No wizard. Five short screens *feel* shorter than one long
  page, but a half-finished wizard is easier to abandon than a half-scrolled page, and it's more
  code and more to break on a phone. Scroll wins.
- **Dark, like the site** — navy `#000B29`, the wolf mark and the particle wave in the header,
  coral `#F95954` on exactly one thing: the Submit button. See §6.
- **No conditional/branching logic in v1.** It saves a handful of seconds and costs real build
  and maintenance time. Revisit only if the form gets long.
- **Mobile first.** Most people will fill this in on a phone, from an email.
- **Inline confirmation**, not a redirect: *"Thanks — I'll have your starter material out
  shortly, and I'll come to our first session having already read this."*
- **No cookies, no analytics, no trackers.** Nothing about an intake form needs them, and their
  absence is worth more than the data would be.

### 5.2 Where the answers go

GitHub Pages is static — it serves files and nothing else. So the form has to POST somewhere,
and that somewhere cannot be Notion directly: Notion's API requires a secret token, and anything
a static page holds is readable by anyone who views source. A token in the page's JavaScript is a
public token — it would hand any visitor write access to the Wolfpack workspace. (Notion also
refuses browser-origin calls outright, so it wouldn't even work.)

Hence a **relay**: a small Google Apps Script web app that holds the token server-side.

```
  [ intake.wolfstrategyllc.com ]        the static page, holds no secrets
              │  POST (JSON)
              ▼
  [ Apps Script web app ]               holds the Notion token in Script Properties
              │
              ├──▶ [ Notion database ]  on the AI Coaching for Professionals product page
              │                          — the working copy, one row per respondent
              │
              └──▶ [ Google Sheet ]     raw mirror — the safety net
```

- **Notion is the destination**, on the product page. This kills the "copy responses into Notion
  by hand" step the earlier plan accepted: the responses arrive *already* in the place the
  coaching work happens.
- **The Sheet is a mirror, not a workflow.** It exists so that a botched Notion write, a schema
  change, or a token that quietly expires can never lose a response. It costs about ten lines,
  and it's ignored until the day it isn't.
- **The token never enters the repo.** It lives in Apps Script's Script Properties. The repo is
  private now, but the token still never belongs in it; this is not a detail to get casual about.
- **Spam:** a honeypot field plus a minimum time-to-complete check. The endpoint is public, so
  something will eventually find it. Neither costs the real respondent anything.

Step-by-step build and deploy: [intake-form-runbook.md](intake-form-runbook.md).

## 6. Branding — matching wolfstrategyllc.com

The form is the first thing these people see from the product after the email, so it should look
like it came from Wolfpack rather than from a Google template.

### The brand palette, pulled from the live site

These are the real values from wolfstrategyllc.com (a Wix site — read out of its theme
variables), not approximations. Usage counts are how often each is actually applied to elements
on the page, which is what separates the working palette from unused theme slots.

| Role | Hex | RGB | Where it's used on the site |
|---|---|---|---|
| **Deep navy** — primary brand color | `#000B29` | 0, 11, 41 | Dominant dark: headers, headings, body text |
| **White** — primary surface | `#FFFFFF` | 255, 255, 255 | Backgrounds, text on navy |
| **Coral** — accent / CTA | `#F95954` | 249, 89, 84 | Sparingly, on calls to action |
| **Light grey** — borders, dividers | `#BFC2CA` | 191, 194, 202 | Rules, muted surfaces |
| **Slate** — secondary text | `#40485F` | 64, 72, 95 | Supporting copy |
| **Grey** — tertiary text | `#808594` | 128, 133, 148 | De-emphasized copy |
| **Chartreuse** — secondary accent | `#E4F06E` | 228, 240, 110 | Occasional highlight |

**Type:** headings are **Roboto Bold**; body copy is **Montserrat**. Both are Google Fonts, so
both are free to serve — but see the self-hosting note below.

Worth noting the coral is used *sparingly* on the site. It reads as an accent precisely because
it's rationed. Anything that turns it into a background or a large field would be off-brand.

### The design, now that nothing is constraining it

The earlier drafts of this section were an exercise in damage control: Google Forms gives you one
theme colour, no custom CSS, and no dark background, so the plan was to *survive* that gracefully.
None of it applies any more. The page is ours, so the rule is simply: **build it from the site's
own values.**

| Surface | Treatment |
|---|---|
| **Page** | Navy `#000B29`. The site is dark; the form is dark. This is the single biggest reason it will read as the same product rather than a form someone linked you to. |
| **Header** | The existing banner (below), full-bleed. Its navy field is the *same* navy as the page, so it dissolves into the page instead of sitting on it as a rectangle. |
| **Section headers** | Roboto Bold, white, with a thin light-grey `#BFC2CA` rule — the site's own divider treatment. |
| **Questions** | Montserrat, white. Help text in grey `#808594`. |
| **Inputs** | Slightly lifted surfaces on the navy, light-grey border, white text. Focus state is the one place a second colour earns its keep — a coral hairline, so the field you're in is unambiguous. |
| **Radio / checkbox** | Custom-drawn. Selected state fills coral. This is a *small* amount of coral on a *chosen* item — the site's own logic for the colour. |
| **Submit** | Coral `#F95954`, full width. The single loudest thing on the page, and the only large coral field. |
| **Chartreuse `#E4F06E`** | Held in reserve. Used for nothing here. It's the site's rarest colour and a 21-field form is not the place to spend it. |

Two things to get right in the build, both of which a form product would have handled for us:

- **Self-host the two fonts** rather than hotlinking Google Fonts. A form that promises "I won't
  share your data" while calling out to Google on every page load is telling on itself. Two woff2
  files, no external requests, and the page renders faster.
- **Accessible contrast.** White on `#000B29` is fine, but grey `#808594` help text on navy is
  marginal — it needs lightening for body use, and the coral needs checking against navy for the
  focus ring. Don't ship a dark theme without running the numbers.

### The header banner — already built, and it still fits

`assets/images/wolfpack-intake-header.png` (1600 × 400). It was made for the Google Forms header
and it survives the platform change intact, because it was assembled from the site's *own* art
rather than designed around Forms' constraints:

- **Navy `#000B29` field** — the site's dominant colour, straight from its theme. On a navy page
  it now composites *seamlessly*, which is better than it ever looked on Forms' white card.
- **The constellation wolf mark**, luminance-keyed off its navy plate so it composites cleanly
  rather than arriving as a navy box.
- **The particle-wave hero**, screened onto the navy so only its bright points survive, and faded
  out toward the left so it never competes with the mark or the type. This is the homepage's
  signature texture, and it's what makes the form read as *the same site* at a glance.
- **"WOLFPACK DATA & STRATEGY"** in Roboto Bold white with light tracking, over **"AI Coaching"**
  in Montserrat grey.
- **A thin coral `#F95954` rule** between them — the only coral on the banner. One deliberate
  stroke, exactly as the site rations it.

Deliberately *not* on the banner: the form's own title. The page renders the title beneath the
banner, so putting "AI Coaching Intake" in the image too would just say it twice.

It's kept quiet on purpose — this is a three-minute intake, not a landing page, and a busy banner
makes a short form feel long.

**Regenerating it:** `python tools/make-intake-banner.py` (needs `pillow`; pulls the fonts itself).
Source art is checked into `assets/images/brand/`. Edit the script rather than the PNG.

~~*Caveat when uploading:* Forms will auto-sample a theme colour from the image — decline it.~~
Moot. There is no theme picker to fight with any more.

### Now possible, where it wasn't before

- **A real confirmation state**, in the page, in the brand — not a grey Google line reading "Your
  response has been recorded."
- **Inline validation** that speaks like a person rather than like a validator.
- **The form as a reusable asset.** The post-session feedback form (§9) is now a fork of this
  page, not a second build from scratch.

### One note beyond this form

The palette and type above are worth having as a **standalone brand reference** — they'll be
wanted again for session handouts, the starter-material videos, and the eventual social content.
For now they live here because this is what needed them first; they should graduate to their own
document the second thing needs them.

---

## 7. Privacy note (short, on the form)

One line above the submit button, no consent checkbox:

> *I use this only to prepare your sessions. I won't share it, and nothing identifying you goes
> into any write-up without asking you first.*

This matches what the email already promised about anonymized case studies. Asking for case-study
consent *in the intake* would be premature — that ask belongs after a good session, not before the
first one.

---

## 8. Decisions

### Settled (2026-07-13)

| # | Decision | Outcome |
|---|---|---|
| 1 | Form length | **Keep it.** ~21 fields / ~3:30 is fine. |
| 2 | Hours-on-tedious-work question (Q11) | **Keep.** It's the ROI baseline. |
| 3 | Company name | **Optional**, not required. |
| 4 | Confidentiality options | Add **student / education records** alongside health, financial, and legal. |
| 5 | Optional links | Add **LinkedIn** and **GitHub** URL fields, both optional. |
| 6 | **Platform** | **A standalone web page**, hand-built, hosted on **GitHub Pages** from its own private repo (GitHub Pro) `wolfpackdata/ai-coaching-intake`. (§5) |
| 7 | **URL** | **`intake.wolfstrategyllc.com`** — GitHub Pages behind a CNAME on Ry's own domain. (§5.1) |
| 8 | **Look** | **Dark, like the site.** Navy page, the existing banner, coral on the Submit button and the selected states only. (§6) |
| 9 | **Layout** | **One page, five sections.** No wizard. (§5.1) |
| 10 | **Responses** | **→ a Notion database** on the AI Coaching for Professionals product page, **mirrored to a Google Sheet** as a safety net. Written by an Apps Script relay that holds the token server-side. (§5.2) |

### Superseded — and why it's recorded rather than deleted

The platform was decided twice before, and both earlier answers were reasonable *given what was
being optimized for at the time*. Keeping the trail matters, because the reasoning is what
generalizes to the next build.

| Superseded decision | Why it looked right | Why it's gone |
|---|---|---|
| **Google Forms**, linked from the email | Fastest path to sending the email this week. Free, in the Google stack, responses land in a Sheet. | Prettier isn't better — until the form is the *first thing* a prospective client sees from the product. Then it is. |
| **Google Form iframed into a hidden Wix page** | Puts the form on Ry's domain, wraps it in the site's chrome. | Solves the URL and solves nothing else. An iframe can't be restyled from outside, so the form *inside* it still looked like a Google Form. It was a costume, not a rebuild. |

Both were attempts to make somebody else's form product look like ours. The current decision
stops negotiating with the constraint and removes it. The cost — we now own validation, storage,
and spam handling — is real, and it's paid in §5.2.

### Still open

- **Iframe height** — moot; there is no iframe.
- **Montserrat in the Forms font picker** — moot; we serve the fonts ourselves.
- **Contrast pass** on the dark theme (grey help text on navy is marginal — see §6).

## 9. Deliberately out of scope for v1

- Scheduling/timezone questions — the Google appointment link already handles that.
- Anything a session-one conversation covers better than a form.
- Consent checkboxes for reviews or case studies — earn those later.
- A post-session feedback form. It should exist, and it should reuse Q11 and Q15 verbatim so the
  before/after is directly comparable — but it is a separate piece of work.
