---
name: discovery-call
description: Prepare for and debrief client discovery calls as a Solutions Engineer. Before a call, builds an agenda and a tailored list of questions; after a call, turns rough notes or a transcript into a structured summary with requirements, technical setup, risks, open questions and next steps. Use when the user says things like "prepare my call with X", "I have a discovery call tomorrow", "here are my notes from the call", "summarise this call".
---

# Discovery call

Two modes. Pick from the request; ask only if it's unclear whether the call has happened yet.

Product knowledge comes from the user's notes at `~/.claude/skills/product-notes/notes/` (start with `INDEX.md`). Use them to tailor questions and to flag where a requirement may or may not fit. If the notes don't cover something, say so rather than guessing how the product works.

## Mode 1: prepare (before the call)

1. Gather what's known: client name, industry, country/markets, use case, who's attending, what the call is for. Ask for whatever's missing that matters; don't block on details the user doesn't have.
2. Produce:
   - **Call goal** in one sentence.
   - **Agenda** for the stated length (default 30 min), with rough timings.
   - **Questions**, picked from [questions.md](questions.md) and adapted to this client. 8–12 is the target, the most important first; mark the 3 must-ask ones with ⭐.
   - **What to have ready**: demo, docs or examples worth bringing, based on the notes.
   - **Watch-outs**: likely objections or risks for this industry or use case.
3. Keep it to one screen. It's a prep sheet, not a report.

## Mode 2: debrief (after the call)

1. Take the user's notes or transcript as they are; don't ask them to tidy up first.
2. Produce this structure, leaving out sections with nothing in them:

   ```
   ## <Client>: discovery call, <date>
   **Attendees:** ...
   **Summary:** 2–3 sentences on what they want and why.

   ### Business context
   ### Current setup and pain points
   ### Requirements
   - Must have / nice to have, one per line
   ### Technical environment
   ### Volumes and timeline
   ### Decision process
   ### Risks and open questions
   ### Next steps
   - [ ] Action — owner — due date
   ```

3. Only write what's in the notes. If a key area (volumes, timeline, decision maker) wasn't covered, list it under **Risks and open questions** as something to ask next time.
4. Where a requirement relates to something in the product notes, add a short note on fit, citing the notes file. If the fit is unclear, say it needs checking.
5. End by offering, in one line, to write the follow-up email (the follow-up-email skill) and to save the summary as a file.

## Saving

Only save when the user asks. Save to `discovery/<client>-<YYYY-MM-DD>.md` in the current working folder unless the user names another place. Client details never go into the product notes.
