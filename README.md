# claude-toolkit | Created: 2026-12-19 | Owner: Alessandro Napoli

Skill per Claude Code, strumenti da riga di comando e server MCP che usiamo ogni giorno e che possono servire anche ad altri. Repo **privato** `Sandrox2/claude-toolkit`, nato il 19/12/2026 (Ale: «solo skill e mcp, cose che potrebbero essere utili ad altri»).

**Non è una copia.** È la cartella `_system` del vault vista da git: i file sono quelli veri, la storia git sta in `~/.ale/git/claude-toolkit.git`, fuori dal vault. Entra solo ciò che è elencato in `~/.ale/git/claude-toolkit.git/info/exclude`. Per aggiornare: `toolkit status`, poi `toolkit salva "messaggio"`, che si ferma se trova qualcosa che somiglia a una chiave. Restano fuori Hermes, Leo, i dati del vault e i file `.env`.

## Skill (`skills/`)

| Skill | Cosa fa | Serve | Per altri |
|---|---|---|---|
| `voli` | Cerca voli come Skyscanner: aeroporti vicini, date flessibili, migliore, più economico, più veloce | MCP Kiwi | così com'è |
| `faber-prompt` | Trasforma una richiesta confusa in un prompt per Claude Fable 5 | niente | togliere il contesto di Lemons |
| `no-ai-slop` | Rende un testo più umano e diretto, o dice se sembra scritto da un'AI | niente | togliere il paragrafo su Lemons |
| `calendar-meet-lemons` | Evento su Google Calendar con link Meet e invito agli ospiti | `tools/gcal.py` | nome del calendario e account come parametri |
| `drive-lemons` | Fogli, Documenti e file su Drive, cella per cella | `tools/gdrive_cli.py`, `tools/gsuite_cli.py` | togliere fogli ed esempi di Lemons |
| `email-drafts-lemons` | Cerca la posta in locale e prepara solo bozze, mai invii | `tools/findmail.py`, `draft_*.py`, `stile_bozza.py`, `firma_mail.py`, mbsync e notmuch | togliere lo stile di Ale e le caselle di Lemons |
| `make-pdf-lemons` | Markdown in PDF con template (documento, contratto, lettera) | `tools/lemons-docs/` (pandoc, WeasyPrint) | un tema neutro al posto del brand Lemons |
| `make-slides-lemons` | Deck HTML in PDF con Chromium | `tools/lemons-slides/` | un tema di esempio |
| `jev-decisions-lemons` | Decisioni veloci con Jev (TypeSafe) e uso del browser con jev-browser | `tools/jev_query.py`, MCP jev-browser | da dividere in due: decisioni e browser |
| `ricerca-treg` | Ricerca web e dati esterni con treg, scegliendo lo strumento e il prezzo | `current/TREG.md`, `current/TREG_CATALOGO.md`, `tools/treg_catalogo.py` | una mappa di esempio |
| `parliamo` | Risposte lette ad alta voce con ElevenLabs | `tools/comandi/megamac/tts_*.py`, un hook Stop | togliere id della voce e percorsi |

## Strumenti (`tools/`)

1. `guardia_leggi.py`: hook PreToolUse di Claude Code che applica regole fisse prima di ogni chiamata (niente invii di posta, Notion in sola lettura, niente pubblicazioni sui social, chiede prima di cancellare eventi). Un buon punto di partenza per chi vuole regole che Claude non può dimenticare.
2. `sessioni_log.py`: registro delle sessioni di Claude Code (data, prima richiesta, file scritti, id per `claude --resume`).
3. `mcp_env.sh`: avvia un server MCP con le sole chiavi che gli servono, lette da un `.env` (mai negli argomenti visibili in `ps`).
4. `jev_query.py` e `comandi/comuni/jev`: domande tipizzate a Jev, anche a gruppi da un file JSONL.
5. Posta, calendario, Drive, PDF e slide: quelli elencati nella tabella delle skill.
6. `comandi/megamac/toolkit`: il comando di questo repo.

## Server MCP

**Fatti da noi**
1. `voce` e `mani`: conversazione a voce con Claude Code e uso delle app del Mac (Cua Driver con un manifest che limita app e strumenti, blocco dei passi che non si annullano). Repo pubblico `Sandrox2/deus-ex-machina`.
2. `jev-browser`: browser guidato da Claude con Jev per leggere e filtrare; la nostra versione ha un profilo Chrome suo, azioni in blocco, liste filtrate con una domanda, blocco dei passi che non si annullano, limiti per LinkedIn. Repo privato `Sandrox2/jev-browser` (branch `lemons`), fork di `Ying-Kai-Liao/jev-browser` (MIT).

**Di altri, che usiamo** (al 19/12/2026)
1. `notion` (`@notionhq/notion-mcp-server`, in sola lettura per regola), `linear` (`mcp.linear.app`), `granola` (`mcp.granola.ai`), `treg` (`treg.to`), `kiwi` (`mcp.kiwi.com`).
2. Spenti ma ancora configurati: `hunter`, `rea`, `crunchbase`, `higgsfield`, `firecrawl`, `tavily`, `puppeteer`.

## Prima di renderlo pubblico

Oggi dentro ci sono nomi, indirizzi email e brand di Lemons, lo stile di scrittura di Ale e percorsi del vault. Per ogni skill la colonna «Per altri» dice cosa togliere.

## Changelog

- 2026-12-19 19:36 — Creato (Claude Code): 11 skill, 15 strumenti, questo README.
