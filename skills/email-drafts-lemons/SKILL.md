---
name: email-drafts-lemons
description: Trova/leggi mail e crea bozze email di Alessandro (Lemons in the Room) in locale sul megamac (dal 29/11/2026) via findmail.py + draft_reply.py/draft_write.py (mai invio diretto). Usare per "rispondi a X", "trova mail di X", "scrivi una mail a X", "bozza per X". Il sistema non invia mai — solo bozze, Alessandro invia da Spark.
allowed-tools:
  - Bash
---

# email-drafts-lemons — trova mail + crea bozze (Aruba, in locale)

Consolida in un'unica procedura: ricerca/lettura mail (`findmail.py`, backend notmuch dal 29/07,
NON più IMAP live) + creazione bozza (`draft_reply.py`/`draft_write.py`, MIME raw via himalaya).
Script in `~/ceo-vault/_system/tools/`. **Dal 29/11/2026 la posta vive sul megamac** (Maildir in `~/ceo-vault/_system/MAILS/Maildir`, notmuch, himalaya senza SMTP), Tailscale non serve: `python3 …` diretto. Filip ne tiene una copia di riserva e gli stessi comandi valgono lì tali e quali (Hermes). `findmail` scarica da sola il nuovo prima di cercare (se l'ultimo scarico ha più di 5 minuti) e legge le mail dal file locale (0,1 s, non le segna come lette in Spark). Allegati (`--attach`): qualsiasi percorso locale.
**Nessuno invia mai.** Indice mail: `notmuch` su `~/ceo-vault/_system/MAILS/Maildir` (mirror mbsync di Aruba, sola lettura).

## Regola primaria (LAW)

"Rispondere a X" / "mandare una mail a X" da parte di Alessandro significa SEMPRE creare una
bozza, non inviare. Spark sincronizza `INBOX.Drafts`, Alessandro apre e clicca invia lui.

## Workflow — Reply a mail esistente

### Step 1 — Trova la mail

```bash
python3 ~/ceo-vault/_system/tools/findmail.py --open 'parole chiave'
```

One-shot: cerca (full-text su subject/from/to/body, notmuch) + apre il match più recente.
Stampa una riga `# REPLY WITH: draft_reply.py <ID> '<body>' [--folder F] [--account X]  [FOLDER:ID]`.

**Copia quell'ID/folder/account — NON ri-cercare.** Se serve un match diverso dal più recente,
usa la query senza `--open` per la lista, poi `--read <ID> --folder <F>` sul match scelto
(folder è obbligatorio: gli ID sono per-cartella, collidono tra cartelle).

Ricerca: senza `--account` `findmail.py` cerca in tutte e tre le caselle (personale, info, pec); le righe di info@ finiscono con `[--account info]`:
quell'`--account info` va passato anche a `--read` e a `draft_reply.py`. Colonna MSG `[n/tot]` e AUTORI: leggere tutti gli autori del thread, non solo il primo.

**Ale parla di una mail (regola 19/10):** prima `findmail.py --aggiorna "<parole>"` (scarica adesso in arrivo, inviate e archiviate delle tre caselle, poi cerca; dal 18/12 è l'unico modo di forzare lo scarico), poi ricerca larga: se le parole chiave non bastano, elencare le mail recenti (`notmuch search --sort=newest-first 'date:AAAA-MM-GG..'`) senza filtro sul mittente e ragionare su mittente, oggetto, orario, allegati. Un mittente con indirizzo compatto non esce con il nome (Martello = `cesareosantoro@lemonsintheroom.com`, nome mostrato "Niccolò"): usare l'indirizzo intero. Per una cosa legata a un fornitore (alloggio, hotel, fattura) provare anche nome e dominio del fornitore e il thread di chi ha organizzato: il dato può stare nel corpo di un'altra mail. Controllare anche le inviate: se ha scritto Ale per ultimo, il thread è "in attesa", non "da fare".

**Perimetro delle caselle:** in locale ci sono solo `personale` (alessandro@), `info` e `pec`. Le caselle private di Ale (Gmail, Live: ordini personali, acquisti online) stanno solo in Spark. Se dopo il refresh, le tre caselle e le inviate la mail non c'è, dirlo in due righe (dove si è guardato) e indicare che può stare lì: non è un motivo per fermarsi prima.

### Step 2 — Scrivi il body

- **Stile di Ale** (rifatto il 28/11/2026): prima di scrivere leggi `references/STILE_ALE.md` in questa cartella (il principio, il formato approvato, le regole con la data, cinque esempi battuti da lui) e guarda come Ale scriveva a quella persona. Una sua correzione a una bozza vale più della pagina: aggiornala.
- Lingua, trattini, testo dettato, saluti e chiusure: `references/STILE_ALE.md` (regole 13 e 17, formato).
- **Formato**: plain text puro. Niente HTML/markdown/emoji salvo richiesta esplicita. Paragrafi separati da riga vuota.
- **Firma**: NON scriverla nel body che passi allo script. Gli script la aggiungono da soli su account `personale` (fix 29/07: la firma configurata in Spark NON si applica alle bozze scritte via IMAP APPEND — solo ai draft composti in-app — quindi va scritta a mano da `draft_reply.py`/`draft_write.py`). Account `info` resta senza firma.
- Se la mail presenta Lemons (prima mail a un contatto nuovo, risposta a chi chiede cosa facciamo), vedi §Prima mail sotto.

### Controllo di stile automatico (dal 30/11/2026)

`draft_reply.py` e `draft_write.py` passano il corpo a `tools/stile_bozza.py` prima di salvare. Errori = bozza non salvata (exit 2): trattino lungo, grassetto o markdown, elenchi con trattino, «Caro/Dear», chiusure non sue («Cordiali saluti», «Resto a disposizione»), premesse di cortesia in apertura, «in allegato trovate», offerte finali, «quick follow-up», emoji; su Lemons (`LEMONS.md` punti 4, 5) intrattenimento o distrazione, «vendiamo visori», «Selling Happiness in Hell», LEMO Junior. Avvisi (si salva comunque): due punti, «Gentile», troppi paragrafi, «pilot», «XR therapies», classe IIa/SRN/UDI, numeri sotto quelli di casa, e il promemoria di aprire `LEMONS.md` e `LEMONS_NARRATIVA.md` quando la mail parla di Lemons. Il controllo vede solo il testo: tu o lei, cosa dire e cosa togliere restano a chi scrive, con STILE_ALE.md davanti. `--stile-ok` lo salta: solo se Ale ha dettato quella forma. Prova a mano: `python3 ~/ceo-vault/_system/tools/stile_bozza.py "testo"`.

**Indirizzo personale (dal 30/11/2026):** gli script lo leggono da `MAIL_PERSONALE` (in `~/.zshenv`), non lo hanno scritto dentro: il plugin privacy di Claude Code blocca gli script che lo contengono. Senza la variabile le bozze dalla casella personale si fermano con errore; info e pec vanno.

### Step 3 — Crea la bozza

```bash
python3 ~/ceo-vault/_system/tools/draft_reply.py <ID> 'body qui' [--folder INBOX.Archive] [--account info] [--all] [--cc addr] [--attach /path/file]
```

Args **posizionali** (ID e body), il resto sono flag. Riusa **sempre** l'ID/folder/account
dall'output di `findmail.py --open` dello Step 1: mai ri-cercare o indovinare.

- `--folder` — SOLO se lo Step 1 ha segnalato una cartella diversa da INBOX (es. `INBOX.Archive`)
- `--account` — SOLO se la mail originale è su info@ (default personale)
- `--all` — reply-all (aggiunge tutti i destinatari originali in Cc)
- `--cc addr` — Cc aggiuntivo esplicito, oltre a `--all`
- `--attach /path` — allegato (ripetibile)
- **Follow-up a chi non ha risposto**: ID della propria mail in `INBOX.Sent` con `--folder INBOX.Sent`; dal 20/10 lo script manda al destinatario originale, non a te.

Body multi-paragrafo: quote singole con newline letterali dentro, oppure `$(printf '...')`.
Per body lunghi scrivere su file temp e passarlo — non serve più nessun SCP.

### Step 4 — Conferma

Lo script stampa `OK: draft saved to INBOX.Drafts (<account>)` + To/Cc/Subject/In-Reply-To.
Riporta ad Alessandro il testo intero della bozza, con destinatario e oggetto (come Hermes, SOUL regola 8).
Se era la correzione di una bozza precedente: cancella la vecchia con `draft_delete.py` (vedi §Verifica / gestione bozze).

## Workflow — Nuova mail (non reply)

```bash
python3 ~/ceo-vault/_system/tools/draft_write.py 'destinatario@x.com' 'Subject' 'body' [--account info] [--cc addr] [--attach /path]
```

Args posizionali: to, subject, body. Stesse regole di formato/lingua/firma dello Step 2.
`--no-sign` (dal 28/11/2026): bozza senza firma, per le mail personali di Ale scritte dalla casella di Lemons (es. preventivi per casa).

### Bozza HTML impaginata (dal 23/09)

`draft_write.py ... --html-file /path/file.html [--inline logo=/path/logo.png]` (inline = immagine nel corpo via `<img src="cid:logo">`, dal 29/09): la parte text/html usa il file dato (email-safe, stili inline, firma già dentro), il body resta la parte text/plain. Serve per newsletter/investor update. Regole impaginazione Spark (verificate 23/09): niente sfondi/colori (Ale: "fa cacare"); Spark ignora i margini CSS, quindi spazi = `<div><br></div>`; niente `<ul>/<ol>` (margini propri sommati = buchi irregolari) ma tabelle a 2 colonne (marcatore 22px + testo); allineamenti via attributi `align`/`width`, non `style`. Controllare prima con Chrome headless `--screenshot`, anche su una copia SENZA attributi style/class (simula Spark: se lì si rompe, si rompe in Spark). Riferimento 29/09: `ceo-vault/FINANCE/INVESTOR_UPDATES/2026-09_UPDATE_Q3/build.py` (newsletter a tabelle → invio da Apple Mail via `.eml` con `X-Unsent: 1`, decisione Ale 29/09). **Verificato 29/09 con 3 invii reali:** l'editor di Spark trasforma OGNI `<table>` in una tabella sua con bordi doppi grigi e celle strette, anche se il corpo non viene toccato. Quindi per bozze da mandare con Spark: ZERO tabelle, solo div/font/b/br/img, spazi con `<div><br></div>` (la versione Spark senza tabelle è stata scartata da Ale il 29/09: per un update impaginato si usa Apple Mail). Una colonna centrata stile newsletter da Spark non si può fare. Spark gira in dark mode: mai forzare il colore del testo, logo arancio e non nero. Generatore di riferimento: sessione 23/09, file `INVESTOR_UPDATE_Q3_2026.md`. Backup pre-modifica: `draft_write.py.bak-nohtml-20260923`.

## Prima mail a contatto nuovo: cosa dire di Lemons

Cosa si dice di Lemons lo decide lo standard di narrativa (Ale, 28/11/2026): sezione «Come si presenta Lemons» in testa a `~/ceo-vault/LEMONS.md` e, per il pubblico a cui si scrive, `~/ceo-vault/LEMONS_NARRATIVA.md`. Lì stanno primo strato, parole, numeri di casa. Di questa skill resta una riga sola: niente codici regolatori (SRN, UDI) e niente termini del round (valutazione, strumenti) in una prima mail.

## Verifica / gestione bozze

```bash
himalaya -c ~/.config/himalaya/config.toml envelope list --account personale --folder INBOX.Drafts --page-size 5
himalaya -c ~/.config/himalaya/config.toml message read --account personale --folder INBOX.Drafts <ID>
```

Cancellare una bozza (`himalaya message delete` è rotto su Aruba, si usa questo):
```bash
python3 ~/ceo-vault/_system/tools/draft_delete.py <ID> [<ID> ...] [--account info]
```
**Regola (Ale, 29/10/2026, ribadita il 19/11): una bozza nuova sostituisce la vecchia, così Ale in Drafts ne trova sempre una sola.** Se rifai o correggi una bozza già creata (stesso destinatario e thread), dopo aver salvato la nuova cancella subito la vecchia, senza chiedere: `envelope list --folder INBOX.Drafts`, `message read` per riconoscerla, poi `draft_delete.py`. Solo bozze create da te in questa sessione; altre bozze non si toccano senza ok.

**Bozze vecchie in Drafts:** il Maildir può contenere copie di bozze già inviate da Spark. Prima di dire "bozza pendente" confrontare il destinatario con `personale/Sent`: se c'è già un invio a quell'indirizzo, non è pendente.

## Cosa NON fare mai

- **Mai `himalaya message send`** — niente SMTP, non si invia. Nessuna eccezione.
- **Mai `himalaya template save`/`template reply`** — v1.1.0 non ha il compilatore MML, produce tag grezzi/allegati fantasma rotti nel draft. Solo `draft_reply.py`/`draft_write.py`.
- **Mai scrivere script MIME custom ad-hoc** per allegati o casi non coperti — un tentativo passato ha salvato in INBOX invece di Drafts causando invio accidentale. Se manca una feature, modificare `draft_reply.py`/`draft_write.py` in locale, non improvvisare.
- **Mai cercare mail con fmem/context-search/himalaya a mano** — solo `findmail.py`.
- **Mai firma nel body**: la aggiunge lo script (`personale` e `pec`; `info` resta senza).
- **Mai flag inventati a `findmail.py`** (es. `--limit`): accetta la query come argomento, oppure `--open 'query'`, `--read <ID> --folder <F>`, `--account <X>`.

## Note tecniche

- Ricerca: backend notmuch (mbsync mirror read-only di Aruba, dal 29/07; **in locale dal 29/08**) — full-text reale, ~20-70ms.
- **Aggiornare l'indice prima di cercare** se la posta sembra vecchia: `mbsync -a && notmuch new`. Dal 29/11/2026 lo fa `findmail` da solo prima di ogni ricerca (sul megamac se l'ultimo scarico ha più di 5 minuti; sul server scarica solo il job `mail-refresh` ogni 10 minuti, dal 18/12); per forzarlo `findmail.py --aggiorna "<parole>"`.
- `mbsync` è `Sync Pull` + `Expunge None`: scarica soltanto, non scrive e non cancella nulla su Aruba. Il Maildir locale (~4,4 GB) è un indice per la ricerca, **non un backup**: stesso disco, nessuna versione, nessuna copia offsite.
- Bozze: MIME multipart/alternative (text/plain + text/html) via `himalaya message save` — single-part collassa le newline in Spark/Aruba webmail (bug confermato).
- Threading: `In-Reply-To` + `References` dalla mail originale, garantisce che Spark mostri la bozza nel thread corretto.
- **Firma (dal 15/12/2026): fonte unica `tools/firma_mail.py`** (`TESTO` e `HTML`), importata da `draft_reply.py` e `draft_write.py`. Account `personale`: testo `Alessandro Napoli / CEO / Lemons in the Room / lemonsintheroom.com/en · linkedin.com/in/alessandro-napolix2`; nella parte HTML diventa nome, «CEO, Lemons in the Room», link grigi a sito inglese e LinkedIn, e sotto il logo con la scritta (CDN di Framer, mai allegato), senza tabelle (Spark le rompe) e senza arancio nel testo (Ale, 15/12). La stessa firma è fissa in Spark per le mail scritte nell'app. `pec`: solo testo «Alessandro Napoli / Legale rappresentante / Lemons in the Room», niente HTML. `info` senza firma. Per cambiarla si tocca solo `firma_mail.py`; `python3 firma_mail.py --anteprima` la apre in Safari da copiare nelle firme di Spark (che valgono solo per le mail scritte nell'app). Doc: `MARKETING/FIRMA_EMAIL/00_FIRMA_EMAIL.md`.
- Fix 29/10/2026: `--all` duplicava gli indirizzi in Cc (header `a <a>`); `addrs_without` ora toglie i doppioni. Backup `draft_reply.py.bak-dupcc-20261029`.
- Script: `~/ceo-vault/_system/tools/findmail.py`, `draft_reply.py`, `draft_write.py` (locali, stdlib pura: nessuna modifica servita per il porting). Backup pre-notmuch: `findmail.py.bak-himalaya-20260729`.
- `himalaya message delete` è ROTTO su Aruba ("nonexistent namespace") — per cancellare bozze `draft_delete.py` (imaplib: UID STORE +FLAGS \Deleted + UID EXPUNGE, solo INBOX.Drafts; dal 29/10/2026).

- Allegato PDF scansionato (senza testo): rasterizzarlo con `sips -s format png input.pdf --out output.png` e guardare l'immagine.

## PEC lemons@pec.it (dal 13/11/2026)
- Terza casella `pec`: `findmail.py` la cerca insieme alle altre (anche Archive, Inviata, ricevute di accettazione/consegna, avvisi di mancata consegna); le righe PEC finiscono con `[--account pec]`.
- Bozze PEC: `draft_write.py`/`draft_reply.py … --account pec` salvano in `INBOX.Bozze` della PEC; Ale le apre in Spark (account "PEC", SMTP smtps.pec.aruba.it già configurato) e le invia lui. Mai invio da script.
- Firma PEC automatica: "Alessandro Napoli / Legale rappresentante / Lemons in the Room" (solo testo, da `tools/firma_mail.py`).
- Valore legale solo verso altre PEC (es. startup@cert.ice.it). Allegati firmati con `--attach`.
- Password: è la "password dei programmi di posta" Aruba (verifica in 2 passaggi attiva), in `.env` come `PEC_PASSWORD`; se il login dà AUTHENTICATIONFAILED è scaduta: Ale ne genera una nuova su account.aruba.it/pec → Password programmi di posta.
