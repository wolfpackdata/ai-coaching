# Intake Form — Planning Document

**Status:** Approved in principle by Ry (2026-07-13). Ready to build.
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
10. **Which best describes what you actually do day to day?** — single select. This is the
    coder-vs-PM axis:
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

**Google Forms** (confirmed by Ry). Free, already in the Google stack the scheduling link lives
in, responses land in a Sheet automatically, and it reliably takes 30 seconds on a phone. Tally or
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

### Where it's hosted (Ry, 2026-07-13)

The form is **not linked as a raw `docs.google.com` URL.** It's embedded in a page on
**wolfstrategyllc.com** that is published but **kept off the nav menu** — reachable only by the
link in the email. The URL in the email is `wolfstrategyllc.com/ai-coaching-intake`, which
promotes the "optional polish" item in §6 to a requirement.

This wraps the form in the site's own header and footer, so the first thing a recipient sees is
Ry's site rather than Google's chrome. The form *inside* the frame is still a Google Form and
still looks like one — an iframe can't be restyled from outside. The brand work that lands is
the site wrapper, the banner, the navy theme, and the type.

Two consequences worth naming:

- **The 21 questions are built by script, not by hand.** `tools/build-intake-form.gs` constructs
  the whole form and links the response sheet. Google exposes no API for a form's *theme* —
  colour, header image, fonts are all UI-only — so the styling stays a manual step.
- **The iframe height is hard-coded.** A cross-origin iframe can't report its own height, so the
  embed carries a fixed height that has to be tuned by eye once. Get it wrong and the form
  scrolls *inside* a page that also scrolls, which feels broken on a phone.

Step-by-step: [intake-form-runbook.md](intake-form-runbook.md).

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

**Type:** headings are **Roboto Bold**; body copy is **Montserrat**. Both are Google Fonts, which
is lucky — Google Forms draws from that library.

Worth noting the coral is used *sparingly* on the site. It reads as an accent precisely because
it's rationed. Anything that turns it into a background or a large field would be off-brand.

### What Google Forms actually lets you change

This is the constraint that shapes everything below. Forms exposes **four** knobs — header image,
one theme color, a background shade derived from it, and per-element font choices. **There is no
custom CSS**, no second accent color, and **no dark background** — the lightest surface Forms
offers is still light. So the goal is not to replicate the site's dark hero; it's to be
*unmistakably the same brand* in a light context.

| Knob | Setting | Why |
|---|---|---|
| **Theme color** | Deep navy `#000B29` (custom hex) | Forms applies the theme color to the header, the selected radio/checkbox states, **and the Submit button** — it's used *broadly*. Navy is the site's dominant color and can carry that weight. Coral cannot: making it the theme color would splash a deliberately-rationed accent across every control on the page and stop reading as Wolfpack. |
| **Background** | The lightest shade Forms derives from navy (or plain white) | Keeps the form clean and legible; the brand comes through in the header and type. |
| **Header font** | Roboto (Bold weight) | Matches the site's headings exactly. |
| **Question + body font** | Montserrat if offered; **Roboto** if not | Montserrat is the site's body font, but Forms ships a *curated subset* of Google Fonts, not all of it — check the picker. Roboto is guaranteed present and already on-brand, so it's a safe fallback rather than a compromise. |
| **Header image** | Custom banner, 1600×400 | The one place with real design freedom. This is where the brand actually lands. |

### The header banner — built

The banner does the heavy lifting, since it's the only unconstrained surface. **It's made:**
`assets/images/wolfpack-intake-header.png` (1600 × 400 — Forms displays it at 800 × 200, and the
2× source keeps it crisp on retina).

It's assembled from the site's *own* art, not lookalikes:

- **Navy `#000B29` field** — the site's dominant color, straight from its theme.
- **The constellation wolf mark**, luminance-keyed off its navy plate so it composites cleanly
  rather than arriving as a navy box.
- **The particle-wave hero**, screened onto the navy so only its bright points survive, and faded
  out toward the left so it never competes with the mark or the type. This is the homepage's
  signature texture, and it's what makes the form read as *the same site* at a glance.
- **"WOLFPACK DATA & STRATEGY"** in Roboto Bold white with light tracking, over **"AI Coaching"**
  in Montserrat grey.
- **A thin coral `#F95954` rule** between them — the only coral on the banner. One deliberate
  stroke, exactly as the site rations it.

Deliberately *not* on the banner: the form's own title. Forms renders the title in the card
directly beneath the header image, so putting "AI Coaching Intake" in the banner too would just
say it twice. The banner carries the brand; the form carries the title.

It's kept quiet on purpose — this is a three-minute intake, not a landing page, and a busy banner
makes a short form feel long.

**Regenerating it:** `python tools/make-intake-banner.py` (needs `pillow`; pulls the fonts itself).
Source art is checked into `assets/images/brand/`. Edit the script rather than the PNG.

*Caveat when uploading:* Forms will offer to auto-pick a theme color sampled from the image.
**Decline it** and set the navy hex by hand — the sampler chases the most saturated color, which
here is exactly the coral we're rationing.

### Optional polish

- ~~**The URL is the weakest link.**~~ **Settled — and gone further than a redirect.** A
  `docs.google.com/forms/...` address was the least on-brand thing about the exercise. Rather
  than redirect to it, the form is now *embedded* on the site at
  `wolfstrategyllc.com/ai-coaching-intake`, off the nav. See §5.
- **Confirmation screen** is editable text — one more chance to sound like Wolfpack rather than
  "Your response has been recorded."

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

## 8. Decisions (settled 2026-07-13)

| # | Decision | Outcome |
|---|---|---|
| 1 | Form length | **Keep it.** ~21 fields / ~3:30 is fine. |
| 2 | Platform | **Google Forms.** |
| 3 | Hours-on-tedious-work question (Q11) | **Keep.** It's the ROI baseline. |
| 4 | Company name | **Optional**, not required. |
| 5 | Confidentiality options | Add **student / education records** alongside health, financial, and legal. |
| 6 | Optional links | Add **LinkedIn** and **GitHub** URL fields, both optional. |
| 7 | Styling | Match wolfstrategyllc.com — navy theme color, Roboto/Montserrat, custom navy header banner with a coral rule (§6). |
| 8 | Hosting | **Embed it on the site**, on a published page that's **off the nav** — `wolfstrategyllc.com/ai-coaching-intake`. Not a raw Google URL. Live site, not the sandbox. (§5) |

This settles the redirect question that §6 left open, and settles it harder than a redirect: the
form is hosted on the site rather than pointed at from it.

### Still open (§6)

- **Montserrat availability** in the Forms font picker — confirm in the UI when building; fall
  back to Roboto if it isn't offered.
- **Iframe height** — needs one pass of tuning by eye in the Wix editor (see the runbook).

## 9. Deliberately out of scope for v1

- Scheduling/timezone questions — the Google appointment link already handles that.
- Anything a session-one conversation covers better than a form.
- Consent checkboxes for reviews or case studies — earn those later.
- A post-session feedback form. It should exist, and it should reuse Q11 and Q15 verbatim so the
  before/after is directly comparable — but it is a separate piece of work.
