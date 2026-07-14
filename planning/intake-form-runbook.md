# Intake Form — Build & Deploy Runbook

**Companion to:** [intake-form-plan.md](intake-form-plan.md) (the *what* and *why*).
This is the *how*.
**Date:** 2026-07-13 · **Rewritten** for the GitHub Pages build (the Google Forms and Wix
versions of this runbook are gone; see §8 of the plan for why).

The form is a static page in its own public repo. The page itself is built and pushed by
Claude — nothing below is form-building. What's left is the three things that need *your*
credentials: the Notion token, the DNS record, and the Apps Script deploy.

Budget about 25 minutes, once.

---

## The shape of it

```
  [ intake.wolfstrategyllc.com ]        static page, GitHub Pages, holds no secrets
              │  POST (JSON)
              ▼
  [ Apps Script web app ]               holds the Notion token — Step 2
              │
              ├──▶ [ Notion database ]  AI Coaching for Professionals
              │                          → AI Coaching Intake Responses
              └──▶ [ Google Sheet ]     raw mirror, the safety net
```

Three things live outside the repo and must never enter it: the **Notion token**, the
**Apps Script deployment URL**, and the responses themselves.

> The deployment URL is not a secret in the cryptographic sense — the page has to know it, so
> anyone can read it. It's in the repo. But it *is* a public write endpoint, which is why the
> relay validates what it's given and the form carries a honeypot.

---

## Step 1 — The Notion integration (5 min)

The relay writes into Notion as an **internal integration**, not as you and not as Main.

1. Go to <https://www.notion.so/my-integrations> → **New integration**.
   - Name: **AI Coaching Intake**
   - Associated workspace: Wolfpack
   - Capabilities: **Insert content** only. It never needs to read, and it never needs to
     update. Give it the least it can do the job with.
2. Copy the **Internal Integration Secret**. It starts `ntn_`. This is the token.
   **Do not paste it into the repo, a commit, a Notion page, or this file.**
3. Open the **AI Coaching Intake Responses** database → **⋯** → **Connections** → add
   **AI Coaching Intake**.

   <https://www.notion.so/e60fbbb30ec8497ca4a801b2c35cf065>
   (It sits on the *AI Coaching for Professionals* product page. Its 32-character ID is
   that last chunk of the URL — that's the `NOTION_DATABASE_ID` for Step 2.)

   Without this connection the integration can see nothing, and the write fails with
   "object not found" — which reads like a bug and is actually a permissions gap.

---

## Step 2 — Deploy the relay (10 min)

1. [script.google.com](https://script.google.com) → **New project** → name it
   **AI Coaching Intake relay**.
2. Paste the whole of `relay/intake-relay.gs` from the **`ai-coaching-intake`** repo over
   `Code.gs`.
3. **Project Settings** (gear) → **Script Properties** → **Add script property**, twice:

   | Property | Value |
   |---|---|
   | `NOTION_TOKEN` | the `ntn_…` secret from Step 1 |
   | `NOTION_DATABASE_ID` | the AI Coaching Intake Responses database ID (in its URL — the 32-char hex chunk before the `?`) |

   Script Properties is the right home for these: they're server-side, they're not in the
   script body, and they don't travel if the script is ever shared.

4. **Deploy → New deployment → Web app**:
   - Execute as: **Me**
   - Who has access: **Anyone** ← required. The form is on another origin and the visitor is
     not signed into Google. "Anyone with a Google account" will silently 302 them to a login
     page and the submit will fail.
5. Copy the **web app URL** (`https://script.google.com/macros/s/…/exec`).
6. Send it to Claude, or paste it yourself into `ENDPOINT` at the top of `js/intake.js` in the
   `ai-coaching-intake` repo, and push.

**Re-deploying after any script edit:** *Deploy → Manage deployments → edit → Version: New
version.* Skipping this is the classic Apps Script trap — the code changes, the URL keeps
serving the old version, and you debug a ghost.

---

## Step 3 — Point the domain at it (one DNS record)

**Already done:** the repo exists, the page is pushed, GitHub Pages is enabled and has
built, and the `CNAME` file is committed — so GitHub already knows the site answers to
`intake.wolfstrategyllc.com`. `wolfpackdata.github.io/ai-coaching-intake` currently
redirects there.

**What's left is one record, and only you can add it.**

1. **In the GoDaddy DNS panel** for wolfstrategyllc.com —
   **My Products → wolfstrategyllc.com → DNS → Add New Record**:

   | Type | Name | Value | TTL |
   |---|---|---|---|
   | `CNAME` | `intake` | `wolfpackdata.github.io` | default (1 hour) |

   **GoDaddy, not Wix.** The domain's nameservers are `ns31`/`ns32.domaincontrol.com` —
   GoDaddy's — so GoDaddy is authoritative for DNS, *even though Wix serves the site
   itself* (the apex `A` record points at `185.230.63.107`, a Wix IP). Editing DNS in the
   Wix panel does nothing. Registrar and host are not the same thing, and this domain
   splits them.

   **Name is just `intake`** — not `intake.wolfstrategyllc.com`. GoDaddy appends the
   domain for you, so entering the full host silently creates
   `intake.wolfstrategyllc.com.wolfstrategyllc.com`.

   **Value is the bare hostname** (`wolfpackdata.github.io`) — the *user* domain, not the
   project path. GitHub routes to the right repo using the committed `CNAME` file.
   Pointing it at `wolfpackdata.github.io/ai-coaching-intake` is the common mistake and it
   will not work; a CNAME record takes a hostname, not a path.

   **Leave the existing apex `A` record alone.** That's the live wolfstrategyllc.com on
   Wix. Adding a subdomain doesn't touch it.

2. Once it resolves, tick **Enforce HTTPS** in the repo's Settings → Pages. GitHub issues
   the certificate automatically, but the tickbox stays greyed out until DNS resolves — up
   to an hour after that. Nothing is broken during the wait; the domain simply doesn't
   answer yet.

DNS propagation takes anywhere from ten minutes to a few hours.

---

## Step 4 — Test it end to end (5 min)

Not optional. Every part of this chain has failed for someone before.

- [ ] Load `intake.wolfstrategyllc.com` **on a phone.** That's where most of them will open it.
- [ ] Submit a real, complete test response.
- [ ] Confirm the row lands in the **Notion database**.
- [ ] Confirm the same row lands in the **Sheet mirror**.
- [ ] Delete both test rows.
- [ ] Submit with a required field empty — check the error is legible and the page doesn't
      lose what was already typed.

If the submit fails, the browser console tells you which half broke: a **CORS error** means the
Apps Script deployment isn't set to "Anyone"; a **200 with no Notion row** means the integration
isn't connected to the database (Step 1.3), and the Sheet mirror will have caught the response
anyway — which is precisely why it's there.

---

## Step 5 — Ship it

- [ ] Paste `https://intake.wolfstrategyllc.com` into the coaching email before send.
- [ ] Starter-material library (tier × track) — build reactively, only the cells the first wave
      actually lands in.

---

## Rotating the token

If the token ever leaks, or on any suspicion that it has: revoke the integration at
<https://www.notion.so/my-integrations>, create a new one, update `NOTION_TOKEN` in Script
Properties, and **re-deploy a new version**. Nothing in the repo changes — which is the whole
point of it never having been there.
