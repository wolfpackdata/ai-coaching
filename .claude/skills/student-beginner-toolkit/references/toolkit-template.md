# Toolkit body template

The body of the Notion task. Five sections. Sections 1, 2, 4, and 5 are **to-do
checkboxes**; Section 3 is a **code block** so the prompt copies in one click.

Written **to the student, in the second person** — no name anywhere (SKILL.md, Rule 1).

Conventions in this file:

- `{{LIKE_THIS}}` — must be personalized. Never ship a `{{...}}` to Notion.
- `» build note:` — **instructions to you, not text for the student.** Never copy these
  lines into the Notion page.
- Everything else is fixed scaffolding. Keep the voice: plain, short, no jargon, no
  cheerleading. This person is a beginner and probably a little wary.

**The coach is always "your tutor" — never "me", "us", or "we", and never a name.** Ry
won't be the only person coaching from this material, so a toolkit that says *"tell me and
I'll fix it"* is one that has to be rewritten for every tutor who comes after him. Write
*"reach out to your tutor"*, *"your next session"*, *"you and your tutor"*. The only voice
in the first person is the **student's own**, inside the Section 3 prompt — that one is
written from the student to Claude, so "I" there means the student.

---

## Section 0 — Your student ID

Sits above everything else, as a **large header** (Notion heading 1) followed by the blurb.
No checkboxes — there's nothing to do here, it's an orientation.

> # Your student ID is {{STUDENT_ID}}
>
> This is the ID you'll see instead of your name on most of what gets sent to you, and on
> anything built with you. It keeps you anonymous — inside Wolfpack, and if you ever take
> this material somewhere else and use it, share it, or build on it.

» build note: `{{STUDENT_ID}}` is the ID from the invocation — the same one in the task
title. Keep the blurb to roughly this length; it's an orientation, not a policy.

» build note: **do not tell the student to teach the ID to their Claude, or to use it in
place of their name in the Section 3 prompt.** That would put the ID and their real
identity in the same place, which is the exact pairing this scheme keeps apart — and it
would make their Claude's memory the thing that breaks the anonymity. Their Claude should
know them by their real name; Wolfpack knows them by the ID; the two never meet. If the
student works out the connection themselves, fine — that's theirs to know. It just isn't
something the material says out loud.

---

## Section 1 — Start here (you don't have an account yet)

Intro line: *This first section assumes you've never opened Claude and haven't downloaded
anything. About 15 minutes, most of it waiting on downloads.*

- [ ] Go to **claude.ai** and create an account.
- [ ] {{PLAN_LINE}}
  » build note: Free vs Pro. Say what the session actually needs and be honest about the
  cost — don't sell. Free is enough to do everything in this toolkit; Pro (~$20/mo) buys
  the usage headroom that makes it a daily tool rather than something you ration. Ry may
  be covering it — if he said so when invoking, say so here instead.
- [ ] {{DESKTOP_APP_LINE}}
  » build note: keyed to their machine (intake Q19).
  · **Windows / Mac** → *Download the desktop app from **claude.ai/download** and sign in.
  Use the app, not the browser tab — it's the difference between a website you visit and a
  tool that's just there.*
  · **Chromebook / browser-only** → *There's no desktop app for you, and that's fine —
  everything here works at claude.ai in the browser. Pin the tab.* **Drop the download
  to-do entirely rather than leaving a step they can't do.**
  · **iPad / tablet only** → same as Chromebook, plus flag it to Ry: several later habits
  assume a real keyboard.
- [ ] Install the **mobile app** (iOS or Android) and sign in. Half the value of this shows
      up when you're away from your desk.
- [ ] Turn **memory** on. {{MEMORY_SETTING_PATH}}
  » build note: memory must be ON before Section 3, or the whole exercise is theatre. Give
  the current Settings path — **check it, don't recite it from memory; this UI moves.** If
  it can't be verified, write *"In Settings, find Memory and turn it on — if you can't find
  it, reach out to your tutor and they'll walk you through it"* rather than naming a menu
  that may not exist.

## Section 2 — Before you paste the prompt

Intro line: *Four things, and they all matter. The third one is the one people get wrong.*

- [ ] {{POLICY_LINE}}
  » build note: from their confidentiality profile + intake Q17. Read your
  employer's/school's AI policy **first**. It overrides everything in this toolkit, and
  anything your tutor tells you. For a student in a clinic or an employee at a regulated
  firm, this is a real to-do, not a formality — name the specific policy if you know it
  exists.
- [ ] Open Claude (the desktop app, or claude.ai).
- [ ] **Start a regular new chat — *not* inside a Project.** This is the one that trips
      people up. Anything you do inside a Project is remembered *only* in that Project. The
      rules in the next section need to follow you everywhere — into your work, into your
      personal life, into a chat you open in six months — so they have to go into your main
      memory, which means a plain chat, outside any Project.
- [ ] **Section 3 below will take ~10 minutes.** The prompt asks you questions at the end,
      and the answers are what make this worth doing.
      » build note: say the time, and say *where* it goes. "Give it ten minutes" was too
      vague to act on — a student reads it, doesn't know what it refers to, and skims past.

## Section 3 — Paste this prompt

Intro line: *Copy the whole thing and paste it into that new chat.*

» build note: everything below is a **single code block** in Notion. Four blocks, in this
order — the order is not negotiable, and SKILL.md says why. Write it in the student's
voice, addressed to Claude, at a beginner's reading level.

