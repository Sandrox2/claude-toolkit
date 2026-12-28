---
name: email-drafts-lemons
description: Trova/leggi mail e crea bozze email di Alessandro (Lemons in the Room) in locale via findmail.py + draft_reply.py/draft_write.py (mai invio diretto). Usare per "rispondi a X", "trova mail di X", "scrivi una mail a X", "bozza per X". Il sistema non invia mai, solo bozze, Alessandro invia da Spark.
allowed-tools:
  - Bash
---

# email-drafts-lemons: trova mail e crea bozze (Aruba, in locale)

Una sola procedura per cercare e leggere (`findmail.py`, indice notmuch, non IMAP dal vivo) e per creare bozze
(`draft_reply.py`/`draft_write.py`, MIME raw via himalaya). Script in `~/ceo-vault/_system/tools/`, da lanciare
con `python3 …`. La posta sta nel Maildir locale `~/ceo-vault/_system/MAILS/Maildir` (mirror mbsync di Aruba,
sola lettura); himalaya non ha SMTP. Allegati (`--attach`): qualsiasi percorso locale.
**Nessuno invia mai.**

Dove lavorano agenti, coda e giro lo dice la prima riga di `_system/sheets/HERMES_CASA.txt`; i comandi sono gli stessi su ogni macchina. Vale anche per lo scarico della posta: se il job
`mail-refresh` (ogni 10 minuti) ha girato negli ultimi 15 minuti scarica lui, e `findmail` scarica prima di cercare
solo se l'ultimo scarico riuscito ha più di 15 minuti; se il job è fermo, scarica `findmail` quando l'ultimo scarico
ha più di 5 minuti. Le mail si leggono dal file locale e non risultano lette in Spark.

## Regola primaria (LAW)

"Rispondere a X" / "mandare una mail a X" da parte di Alessandro significa SEMPRE creare una
bozza, non inviare. Spark sincronizza `INBOX.Drafts`, Alessandro apre e clicca invia lui.

## Workflow: reply a mail esistente

### Step 1: Trova la mail

```bash
python3 ~/ceo-vault/_system/tools/findmail.py --open 'parole chiave'
```

One-shot: cerca (full-text su subject/from/to/body, notmuch) + apre il match più recente.
Stampa una riga `# REPLY WITH: draft_reply.py <ID> '<body>' [--folder F] [--account X]  [FOLDER:ID]`.

**Copia quell'ID/folder/account, NON ri-cercare.** Se serve un match diverso dal più recente,
usa la query senza `--open` per la lista, poi `--read <ID> --folder <F>` sul match scelto
(folder è obbligatorio: gli ID sono per-cartella, collidono tra cartelle).

Ricerca: senza `--account` `findmail.py` cerca in tutte e tre le caselle (personale, info, pec); le righe di info@ finiscono con `[--account info]`:
quell'`--account info` va passato anche a `--read` e a `draft_reply.py`. Colonna MSG `[n/tot]` e AUTORI: leggere tutti gli autori del thread, non solo il primo.

