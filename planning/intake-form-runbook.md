# Intake Form — Build Runbook

**Companion to:** [intake-form-plan.md](intake-form-plan.md) (the *what* and *why*).
This is the *how* — the steps that can only be done by hand, in order.
**Date:** 2026-07-13

The form itself is built by a script, so the twenty-one questions are not typed in by
hand. What can't be scripted is the styling (Google exposes no API for a form's theme,
header image, or fonts) and the Wix page. Those are the steps below.

Everything here is done once. Budget about half an hour.

---

## Step 1 — Build the form (2 minutes)

1. Open [script.google.com](https://script.google.com) → **New project**.
2. Paste the whole of [`tools/build-intake-form.gs`](../tools/build-intake-form.gs) over
   the contents of `Code.gs`.
3. Run the function **`buildIntakeForm`**. Google will ask you to authorize — that's the
   script asking permission to make a form and a sheet in your own Drive. Approve it.
4. Open the **Execution log**. It prints four things. Keep them:
   - the **edit link** (Step 2 uses it)
   - the **live link** (goes in the coaching email's fallback, and in the embed fallback)
   - the **responses sheet** link
   - the **iframe src** (`…/viewform?embedded=true`) — Step 3 uses it

Re-running the script makes a *second* form rather than updating the first. Once it
exists, edit the form in the Forms UI.

---

## Step 2 — Style it (10 minutes, in the Forms UI)

Open the edit link, then the **paint-palette icon** (Customize theme).

| Setting | Value | Note |
|---|---|---|
| **Header image** | `assets/images/wolfpack-intake-header.png` | Upload → *Choose your own*. It's 1600×400; Forms shows it at 800×200 and the 2× source stays crisp on retina. |
| **Theme colour** | Navy **`#000B29`** — custom hex | ⚠️ **The trap.** When you upload the banner, Forms offers to pick a theme colour *sampled from the image*. It chases the most saturated colour, which here is the **coral**. **Decline it** and type the navy hex in by hand. Coral as a theme colour would splash across every radio button, checkbox, and the Submit button — and the site rations coral precisely so it reads as an accent. |
| **Background** | The lightest shade Forms derives from navy, or plain white | Either is fine. Clean and legible; the brand lands in the header. |
| **Header font** | **Roboto**, Bold | Matches the site's headings. |
| **Question + body font** | **Montserrat** | The site's body font. Forms ships a *curated subset* of Google Fonts, so it may not be in the picker — if it isn't, use **Roboto**. That's a safe fallback, not a compromise: it's already the site's heading face. |

Then **Publish** the form (button, top right) and set responders to **anyone with the
link**. Without this, everyone who clicks the link from the email hits a sign-in wall.

**Check it on a phone before moving on.** It's where most people will fill it out.

---

## Step 3 — Put it on the website, off the nav (15 minutes, in the Wix editor)

The form lives at a Wolfpack URL rather than a raw `docs.google.com` one. Site:
**WolfStrategyLLC** (the live one, not the sandbox).

### Make the page

1. Wix editor → **Pages menu** → **Add Page** → name it **AI Coaching Intake**.
2. **Page Settings → General** → set the URL slug to **`/ai-coaching-intake`**.
   That's the link that goes in the coaching email.
3. Still in the Pages menu, on that page's **⋮** menu → **hide it from the menu**.
   This is the "off nav" bit: the page is published and reachable by anyone with the
   link, but it doesn't appear in the site's navigation.
4. **Page Settings → SEO** → turn **off** "Let search engines find this page." Optional,
   but this is a private intake for invited people, not a landing page you want indexed.

### Put the form on it

5. **Add → Embed Code → Embed HTML**, then **Enter code**.
6. Paste [`assets/embed/wix-intake-embed.html`](../assets/embed/wix-intake-embed.html),
   and make the two edits flagged at the top of that file:
   - Replace **`FORM_SRC`** with the `?embedded=true` link from Step 1, and
     **`FORM_SRC_PLAIN`** with the plain live link.
   - Set the **height**. A cross-origin iframe can't report its own height, so it's
     hard-coded in three places that must agree: `--form-height` in the CSS, the
     iframe's `height` attribute, and the height of the Embed HTML **element in the
     editor**. Start at **4200px**, preview, and trim until the inner scrollbar
     disappears without leaving a gap below the Submit button.

   Nested scrolling is the thing to avoid here — a form that scrolls *inside* a page
   that also scrolls feels broken on a phone.

7. **Publish**, then load `wolfstrategyllc.com/ai-coaching-intake` on a phone and
   actually submit a test response. Delete the test row from the sheet afterwards.

---

## Step 4 — Wire it up

- [ ] Paste `wolfstrategyllc.com/ai-coaching-intake` into the coaching email before send.
- [ ] Confirm a test submission lands in the responses sheet.
- [ ] Copy responses into Notion by hand as they come in. At first-wave volume that's
      fine; automate only if the volume justifies it.

---

## What's deliberately not automated

- **The styling.** Apps Script has no API for a form's theme colour, header image, or
  fonts. There is no way around Step 2.
- **The Wix page.** Wix's REST API can create a form *schema*, but it can't place
  elements on a page or publish a page layout. Page-building is editor work.
- **Responses → Notion.** Manual at this volume, per the plan.
