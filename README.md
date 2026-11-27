# Claude skills for Solutions Engineers

A small set of [Claude Code skills](https://docs.claude.com/en/docs/claude-code/skills) I use in my day-to-day work as a Solutions Engineer: preparing client calls, writing follow-ups, keeping product notes and checking documentation.

Each skill is a folder with a `SKILL.md`. Claude reads the `description` to decide when to use it, then follows the instructions in the body.

## Skills

| Skill | What it does | Try saying |
|---|---|---|
| [discovery-call](discovery-call/) | Prep sheet before a client call (goal, agenda, tailored questions, watch-outs) and a structured debrief after it (requirements, tech setup, risks, next steps) | *"Prepare my call with Acme tomorrow"* · *"Here are my notes from the call"* |
| [follow-up-email](follow-up-email/) | Drafts the post-meeting email: recap, key dates, next steps with owners, open asks. Never sends it | *"Write the follow-up for Acme"* |
| [product-notes](product-notes/) | A personal Markdown knowledge base: saves what you learn and answers questions from it, citing the file | *"Save this: webhooks retry 3 times"* · *"What do my notes say about sandbox?"* |
| [self-introduction](self-introduction/) | Writes your intro for a meeting, Slack, email, LinkedIn or an interview, from facts in `about-me.md` | *"Introduce me to the new team on Slack"* |
| [docs-link-check](docs-link-check/) | Crawls a docs site and reports internal links that end in a 404, including redirects to a 404 and missing `#anchors`. Python standard library only | *"Check https://docs.example.com/docs for broken links"* |

The skills work together: `discovery-call` and `follow-up-email` read your product notes, and `follow-up-email` signs with the name, role and company in `self-introduction/about-me.md`.

## Install

Clone the repo and link the skills you want into `~/.claude/skills/`, so they're available in every project:

```bash
git clone https://github.com/epereztg/claude-skills.git
cd claude-skills
for s in */; do ln -s "$PWD/${s%/}" ~/.claude/skills/; done
```

Then start a new Claude Code session. You can also run a skill directly with `/<skill-name>`.

## Make them yours

- **`self-introduction/about-me.md`:** copy `about-me.example.md` to `about-me.md` and fill it in. Claude will offer to do this the first time.
- **`discovery-call/questions.md`:** adapt the question bank to your product and industry.
- **`product-notes/notes/`:** starts empty and fills up as you tell Claude what you learn.

Your `about-me.md` and your notes are in `.gitignore`, so personal details and product knowledge stay on your machine.

## Privacy

The skills are written to keep client data out of shared places: product notes never store client names, credentials or anything marked confidential, and follow-up emails are drafts only.

## License

[MIT](LICENSE)