**Ale parla di una mail (Ale, 19/10):** prima `findmail.py --aggiorna "<parole>"` (scarica adesso in arrivo, inviate e archiviate delle tre caselle, poi cerca; è l'unico modo di forzare lo scarico (Ale, 18/12)), poi ricerca larga: se le parole chiave non bastano, elencare le mail recenti (`notmuch search --sort=newest-first 'date:AAAA-MM-GG..'`) senza filtro sul mittente e ragionare su mittente, oggetto, orario, allegati. Un mittente con indirizzo compatto non esce con il nome (Martello = `cesareosantoro@lemonsintheroom.com`, nome mostrato "Niccolò"): usare l'indirizzo intero. Per una cosa legata a un fornitore (alloggio, hotel, fattura) provare anche nome e dominio del fornitore e il thread di chi ha organizzato: il dato può stare nel corpo di un'altra mail. Controllare anche le inviate: se ha scritto Ale per ultimo, il thread è "in attesa", non "da fare".

**Perimetro delle caselle:** in locale ci sono solo `personale` (alessandro@), `info` e `pec`. Le caselle private di Ale (Gmail, Live: ordini personali, acquisti online) stanno solo in Spark. Se dopo il refresh, le tre caselle e le inviate la mail non c'è, dirlo in due righe (dove si è guardato) e indicare che può stare lì: non è un motivo per fermarsi prima.

### Step 2: Scrivi il body

1. **Stile di Ale**: prima di scrivere leggi `references/STILE_ALE.md` in questa cartella (il principio, il formato approvato, le regole con la data, cinque esempi battuti da lui) e guarda come Ale scriveva a quella persona. Una sua correzione a una bozza vale più della pagina: aggiornala.
2. Lingua, trattini, testo dettato, saluti e chiusure: `references/STILE_ALE.md` (regole 13 e 17, formato).
3. **Formato**: plain text puro. Niente HTML/markdown/emoji salvo richiesta esplicita. Paragrafi separati da riga vuota.
4. **Firma**: NON scriverla nel body che passi allo script. Gli script la aggiungono da soli sugli account `personale` e `pec` (la firma configurata in Spark non si applica alle bozze scritte via IMAP APPEND, solo a quelle composte nell'app). Account `info` resta senza firma.
5. Se la mail presenta Lemons (prima mail a un contatto nuovo, risposta a chi chiede cosa facciamo), vedi §Prima mail sotto.

### Controllo di stile automatico

`draft_reply.py` e `draft_write.py` passano il corpo a `tools/stile_bozza.py` prima di salvare. Errori = bozza non salvata (exit 2): trattino lungo, grassetto o markdown, elenchi con trattino, «Caro/Dear», chiusure non sue («Cordiali saluti», «Resto a disposizione»), premesse di cortesia in apertura, «in allegato trovate», offerte finali, «quick follow-up», emoji; su Lemons (`LEMONS.md` punti 4, 5) intrattenimento o distrazione, «vendiamo visori», «Selling Happiness in Hell», LEMO Junior. Avvisi (si salva comunque): due punti, «Gentile», troppi paragrafi, «pilot», «XR therapies», classe IIa/SRN/UDI, numeri sotto quelli di casa, e il promemoria di aprire `LEMONS.md` e `LEMONS_NARRATIVA.md` quando la mail parla di Lemons. Il controllo vede solo il testo: tu o lei, cosa dire e cosa togliere restano a chi scrive, con STILE_ALE.md davanti. `--stile-ok` lo salta: solo se Ale ha dettato quella forma. Prova a mano: `python3 ~/ceo-vault/_system/tools/stile_bozza.py "testo"`.

**Indirizzo personale:** gli script lo leggono da `MAIL_PERSONALE` (in `~/.zshenv`), non lo hanno scritto dentro: il plugin privacy di Claude Code blocca gli script che lo contengono. Senza la variabile le bozze dalla casella personale si fermano con errore; info e pec vanno.

### Step 3: Crea la bozza

```bash
python3 ~/ceo-vault/_system/tools/draft_reply.py <ID> 'body qui' [--folder INBOX.Archive] [--account info] [--all] [--cc addr] [--attach /path/file]
```

Args **posizionali** (ID e body), il resto sono flag. Riusa **sempre** l'ID/folder/account
dall'output di `findmail.py --open` dello Step 1: mai ri-cercare o indovinare.

1. `--folder`: SOLO se lo Step 1 ha segnalato una cartella diversa da INBOX (es. `INBOX.Archive`)
2. `--account`: SOLO se la mail originale è su info@ (default personale)
3. `--all`: reply-all (aggiunge tutti i destinatari originali in Cc)
4. `--cc addr`: Cc aggiuntivo esplicito, oltre a `--all`
5. `--attach /path`: allegato (ripetibile)
6. **Follow-up a chi non ha risposto**: ID della propria mail in `INBOX.Sent` con `--folder INBOX.Sent`; lo script manda al destinatario originale, non a te.

Body multi-paragrafo: quote singole con newline letterali dentro, oppure `$(printf '...')`.
Per body lunghi scrivere su un file temporaneo e passarlo.

**«Inoltra» / «gira a X»** (Ale, 23/12): la mail com'è arrivata, con i suoi allegati, senza una parola né la firma nostra. Di una PEC parte il messaggio vero, dalla casella info. `--prova` mostra senza salvare.
```bash
python3 ~/ceo-vault/_system/tools/draft_reply.py <ID> --inoltra --a "Nome <indirizzo>" [--folder INBOX.Archive] [--account info] [--da CASELLA]
```
Se Ale vuole aggiungere una riga lo dice lui: allora è una mail nuova con `--attach`.

### Step 4: Conferma

Lo script stampa `OK: draft saved to INBOX.Drafts (<account>)` + To/Cc/Subject/In-Reply-To.
Riporta ad Alessandro il testo intero della bozza, con destinatario e oggetto.
Se era la correzione di una bozza precedente: cancella la vecchia con `draft_delete.py` (vedi §Verifica / gestione bozze).

## Workflow: nuova mail (non reply)

```bash
python3 ~/ceo-vault/_system/tools/draft_write.py 'destinatario@x.com' 'Subject' 'body' [--account info] [--cc addr] [--attach /path]
```

Args posizionali: to, subject, body. Stesse regole di formato/lingua/firma dello Step 2.
`--no-sign`: bozza senza firma, per le mail personali di Ale scritte dalla casella di Lemons (es. preventivi per casa).

### Bozza HTML impaginata

`draft_write.py ... --html-file /path/file.html [--inline logo=/path/logo.png]` (inline = immagine nel corpo via `<img src="cid:logo">`): la parte text/html usa il file dato (email-safe, stili inline, firma già dentro), il body resta la parte text/plain. Serve per newsletter/investor update. Regole impaginazione Spark: niente sfondi/colori (Ale, 23/09: "fa cacare"); Spark ignora i margini CSS, quindi spazi = `<div><br></div>`; niente `<ul>/<ol>` (margini propri sommati = buchi irregolari) ma tabelle a 2 colonne (marcatore 22px + testo); allineamenti via attributi `align`/`width`, non `style`. Controllare prima con Chrome headless `--screenshot`, anche su una copia SENZA attributi style/class (simula Spark: se lì si rompe, si rompe in Spark). Per un investor update impaginato si usa Apple Mail, non Spark (Ale, 29/09): newsletter a tabelle, file `.eml` con `X-Unsent: 1`. **Verificato con invii reali:** l'editor di Spark trasforma OGNI `<table>` in una tabella sua con bordi doppi grigi e celle strette, anche se il corpo non viene toccato. Quindi per bozze da mandare con Spark: ZERO tabelle, solo div/font/b/br/img, spazi con `<div><br></div>` (la versione senza tabelle dell'update è stata scartata: Ale, 29/09). Una colonna centrata stile newsletter da Spark non si può fare. Spark gira in dark mode: mai forzare il colore del testo, logo arancio e non nero.

## Prima mail a contatto nuovo: cosa dire di Lemons

Cosa si dice di Lemons lo decide lo standard di narrativa (Ale, 28/11): sezione «Come si presenta Lemons» in testa a `~/ceo-vault/LEMONS.md` e, per il pubblico a cui si scrive, `~/ceo-vault/LEMONS_NARRATIVA.md`. Lì stanno primo strato, parole, numeri di casa. Di questa skill resta una riga sola: niente codici regolatori (SRN, UDI) e niente termini del round (valutazione, strumenti) in una prima mail.

## Verifica / gestione bozze

```bash
himalaya -c ~/.config/himalaya/config.toml envelope list --account personale --folder INBOX.Drafts --page-size 5
himalaya -c ~/.config/himalaya/config.toml message read --account personale --folder INBOX.Drafts <ID>
```

Cancellare una bozza (`himalaya message delete` è rotto su Aruba, si usa questo):
```bash
python3 ~/ceo-vault/_system/tools/draft_delete.py <ID> [<ID> ...] [--account info]
```
**Regola (Ale, 19/11): una bozza nuova sostituisce la vecchia, così Ale in Drafts ne trova sempre una sola.** Se rifai o correggi una bozza già creata (stesso destinatario e thread), dopo aver salvato la nuova cancella subito la vecchia, senza chiedere: `envelope list --folder INBOX.Drafts`, `message read` per riconoscerla, poi `draft_delete.py`. Solo bozze create da te in questa sessione; altre bozze non si toccano senza ok.

**Che cosa aspetta l'invio, che cosa è già partito (Ale, 23/12: «dovresti vederlo e dovresti accorgertene tu»):** prima di dirgli «invia», «manca», «ti resta» si lancia `python3 ~/ceo-vault/_system/tools/da_inviare.py` (o con un nome: `da_inviare.py martello`). Legge adesso dal server bozze e inviate delle tre caselle, PEC compresa. Mai «se non l'hai già fatto». Il Maildir locale può contenere copie di bozze già partite: non vale come prova.

## Cosa NON fare mai

1. **Mai `himalaya message send`**: niente SMTP, non si invia. Nessuna eccezione.
2. **Mai `himalaya template save`/`template reply`**: la v1.1.0 non ha il compilatore MML e produce tag grezzi/allegati fantasma rotti nel draft. Solo `draft_reply.py`/`draft_write.py`.
3. **Mai scrivere script MIME custom ad-hoc** per allegati o casi non coperti: un tentativo passato ha salvato in INBOX invece di Drafts causando un invio accidentale. Se manca una feature, modificare `draft_reply.py`/`draft_write.py` in locale, non improvvisare.
4. **Mai cercare mail con fmem/context-search/himalaya a mano**: solo `findmail.py`.
5. **Mai firma nel body**: la aggiunge lo script (`personale` e `pec`; `info` resta senza).
6. **Mai flag inventati a `findmail.py`** (es. `--limit`): accetta la query come argomento, oppure `--open 'query'`, `--read <ID> --folder <F>`, `--account <X>`.

## Note tecniche

1. Ricerca: backend notmuch (mirror mbsync di Aruba in sola lettura), full-text, decine di millisecondi.
2. `findmail` risolve l'ID di una mail solo quando `mbsync` ha finito (la mappa degli UID si scrive in fondo): se durante uno scarico dice `No resolvable match` mentre `notmuch search` trova, aspettare e riprovare. Non è un guasto.
3. Aruba chiude le sessioni IMAP lunghe e `mbsync` esce 0 anche con errori: per questo `tools/mail_refresh.sh` scarica a passate e conta i messaggi. Log `~/.ale/logs/mail_refresh.log`, stato `~/.ale/data/mail_refresh_stato.json`.
4. Se la posta sembra vecchia: `findmail.py --aggiorna "<parole>"` (Step 1).
5. La password di Aruba è in chiaro in `~/.config/himalaya/config.toml`: non copiarla altrove e non proporre di cambiarla (Ale, 11/07).
6. `mbsync` è `Sync Pull` + `Expunge None`: scarica soltanto, non scrive e non cancella nulla su Aruba. Il Maildir locale (qualche GB) è un indice per la ricerca, **non un backup**: stesso disco, nessuna versione, nessuna copia offsite. Configurazione: `~/.mbsyncrc`, `~/.config/himalaya/config.toml`, `~/.notmuch-config`.
7. Bozze: MIME multipart/alternative (text/plain + text/html) via `himalaya message save`: il single-part collassa gli a capo in Spark e nella webmail Aruba.
8. Threading: `In-Reply-To` + `References` dalla mail originale garantisce che Spark mostri la bozza nel thread corretto.
9. **Firma: fonte unica `tools/firma_mail.py`** (`TESTO` e `HTML`), importata da `draft_reply.py` e `draft_write.py`. Account `personale`: testo `Alessandro Napoli / CEO / Lemons in the Room / lemonsintheroom.com/en · linkedin.com/in/alessandro-napolix2`; nella parte HTML diventa nome, «CEO, Lemons in the Room», link grigi a sito inglese e LinkedIn, e sotto il logo con la scritta (CDN di Framer, mai allegato), senza tabelle (Spark le rompe) e senza arancio nel testo (Ale, 15/12). La stessa firma è fissa in Spark per le mail scritte nell'app. `pec`: solo testo «Alessandro Napoli / Legale rappresentante / Lemons in the Room», niente HTML. `info` senza firma. Per cambiarla si tocca solo `firma_mail.py`; `python3 firma_mail.py --anteprima` la apre in Safari da copiare nelle firme di Spark (che valgono solo per le mail scritte nell'app). Doc: `MARKETING/FIRMA_EMAIL/00_FIRMA_EMAIL.md`.
10. Script: `~/ceo-vault/_system/tools/findmail.py`, `draft_reply.py`, `draft_write.py` (solo libreria standard).
11. `himalaya message delete` è ROTTO su Aruba ("nonexistent namespace"): per cancellare bozze `draft_delete.py` (imaplib: UID STORE +FLAGS \Deleted + UID EXPUNGE, solo INBOX.Drafts).
12. Allegato PDF scansionato (senza testo): rasterizzarlo con `sips -s format png input.pdf --out output.png` e guardare l'immagine.

## PEC lemons@pec.it
1. Terza casella `pec`: `findmail.py` la cerca insieme alle altre (anche Archive, Inviata, ricevute di accettazione/consegna, avvisi di mancata consegna); le righe PEC finiscono con `[--account pec]`.
2. Bozze PEC: `draft_write.py`/`draft_reply.py … --account pec` salvano in `INBOX.Bozze` della PEC; Ale le apre in Spark (account "PEC", SMTP smtps.pec.aruba.it già configurato) e le invia lui. Mai invio da script.
3. Firma PEC automatica: "Alessandro Napoli / Legale rappresentante / Lemons in the Room" (solo testo, da `tools/firma_mail.py`).
4. Valore legale solo verso altre PEC (es. startup@cert.ice.it). Allegati firmati con `--attach`.
5. Password: è la "password dei programmi di posta" Aruba (verifica in 2 passaggi attiva), in `.env` come `PEC_PASSWORD`; se il login dà AUTHENTICATIONFAILED è scaduta: Ale ne genera una nuova su account.aruba.it/pec → Password programmi di posta.