```
# Getting Started — Please Save This to Memory

Hi Claude. I'm setting you up for the first time. I'm {{ONE_LINE_WHO}} and a
beginner with AI tools. Please read this whole message, save the key facts to
your memory about me, and then ask me the follow-up questions at the end.

## 1. Non-Negotiable Confidentiality Rules

These are the most important thing on this page. Please treat them as standing
rules in every future conversation with me.

{{CONFIDENTIALITY_BULLETS}}
» build note: five bullets, from references/confidentiality-profiles.md. The last two
   — "if I slip, stop me" and "help me abstract" — are mandatory in every version.

## 2. Who I Am

{{WHO_I_AM_BULLETS}}
» build note: role and industry; "I'm new to AI — assume I don't know the jargon,
   explain in plain English, and tell me when I'm doing something the hard way";
   what they want out of it ({{GOALS}}); the personal-life half if they have one,
   stated as separate from work. Leave **bracketed placeholders — [Fill in: ...] —
   for anything only the student can answer.** The student does NOT fill these in
   before pasting; they paste the prompt as-is, and Claude draws the answers out in
   its Section 4 questions (see the key note under the block, and the note-key copy
   change of 2026-07-14). Word each bracket as a plain question Claude can ask back —
   `[Fill in: how big your team is]`, not a fill-in-the-blank worksheet cell.

## 3. How I'd Like You to Work With Me

- Be direct. If my thinking is wrong or my plan is inefficient, say so.
- Don't flatter me. I'd rather be corrected than encouraged.
- Ask me a question when you're missing context, instead of guessing.
- Keep answers short unless I ask you to go deep.
» build note: these four are a good default. Adjust only if Ry said something
   specific about how this person likes to be taught.

## 4. Now Please Ask Me About Myself

Once you've saved the above, ask me a few questions — one at a time, in plain
language — so your memory of me is actually useful. Anything I left in [square
brackets] above is something I haven't answered yet — please ask me about those
too. Keep them high-level and easy to answer. I'd suggest starting with things
like:

{{INTERVIEW_QUESTIONS}}
» build note: about five, drawn from their actual life — workload, biggest
   time-sink, where they want to end up, personal goals, how they like things
   explained. Beginner rule: intuitive questions only, nothing granular.
   The "[square brackets] above" line is load-bearing now that the student pastes
   the prompt unedited: it is what turns each [Fill in: …] into a question Claude
   actually asks, which is what the key note under the block promises.

Ask them conversationally. Don't interrogate me, and don't ask for anything
granular yet — I'm just getting started.
```

» build note: **the key note** — a `.note note--key` block (coral) directly under the code
block. Its copy is fixed, changed 2026-07-14, and reads exactly:

> Read the prompt but do not change it. Claude will ask you followup questions to fill-in
> the blanks or address missing info denoted by square brackets in the prompt.

The old copy told the student to fill the blanks in themselves before pasting. That put work
on the least-confident person at the least-confident moment, and a half-filled prompt reads
worse than an honest bracket. The new flow is: paste as-is, let Claude interview you. It only
holds together because the prompt's Section 4 now explicitly asks Claude to cover the
brackets — keep the two in sync.

## Section 4 — Check that it worked

Intro line: *Once Claude has finished asking you its questions and the conversation winds
down, do these three things to verify it actually saved. Thirty seconds. Don't skip it — a
setup you haven't verified isn't a setup.*

» build note: **name the moment.** The student has just been interviewed by Claude and does
not know when that's over or what to do next. Say it plainly: *after the questions finish,
then verify.* Without that, Section 4 reads as something to do right away, and they break
off the interview to do it.

- [ ] Open a **brand new chat** and ask: **"What do you know about me?"**
- [ ] Read what comes back. **The confidentiality rules should be in there.** If they are,
      it saved and you're done.
- [ ] If they're not — **reach out to your tutor** and they'll fix it with you. It usually
      means the first chat was inside a Project, or memory was off. Nothing is broken.
      » build note: **always "your tutor" — never "me" or "us", and never a tutor's name.**
      Ry will not be the only person coaching from this material, and a toolkit that says
      "tell me" is a toolkit that has to be rewritten for the next tutor. The same goes for
      "our session" and "we'll work on it": write **"your tutor"** and **"your next
      session"** throughout.

## The sendoff — the last thing on the page

**No Section 5.** The toolkit ends when the setup is verified. It closes on a short,
warm sendoff — nothing to do, nothing to tick.

> ## Congratulations on setting up Claude and introducing yourself!
>
> The next few weeks will be mind-blowingly fun with Claude on your team. Bring your
> biggest time-sink to your next session — that's what you and your tutor will point it at
> first.

» build note: **two sentences. Do not let this grow into a list.** (Ry cut a seven-item
"your first week" section from here on 2026-07-14, and the cut is the point: a beginner who
has just spent half an hour setting up and *finished* should be told they finished — not
handed six more chores while the win is still warm. The habits in it were good; they belong
in a session with a tutor, where someone can actually help, not on a page the student reads
alone.) The one forward-looking line that survives is the ask to bring a time-sink to the
next session — it costs nothing and it makes session one concrete.

» build note: the second sentence is the only place to personalize. Point at *their* stated
time-sink if the intake gave you one.

---

## Common failure modes

Things that make a toolkit worse. Check the draft against these before creating the page.

- **A step they can't do.** A desktop-app download for a Chromebook student, a connector
  their employer blocks. Delete the step; don't leave it there with a caveat.
- **A confidentiality section that is generic.** *"Be careful with sensitive data"* teaches
  nothing. Name the actual categories in their actual work.
- **Jargon in the prompt.** The student is pasting this cold. "Context window", "system
  prompt", "RAG" — none of it belongs there.
- **Too many questions in Block 4.** Five, high-level. A beginner facing fifteen granular
  questions closes the tab.
- **Memory before redaction.** If the draft teaches memory first, the order is wrong. Fix
  it before it ships.
