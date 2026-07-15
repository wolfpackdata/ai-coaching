# Email template — Intake invitation for a new student

The first email a prospective student receives. It welcomes them and points them at
the public intake form. Sent **before** they're in our system, so it says **nothing
about a student ID** — they don't have one yet.

This is the sent-and-approved copy (first student, 2026-07-14), generalized with a
placeholder. Regenerate a draft from it for each new student rather than rewriting.

## How to use

1. Create a Gmail draft with the subject and bodies below, replacing `{{FIRST_NAME}}`
   with the student's first name.
2. In Gmail, set **From → `main@wolfstrategyllc.com`** (send-as). The draft API can't
   stamp send-as, so this is a manual step in the compose window.
3. Fill in the recipient and send.

Prefer the **HTML body** — it carries the hyperlinked form text. The plain-text body is
the fallback alternative.

## Fields

- **From:** `main@wolfstrategyllc.com` (send-as from Ry's connected inbox)
- **Subject:** `Your first step with Wolfpack AI Coaching`

## HTML body

```html
<p>Hi {{FIRST_NAME}}!</p>

<p>Thanks for taking the leap into working with AI — you're going to get a lot out of
this, and we're glad to have you.</p>

<p><b>Here's the first thing to do:</b> fill out a short intake form. It's how we get to
know how you work, what your day actually looks like, and where AI can save you the most
time — so your very first session is built around you, not a generic script.</p>

<p><a href="https://intake.wolfstrategyllc.com">AI Coaching New Student Intake Form</a></p>

<p>A few notes on what to expect:</p>
<ul>
  <li>It takes about 5-10 minutes. Most questions are quick picks, not essays.</li>
  <li>There are no wrong answers, and no experience required — plenty of people arrive
      having never seriously used AI. That's exactly who this is for.</li>
  <li>Once you submit, we'll take it from there and be in touch to get your first session
      on the calendar.</li>
</ul>

<p>The sooner you fill it out, the sooner we can point AI at the parts of your week you'd
most like to hand off. That first "oh — it can just do that?" moment is closer than you
think.</p>

<p>Looking forward to working with you.</p>

<p>Warmly,<br>
The Wolfpack AI Coaching Team</p>
```

## Plain-text body

```
Hi {{FIRST_NAME}}!

Thanks for taking the leap into working with AI — you're going to get a lot out of this,
and we're glad to have you.

Here's the first thing to do: fill out a short intake form. It's how we get to know how
you work, what your day actually looks like, and where AI can save you the most time — so
your very first session is built around you, not a generic script.

AI Coaching New Student Intake Form: https://intake.wolfstrategyllc.com

A few notes on what to expect:

- It takes about 5-10 minutes. Most questions are quick picks, not essays.
- There are no wrong answers, and no experience required — plenty of people arrive having
  never seriously used AI. That's exactly who this is for.
- Once you submit, we'll take it from there and be in touch to get your first session on
  the calendar.

The sooner you fill it out, the sooner we can point AI at the parts of your week you'd
most like to hand off. That first "oh — it can just do that?" moment is closer than you
think.

Looking forward to working with you.

Warmly,
The Wolfpack AI Coaching Team
```
