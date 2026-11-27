---
name: product-notes
description: Keep and search the user's personal knowledge base about the products they work with (features, flows, APIs, SDKs, webhooks, compliance, FAQs). Use when the user wants to save something they learned ("save this", "add to my notes", "I learned that...", pasting training notes or docs) or asks a product question that their notes may answer ("what do my notes say about...", "how does X work?"). Other skills (discovery-call, follow-up-email) read these notes too.
---

# Product notes

A knowledge base of what the user has learned, stored as Markdown files in [notes/](notes/). Start from `notes/INDEX.md`, which lists every topic file.

If `notes/INDEX.md` doesn't exist yet, create it with a `# Notes index` heading, and create `notes/open-questions.md` with an `# Open questions` heading. Topic files are added as they're needed.

## Mode 1: save something new

Use when the user shares new information (pasted text, training notes, a summary of a call, a single fact).

1. Read `notes/INDEX.md` and pick the topic file the information belongs in. If none fits, create a new one (lowercase-hyphen name, e.g. `notes/webhooks.md`) and add it to the index with a one-line description.
2. Read that topic file and add the information under the right heading:
   - Rewrite it as short, clear bullet points. Keep exact values (endpoint names, field names, status codes, limits) word for word.
   - If it updates or contradicts an existing note, replace the old note and say so in your reply. Don't keep two versions.
   - End each new bullet with its source and date, e.g. `(source: onboarding training, 2026-11-26)`. If the user doesn't say the source, use `(source: me, <date>)`.
   - If the user isn't sure something is right, add `⚠️ to verify` and also add the question to `notes/open-questions.md`.
3. Reply with one or two lines: what you saved and in which file. Don't repeat the whole note.

## Mode 2: answer a question

1. Read `notes/INDEX.md`, then the topic files that look relevant.
2. Answer from the notes only, and say which file the answer came from.
3. If the notes don't cover it, say so plainly. You may add what you know in general, clearly labelled as not from the notes and possibly not how this product does it. Offer to add the question to `notes/open-questions.md`.

## Mode 3: review

When the user asks what they've learned or what's missing, summarise the topic files in a few lines each and list everything in `notes/open-questions.md`.

## Rules

- Never store client names or personal data, credentials, API keys, or anything the user marks confidential. If pasted text contains them, leave them out and say so.
- Keep notes about the product, not about specific clients. Client details belong in discovery-call output.
- Keep files short and scannable: headings and bullets, no long paragraphs.
