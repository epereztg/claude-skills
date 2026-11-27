---
name: self-introduction
description: Write an introduction of the user (a short spoken intro, a Slack or Teams hello, an email, a LinkedIn "About" section, or an interview "tell me about yourself" answer), fitted to the audience and length asked for. Use when the user asks to introduce or present themselves, e.g. "introduce me to the team", "write my intro for the kickoff call", "help me present myself", "draft my bio".
---

# Self-introduction

Write an introduction of the user using only the facts in `about-me.md` (in this skill's folder).

## Steps

1. Read `about-me.md`. If it doesn't exist, copy [about-me.example.md](about-me.example.md) to `about-me.md` and ask the user to fill it in (or to tell you the values so you can fill it in). If it still has `[placeholder]` fields that this intro needs, ask the user to fill them in (or tell you the values) before writing. Never make up facts about the user.
2. Work out the context from the request. Ask only if it's unclear:
   - **Audience:** new team, manager, client, recruiter, wider company, etc.
   - **Channel:** spoken, chat message, email, LinkedIn, or slide.
   - **Length:** use the defaults below unless the user gives one.
3. Pick the 2–4 facts that matter most to that audience and leave the rest out. A client cares about how you can help them; a new team cares about your role, what you'll work on and a personal touch.
4. Write in the first person, in the tone set in `about-me.md`, in the language the user asks for (default: the language of the request).
5. Give one version, then offer a shorter, longer or more formal one in a single line.

## Default lengths by channel

| Channel | Length | Notes |
|---|---|---|
| Spoken (meeting, call) | 20–30 seconds, about 60–80 words | Short sentences, easy to say aloud. No lists. |
| Slack / Teams message | 2–4 sentences | Friendly, can end with a light question or an invitation to connect. Use emoji as `about-me.md` says (none if it says no; 1–3 if yes). |
| Email | 1 short paragraph plus a closing line | Include why you're writing and a clear next step. |
| LinkedIn "About" | 150–250 words | Third paragraph can list focus areas. Mention what you're looking for, if `about-me.md` says. |
| Interview "tell me about yourself" | About 1–2 minutes spoken | Past → present → why this role. End with what you'd bring. |
| Slide / bio | 2–3 sentences, third person | Only format written in the third person. |

## Things to avoid

- Clichés like "passionate", "results-driven" or "team player" unless backed by a concrete example.
- Listing every job or skill. An intro is a hook, not a CV.
- Sharing anything marked private in `about-me.md`.
