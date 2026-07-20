# Email template — Preparing for your first session

The email a student receives **shortly before Session 1**, once the session is on the
calendar. It tells them how to show up (join the Meet from the computer where Claude is —
or will be — installed) and gives one-line headers on what the session will cover, per the
"AICP - Session 1" outline in Notion.

Generalized with placeholders — regenerate a draft from it for each new student rather than
rewriting.

## How to use

1. Create a Gmail draft with the subject and body below, replacing:
   - `{{FIRST_NAME}}` — the student's first name.
   - `{{SESSION_DAY_TIME}}` — the session's day and time (e.g. `Tuesday at 10:00 AM PT`).
2. In Gmail, set **From → `main@wolfstrategyllc.com`** (send-as). The draft API can't stamp
   send-as, so this is a manual step in the compose window.
3. Fill in the recipient and send.

Prefer the **HTML body** — it carries the formatting. The plain-text body is the fallback
alternative.

## Fields

- **From:** `main@wolfstrategyllc.com` (send-as from Ry's connected inbox)
- **Subject:** `Preparing for your first session`

## HTML body

```html
<p>Hi {{FIRST_NAME}}!</p>

<p>Your first session is coming up {{SESSION_DAY_TIME}} — here's how to be ready for it.
There's really only one thing that matters:</p>

<p><b>Join the Google Meet from the computer where you've installed Claude</b> (or the one
where you plan to install it). We'll be working in Claude together on your screen, so being
on that machine is what makes the session click.</p>

<p>If you can, download and install Claude before we meet — it makes for a running start.
But if you haven't gotten to it, no problem at all: getting you set up is the first thing
we'll do together.</p>

<p>Here's a quick look at what we'll cover:</p>
<ul>
  <li><b>Getting Claude set up</b> — installed, signed in, and any hiccups sorted out.</li>
  <li><b>Why learning AI is different</b> — it's "run before you walk," and more fun than
      any technology you've had to learn before.</li>
  <li><b>The Mentality Shift</b> — how the way you produce a document or plan changes when
      AI is your colleague, and your introduction to prompting.</li>
  <li><b>How Claude's memory works</b> — chats, projects, and teaching Claude who you
      are.</li>
  <li><b>Your first real workflow</b> — we'll record a quick video, hand Claude the
      transcript, and generate a comic together, live.</li>
  <li><b>Tools worth knowing</b> — a short list of AI-friendly tools that make all of this
      easier.</li>
  <li><b>Your question line</b> — we'll set up a WhatsApp group for your questions, whenever
      you have them.</li>
  <li><b>Homework</b> — one small, fun assignment to keep the momentum going.</li>
</ul>

<p>Don't worry about taking notes or keeping up — the session is recorded, and some of it
going over your head is by design. It'll all click with practice.</p>

<p>See you {{SESSION_DAY_TIME}}!</p>

<p>Warmly,<br>
The Wolfpack AI Coaching Team</p>
```

## Plain-text body

```
Hi {{FIRST_NAME}}!

Your first session is coming up {{SESSION_DAY_TIME}} — here's how to be ready for it.
There's really only one thing that matters:

Join the Google Meet from the computer where you've installed Claude (or the one where you
plan to install it). We'll be working in Claude together on your screen, so being on that
machine is what makes the session click.

If you can, download and install Claude before we meet — it makes for a running start. But
if you haven't gotten to it, no problem at all: getting you set up is the first thing we'll
do together.

Here's a quick look at what we'll cover:

- Getting Claude set up — installed, signed in, and any hiccups sorted out.
- Why learning AI is different — it's "run before you walk," and more fun than any
  technology you've had to learn before.
- The Mentality Shift — how the way you produce a document or plan changes when AI is your
  colleague, and your introduction to prompting.
- How Claude's memory works — chats, projects, and teaching Claude who you are.
- Your first real workflow — we'll record a quick video, hand Claude the transcript, and
  generate a comic together, live.
- Tools worth knowing — a short list of AI-friendly tools that make all of this easier.
- Your question line — we'll set up a WhatsApp group for your questions, whenever you have
  them.
- Homework — one small, fun assignment to keep the momentum going.

Don't worry about taking notes or keeping up — the session is recorded, and some of it
going over your head is by design. It'll all click with practice.

See you {{SESSION_DAY_TIME}}!

Warmly,
The Wolfpack AI Coaching Team
```
