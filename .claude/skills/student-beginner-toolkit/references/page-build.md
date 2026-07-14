# Building the student's HTML page

The toolkit ships to the student as **one self-contained HTML file** — the thing Ry
attaches to an email. It opens in any browser from a Downloads folder, with no network and
no sidecar files, and it is styled from the same brand values as the intake form
(navy page, the wolf banner, coral rationed), so a student who filled in the intake
recognises it as the same product.

## Why you write a fragment, not the page

The finished file carries ~400KB of base64 — two fonts and the banner, inlined so nothing
breaks when the file travels alone. **That is not something to type.** So:

| You write | The script does |
|---|---|
| `beginner-toolkit.body.html` — just the sections, using the classes below | wraps it in the shell, inlines the CSS, fonts, and banner, and writes the standalone file |

The fragment is the **editable source**. Ry edits it, re-runs the script, and gets a new
page. Never hand-edit the generated HTML — the next run overwrites it.

```
python tools/make-toolkit-page.py --id M101 \
    --body students/M101/work/beginner-toolkit.body.html
```

Writes `students/M101/work/beginner-toolkit-M101.html` beside the fragment. Both
files stay in the student's `work/` folder — the fragment because it's the source, the
page because it's the artifact.

The script refuses to render if the fragment has an unfilled `{{PLACEHOLDER}}`, a leaked
`» build note:` line, an external `src`/`href`, or a `<script>` tag. If it complains, the
fragment is wrong — fix it rather than reaching for `--force`.

## The classes

Everything below is defined in [tools/toolkit/toolkit.css](../../../../tools/toolkit/toolkit.css).
Use these and nothing else — no inline styles, no new classes. If a section seems to need a
component that isn't here, it almost certainly doesn't.

**The intro** — the page's title and one line of framing.

```html
<div class="intro">
  <h1>Your Beginner AI Toolkit</h1>
  <p class="intro__lede">Everything you need to get set up, in the order to do it.
     About half an hour, spread over a week.</p>
</div>
```

**Section 0 — the ID card.** The student's own ID, and the only place it appears.

```html
<div class="idcard">
  <p class="idcard__label">Your student ID with Wolfpack AI Coaching</p>
  <p class="idcard__id">M101</p>
  <p class="idcard__blurb">This is the ID you'll see instead of your name …</p>
</div>
```

**A section** — the number lives in its own span so it stays out of the title's letter-spacing.

```html
<section class="section">
  <h2 class="section__title"><span class="section__num">1</span> Start here</h2>
  <p class="section__note">This section assumes you've never opened Claude …</p>
  <ul class="checklist">
    <li>Go to <strong>claude.ai</strong> and create an account.</li>
    <li>Install the mobile app and sign in.
      <p>Half the value of this shows up when you're away from your desk.</p></li>
  </ul>
</section>
```

A `<li>` can carry a `<p>` for the "why" — it renders as a quieter second line. Keep the
to-do itself to one imperative sentence and push the reasoning into the `<p>`.

**The callout** — coral, bordered, for the thing that costs the student if they get it
wrong. The canonical one is *"a regular chat, not inside a Project."*

```html
<div class="callout">
  <p class="callout__title">This is the one people get wrong</p>
  <p>Anything you do inside a Project is remembered <em>only</em> in that Project …</p>
</div>
```

**The quiet note** — `.note`, grey, for context that's useful but not urgent.

```html
<div class="note"><p>A Project is a walled room …</p></div>
```

**The key note** — `.note note--key`, coral. Exactly one per page, and it goes **directly
under the prompt block**, where sixty lines of monospace have already put the reader into
skim mode. Its copy is **fixed** (changed 2026-07-14) — use it verbatim:

```html
<div class="note note--key"><p>Read the prompt but do not change it. Claude will ask you
followup questions to fill-in the blanks or address missing info denoted by square brackets
in the prompt.</p></div>
```

Don't revert to a "fill in the blanks yourself" version: the student pastes the prompt
unedited and Claude interviews them, so the prompt's Section 4 must ask about the brackets
(see [toolkit-template.md](toolkit-template.md)).

**The sendoff** — closes the page. Two sentences, nothing to tick.

```html
<div class="sendoff">
  <h2>Congratulations on setting up Claude and introducing yourself!</h2>
  <p>The next few weeks will be mind-blowingly fun with Claude on your team. …</p>
</div>
```

**Ration the coral.** The stylesheet spends it on four things and no more: the ID, a
`.callout`, the one `.note--key`, and the rule above the `.sendoff`. What they have in
common is that each marks something a student **must not skim**. A page with three callouts
has no warnings left, only decoration — if a second one feels necessary, it's a plain
`.note`.

**The prompt** — Section 3. `user-select: all`, so one click selects the whole block.

```html
<p class="prompt__label">Copy the whole box and paste it into that new chat.</p>
<pre class="prompt">​# Getting Started — Please Save This to Memory
…</pre>
```

Inside `<pre class="prompt">`, **escape `<`, `>`, and `&`** (`&lt;`, `&gt;`, `&amp;`) and
nothing else. Do not indent the block to match the surrounding HTML — `white-space:
pre-wrap` preserves every space you type, and the student pastes exactly what they see.

## Before you hand it over

- **Open it.** Actually open the generated file in a browser. It is going to a client.
- **No real name anywhere** — SKILL.md, Rule 1. The page says "you"; it never says a name.
  This is also why the page is safe to reuse as a template.
- **No step the student can't do.** A desktop-app download for a Chromebook student, a
  connector their employer blocks — delete the item; don't leave it with a caveat.
- The page has **no interactivity**, by design. The checkboxes are drawn squares to tick
  with a pen or an eye. Don't add JavaScript to make them clickable: it would mean the
  student's progress lives in a file on their laptop that nobody else can see, which is
  what the Notion task already does properly.
