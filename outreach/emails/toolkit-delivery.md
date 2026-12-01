# Email template — Beginner AI Toolkit delivery

The email that carries a student their **Beginner AI Toolkit**. Sent **after** the toolkit
HTML page has been generated for them, with that file attached. By this point they have a
student ID, so the attachment is named for it.

Generalized with placeholders — regenerate a draft from it for each new student rather than
rewriting.

## How to use

1. Generate the student's toolkit page first (`student-beginner-toolkit` skill). It writes
   `students/<ID>/work/beginner-toolkit-<ID>.html` — that file is the attachment.
2. Create a Gmail draft with the subject and body below, replacing:
   - `{{FIRST_NAME}}` — the student's first name.
   - `{{STUDENT_ID}}` — their ID (e.g. `W102`). It appears in the attachment's filename,
     `beginner-toolkit-{{STUDENT_ID}}.html`, so the name in the email matches the file.
3. **Pick one booking paragraph** — the "not booked yet" version *or* the "already booked"
   version — and delete the other. (Both are marked in the body below.)
4. **Attach the file** `students/{{STUDENT_ID}}/work/beginner-toolkit-{{STUDENT_ID}}.html`.
5. In Gmail, set **From → `main@wolfstrategyllc.com`** (send-as). The draft API can't stamp
   send-as, so this is a manual step in the compose window.
6. Fill in the recipient and send.

Prefer the **HTML body** — it carries the hyperlinked booking, phone, and filename text. The
plain-text body is the fallback alternative.

## Fields

- **From:** `main@wolfstrategyllc.com` (send-as from Ry's connected inbox)
- **Subject:** `Your Beginner AI Toolkit from Wolfpack is here`
- **Attachment:** `beginner-toolkit-{{STUDENT_ID}}.html`

## HTML body

```html
<p>Hi {{FIRST_NAME}}!</p>

<p>Here's your <b>Beginner AI Toolkit</b> — the one thing to do before our first session. It
walks you through getting Claude set up from scratch, at your own pace, with nothing assumed.
About half an hour, most of it waiting on downloads.</p>

<p><b>The toolkit is attached to this email:</b> <code>beginner-toolkit-{{STUDENT_ID}}.html</code>.
It's a self-contained web page — nothing to install, nothing to sign into. Here's how to open
it:</p>
<ul>
  <li><b>On a computer:</b> save the file, then double-click it. It opens right in your web
      browser (Chrome, Edge, Safari — whatever you use).</li>
  <li><b>On your phone:</b> tap the attachment and choose to open it in your browser. On an
      iPhone it opens in Safari; on Android, in Chrome.</li>
</ul>
<p>Either way it looks the same, so use whichever is easier — you can always reopen it later.</p>

<!-- ►► PICK ONE booking paragraph and delete the other ◄◄ -->

<!-- Option A — they have NOT booked a first session yet: -->
<p><b>One thing to lock in:</b> if you haven't booked our first session yet, grab a time that
works for you here:<br>
<a href="https://calendar.app.google/ged38ZJfTHDUwJNZ9">Book your first session</a></p>

<!-- Option B — they HAVE already booked: -->
<p><b>Thanks for booking our first session</b> — I'm really looking forward to it. See you
soon!</p>

<!-- ►► end pick-one ◄◄ -->

<p>Setting up should be smooth, but if you get stuck anywhere — installing the app, turning on
memory, any of it — just reply to this email, or call or text your tutor at
<a href="tel:+1xxxxxxxxxx">xxx-xxx-xxxx</a>. Glad to help any time leading up to our first
session; no question is too small.</p>

<p>Warmly,<br>
The Wolfpack AI Coaching Team</p>
```

## Plain-text body

```
Hi {{FIRST_NAME}}!

Here's your Beginner AI Toolkit — the one thing to do before our first session. It walks you
through getting Claude set up from scratch, at your own pace, with nothing assumed. About half
an hour, most of it waiting on downloads.

The toolkit is attached to this email: beginner-toolkit-{{STUDENT_ID}}.html
It's a self-contained web page — nothing to install, nothing to sign into. Here's how to open
it:

- On a computer: save the file, then double-click it. It opens right in your web browser
  (Chrome, Edge, Safari — whatever you use).
- On your phone: tap the attachment and choose to open it in your browser. On an iPhone it
  opens in Safari; on Android, in Chrome.

Either way it looks the same, so use whichever is easier — you can always reopen it later.

>> PICK ONE booking paragraph and delete the other <<

[Option A — they have NOT booked a first session yet]
One thing to lock in: if you haven't booked our first session yet, grab a time that works for
you here:
Book your first session — https://calendar.app.google/ged38ZJfTHDUwJNZ9

[Option B — they HAVE already booked]
Thanks for booking our first session — I'm really looking forward to it. See you soon!

>> end pick-one <<

Setting up should be smooth, but if you get stuck anywhere — installing the app, turning on
memory, any of it — just reply to this email, or call or text your tutor at xxx-xxx-xxxx.
Glad to help any time leading up to our first session; no question is too small.

Warmly,
The Wolfpack AI Coaching Team
```
