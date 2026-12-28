<!-- Vault: claude-toolkit | Created: 2026-12-19 | Owner: Alessandro Napoli. This file is the README of the private repo Sandrox2/claude-toolkit and lives in ~/ceo-vault/_system. -->
# Claude Toolkit

**The skills, tools and guardrails that let Claude Code run a founder's workday.**

Claude Code can do anything a terminal can. Out of the box it does not know where your mail lives, which calendar counts, how your documents should look or which actions must never happen without you. And the rules you write in `CLAUDE.md` are only text: the model usually follows them, but nothing enforces them.

This toolkit is what grew out of three months of running a medtech startup from Claude Code. **Skills** teach Claude when and how to do a job. Small **command-line tools** do the job without a browser. An **MCP setup** gives each server only the keys it needs. A **guard** turns the rules that matter into checks that run before every tool call.

Skills and messages are in **Italian**. The examples below come with an English translation.

[Skills](skills/) · [Tools](tools/) · [MCP servers](#mcp-servers) · [Voce and Mani, the voice and hands](https://github.com/Sandrox2/deus-ex-machina)

## What is inside

**20 skills. Updated 28 December 2026.**

| Component | What it does | Technology |
|---|---|---|
| 🛡️ [Guard](tools/guardia_leggi.py) | Stops or asks before the actions that must not happen by mistake | Claude Code PreToolUse hook |
| ✉️ [Mail](skills/email-drafts-lemons/) | Finds mail in a local copy of every mailbox and writes replies as drafts only | notmuch, mbsync, himalaya |
| 📅 [Calendar](skills/calendar-meet-lemons/) | Creates events with a Meet link and invites | Google Calendar API |
| 📊 [Drive](skills/drive-lemons/) | Reads and fills Sheets and Docs cell by cell, never re-uploading a whole file | Google Drive, Sheets and Docs APIs |
| 📄 [Documents](skills/make-pdf-lemons/) and [decks](skills/make-slides-lemons/) | Markdown to branded PDF, HTML to slide decks | pandoc, WeasyPrint, Chromium |
| ⚡ [Jev](skills/jev-decisions-lemons/) | Fast typed decisions (yes or no, one of N, a score) over many items | TypeSafe Jev |
| 🔎 [Research](skills/ricerca-treg/) | Picks the right paid data source for a question and checks the price first | treg |
| ✈️ [Flights](skills/voli/) | Searches flights like Skyscanner, with nearby airports and flexible dates | Kiwi.com MCP |
| ✍️ [Writing](skills/no-ai-slop/) and [prompts](skills/faber-prompt/) | Makes a draft sound human; turns a messy request into a prompt for a top model | Claude |
| 🧭 [Search](skills/cerca/) | Looks everywhere (files, mail, calls, calendar, issues) before saying something is missing | local index, MCP |
| 🗂️ [Memory](skills/ricorda/) and [vault](skills/vault/) | Writes each fact once, in its place, and keeps the knowledge folder tidy | Markdown |
| 📥 [Sync](skills/giro/) and [inbox](skills/inbound/) | Refreshes the status page and lists what needs a move | cron, Linear |
| 🤝 [Delegation](skills/agenti/) | Hands long jobs to background agents without stopping the chat | Hermes |
| 📈 [Work check](skills/check-lavoro/) | Crosses weeks of calendar, mail and sessions to find what is slipping | Python |
| 🖼️ [Whiteboard](skills/lavagna/) | Draws an explanation as a page in the browser | HTML |
| 💬 [Comment radar](skills/radar-commenti/) | Finds fresh posts worth answering and drafts comments, never publishes | treg |
| 🔧 [Improvement session](skills/sessione-miglioramento/) | Turns repeated feedback into rules | Claude |

**MCP servers give Claude tools. Skills teach Claude when to use them.** A skill here is a folder with a `SKILL.md` and, when it needs one, the script it calls lives in [`tools/`](tools/).

## Rules Claude cannot forget

A line in `CLAUDE.md` such as *“never send an email, only drafts”* is a request. The guard makes it a check. It runs before every Bash, file and Notion or treg call, also with permissions bypassed, and answers `deny` (the call does not run) or `ask` (the user confirms).

| Rule | Decision | What it catches |
|---|---|---|
| Keys | deny | Printing or copying a `.env` file |
| Signed files | deny | Writing over a signed contract |
| Mail | deny | Sending mail by any route: sendmail, msmtp, himalaya, smtplib, mail APIs |
| Publishing | deny | Posting or messaging on social networks |
| Notion | ask | Any write, saying whether the target is on the allowlist |
| Chats | ask | Touching WhatsApp or Telegram data |
| Calendar | ask | Deleting an event |

In its log since 30 November: **8 commands stopped** that would have printed a key file, **2 calendar deletions** confirmed first. The guard reads the shape of a command, not its effect: a script that reads the key file and prints it still passes. It is a net for common mistakes, not a safe. Any internal error lets the call through, so a broken guard never stops a session.

```json
"PreToolUse": [{
  "matcher": "^(Bash|Read|Grep|Write|Edit|NotebookEdit)$|^mcp__.*(otion|treg)",
  "hooks": [{ "type": "command", "command": "/usr/bin/python3 \"$HOME/ceo-vault/_system/tools/guardia_leggi.py\"" }]
}]
```

## Drafts, never sends

Every mailbox is mirrored to the Mac and indexed, so a search is local and takes no browser. Claude writes the reply as a draft in the right mailbox, with the right signature, after a mechanical style check. The human sends it from the mail app.

```text
   IMAP (3 mailboxes) ──mbsync──▶ local Maildir ──notmuch──▶ findmail.py
                                                                │
                                                     Claude reads the thread
                                                                │
                                  stile_bozza.py ◀── draft_reply.py / draft_write.py
                                                                │
                                                  Drafts folder ──▶ you press Send
```

*“Rispondi a Marco che giovedì va bene”* (“Tell Marco Thursday works”) ends as a draft in the right mailbox, never as a sent mail. A redone draft replaces the old one with `draft_delete.py`.

## Small decisions, thousands of times

Some choices are the same small question asked over and over: does this mail need a reply, how urgent is it, is this lead a fit. A large model reasoning about each one is slow and costly. [Jev](https://typesafe.ai) answers typed questions (yes or no as a probability, one of N options, a position on a described scale) in roughly half a second, and never writes free text.

**4,374 decisions logged since 23 September**: triage of mail and meeting notes, what can be deleted, what is new. `jev_query.py` takes one state or a JSONL batch run in parallel, trims states that are too long and logs every answer for review. Thresholds to start from: above 0.9 act, between 0.5 and 0.9 act and say so, below 0.5 the human decides.

## MCP servers

`mcp_env.sh` starts each server with only the keys it needs, read from one `.env` file. Keys never appear in the command line that `ps` shows.

**Built by us**

| Server | What it does | Where |
|---|---|---|
| `voce` | Talk to Claude Code and hear it answer | [deus-ex-machina](https://github.com/Sandrox2/deus-ex-machina) (public) |
| `mani` | Use the Mac's apps, limited by a manifest, stopping before any send, pay or delete | [deus-ex-machina](https://github.com/Sandrox2/deus-ex-machina) (public) |
| `jev-browser` | A browser Claude drives, with Jev to read and filter: our fork adds its own Chrome profile, several actions per call, lists filtered by a question, a stop before irreversible clicks and LinkedIn limits | [Sandrox2/jev-browser](https://github.com/Sandrox2/jev-browser) (private), fork of [Ying-Kai-Liao/jev-browser](https://github.com/Ying-Kai-Liao/jev-browser) |

Measured on our fork: a 12-field form went **from 28 calls to 2**; reading a long page against a question **from about 9 s to 1.4 s**.

**From others, in daily use**: Notion (read-only by rule), Linear, Granola, treg, Kiwi.com.

## Try a skill

The tools expect this repository at `~/ceo-vault/_system` and keys in `~/ceo-vault/_system/.env`. A skill with no script, such as `voli`, `no-ai-slop` or `faber-prompt`, works by itself:

```bash
git clone https://github.com/Sandrox2/claude-toolkit.git
mkdir -p ~/.claude/skills
cp -R claude-toolkit/skills/voli ~/.claude/skills/
```

Start a new Claude Code session and ask *“Cerca un volo da Firenze a Palermo a febbraio”* (“Find a flight from Florence to Palermo in February”). For the others, read the skill's `SKILL.md`: it names the tools it needs and the services they talk to.

## Skills and plugins from others

Used here too, written by other people. They are not copied into this repository: install each one from its author.

| Name | What it does | Install |
|---|---|---|
| [caveman](https://github.com/JuliusBrussee/caveman) | Very short answers, far fewer tokens | `claude plugin marketplace add JuliusBrussee/caveman` then `claude plugin install caveman@caveman` |
| [i-have-adhd](https://github.com/ayghri/i-have-adhd) | Answers that start with the next action | `npx skills add ayghri/i-have-adhd` |
| [no-ai-slop](https://github.com/petergyang/no-ai-slop) | Makes a draft sound human (also copied in `skills/`) | `npx skills add petergyang/no-ai-slop` |
| [TypeSafe](https://github.com/typesafe-ai/skills) | How to build with Jev | `claude plugin marketplace add typesafe-ai/skills` then `claude plugin install typesafe@typesafe-ai` |
| [Hunter](https://github.com/hunter-io/claude-plugin) | Finds professional email addresses | `claude plugin marketplace add hunter-io/claude-plugin` then `claude plugin install hunter@hunter` |
| [Notion](https://github.com/anthropics/claude-plugins-official) | Notion from Claude Code | `claude plugin install Notion@claude-plugins-official` |
| [Firecrawl](https://github.com/firecrawl/skills) | Reads and crawls websites | `npx skills add firecrawl/skills` |
| [kami](https://github.com/tw93/kami) | Typeset documents | `npx skills add tw93/kami` |

## Repository map

```text
claude-toolkit/
├── skills/            # One folder per skill, each with SKILL.md
├── tools/
│   ├── guardia_leggi.py      # The guard
│   ├── findmail.py, draft_*.py, stile_bozza.py, firma_mail.py   # Mail
│   ├── gcal.py               # Calendar
│   ├── gdrive_cli.py, gsuite_cli.py, gdrive_auth.py             # Drive
│   ├── jev_query.py          # Jev
│   ├── treg_catalogo.py      # treg catalogue
│   ├── sessioni_log.py       # Registry of Claude Code sessions
│   ├── mcp_env.sh            # Keys for MCP servers
│   ├── lemons-docs/          # PDF engine and templates
│   ├── lemons-slides/        # Deck engine and brand
│   └── comandi/              # Small commands linked into ~/.local/bin
└── current/           # Maps the research skill reads
```

## How this repository is kept

It is a hand-picked snapshot of the working system, copied on the date above and checked for keys before the push. It does not update by itself. Some newer skills depend on services of the original setup (agents, status page, board) that are not included.

**Status** — Private. In daily use on one Mac. The skills still carry the names, addresses and brand of one company and the writing style of one person: each needs a cleanup before it can be public. No license has been selected.

<!-- Changelog
2026-12-19 19:36 Created (Claude Code).
2026-12-19 19:44 Rewritten in the style of the deus-ex-machina README (Ale: «descriviamolo più in stile GitHub»).
-->
