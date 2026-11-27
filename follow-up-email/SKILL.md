---
name: follow-up-email
description: Write a follow-up email after a client meeting or call, from the user's notes, a transcript, or a discovery-call summary. Recaps what was discussed, lists key dates (next meeting, go-live, other milestones) and agreed next steps with owners and dates, and asks for anything still needed. Use when the user says things like "write the follow-up", "draft an email after my call with X", "send them a recap".
---

# Follow-up email

Write a follow-up email that the user can send after a meeting.

## Inputs

- **Content:** the user's notes, a transcript, or a discovery-call summary from earlier in the conversation. Use only what's in them.
- **Recipient(s) and tone:** ask if unclear. Default: the client contact(s), friendly and professional.
- **Language:** the one the user asks for; otherwise the language the meeting was held in, if known; otherwise the language of the request.
- **Sender:** name, role and company from `~/.claude/skills/self-introduction/about-me.md` (use the short name). If the file isn't there, leave `[Your name]`, `[Role]` and `[Company]` placeholders.
- **Product facts:** if the email needs to state anything about the product, take it from `~/.claude/skills/product-notes/notes/`. If it's not in the notes, leave a `[to confirm: ...]` placeholder instead of guessing.

## Structure

```
Subject: <Client> × <Company>: recap and next steps (<date or topic>)

Hi <name>,

<1 line of thanks, specific to the meeting.>

<Recap: 2–4 bullets with what they need and what was agreed. Their words, not a sales pitch.>

Key dates:
- Next meeting: <date, time and topic>
- Go-live: <target date>
- <Other milestone from the notes, e.g. sandbox ready, integration start, contract signature, pilot> : <date>

Next steps:
- <Action> — <owner> — <date>
- ...

<What you need from them, if anything, as a clear ask.>

<Short closing line.>

<Sender name>
<Role>, <Company>
```

## Rules

- Short: aim for under 200 words. It should be readable on a phone.
- Key dates: always include the next meeting and the go-live lines, with `[date?]` if the notes don't give one. Add other milestones only if the notes mention them, in chronological order. Keep the client's own wording for vague dates ("Q1 2027", "end of March"); don't turn them into exact days.
- Every next step has an owner. If the notes don't say who or when, use `[owner?]` or `[date?]` so the user notices before sending.
- No internal details: pricing discussions, internal opinions about the client, or anything the notes mark as internal stay out.
- Don't promise features, timelines or prices that aren't in the notes.
- Write the draft only. Never send it. After the draft, offer in one line a shorter or more formal version, or a version for an internal audience.
