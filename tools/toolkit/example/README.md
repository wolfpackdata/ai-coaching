# Worked example — a Beginner AI Toolkit, end to end

A complete, real-looking toolkit built for a student who does not exist. Open
**[beginner-toolkit-R000000.html](beginner-toolkit-R000000.html)** in any browser — it's
the finished artifact, exactly as a student would receive it.

| File | What it is |
|---|---|
| [intake-R000000.md](intake-R000000.md) | The **input** — a fabricated intake-form submission, and a section explaining how it routes |
| [beginner-toolkit.body.html](beginner-toolkit.body.html) | The **source** — the HTML fragment holding the six sections |
| [beginner-toolkit-R000000.html](beginner-toolkit-R000000.html) | The **output** — one self-contained file, ~515 KB, no network needed |

Re-render it after editing the fragment:

```
python tools/make-toolkit-page.py --id R000000 --body tools/toolkit/example/beginner-toolkit.body.html
```

## The student is Bender, from *Futurama*

Fictional, deliberately. Two reasons.

**It is safe to show.** This example is meant to be handed to prospective students, shown
on a call, or pasted into a pitch — and it contains no real person's information, so it can
go anywhere without a redaction pass. A worked example built from a real student's intake
could not.

**`R000000` can never collide with a real student.** Student IDs are a last-name initial
plus a **six-digit global enrollment counter**, and that counter starts at `000001`. There
is no zeroth student and there never will be, so the example ID is permanently reserved by
arithmetic rather than by convention. (See the anonymity rule in the repo's
[CLAUDE.md](../../../CLAUDE.md).)

## What it demonstrates — beyond being funny

The comedy is doing real work here. Bender was chosen because he is the cleanest possible
illustration of the most useful pattern the intake form catches.

**The confidence gap.** He rated his AI confidence **5 out of 5** — *"I teach other
people"* — and the most advanced thing he has actually done with AI is *ask it a question*.
That is a four-rung gap between what he believes and what he has done, and
[the intake plan](../../../planning/intake-form-plan.md) §3 keeps Q15 alongside Q14
precisely to catch it: *low behavior + high confidence means session one needs a gentle
reality check.* He is made of computers and has concluded from that he is good at using
one. The toolkit says so, in the one place it can land without making him defensive — a
quiet `.note`, after the setup steps, not before them.

**A confidentiality profile with no regulator.** He isn't a lawyer or a doctor. He works at
a delivery company, which means customer manifests — names, addresses, contents — and an
employment agreement. This is the **corporate / under-NDA** profile from
[confidentiality-profiles.md](../../../.claude/skills/student-beginner-toolkit/references/confidentiality-profiles.md),
and it's the one most students actually land in. It is deliberately *not* the exotic case.

**"Don't help me do anything I shouldn't."** His prompt carries a sixth confidentiality
bullet the other profiles don't need. It's a joke about Bender, and it is also a real line
worth having: *I'd rather have you as a brake than an accomplice.*

**A time-sink an AI cannot touch.** He bends girders. No AI is going to bend a girder. So
the toolkit points him at the manifests, scheduling, invoices, and follow-up email
*surrounding* the bending — which, on his own intake numbers, is most of his week. Plenty of
real students arrive with a physical or unautomatable core task and conclude AI has nothing
for them. It's a useful thing for an example to answer.

## What it is not

Not a template to copy. Every toolkit is written for one student from their own intake —
that's the entire point of the skill
([SKILL.md](../../../.claude/skills/student-beginner-toolkit/SKILL.md)). This shows the
*shape*, the voice, and how far the personalization goes. Lifting Bender's confidentiality
rules onto a nurse would be worse than writing nothing.

The jokes are also calibrated to Bender. A real student's toolkit is warm and plain, not
comic — nobody wants to be roasted by their onboarding document. **The one thing worth
stealing is the tone of the reality check**: direct, once, and immediately followed by why
it doesn't matter much.
