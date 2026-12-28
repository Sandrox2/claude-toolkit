---
name: check-lavoro
description: |
  Check di come sta lavorando Alessandro e di cosa si sta perdendo su più settimane (default 3): incrocia calendario, posta, sessioni Claude, call Granola, Linear e diario, trova scadenze a rischio, fili fermi, pattern di tempo e ritmo, sistema rimasto indietro. Usare quando Ale chiede "check di tutto", "cosa mi sto perdendo", "come sto lavorando", "fammi un'analisi delle ultime settimane", "guarda come lavoro", "aggiorna il check", "intervistami sullo stato delle cose". NON per "cosa mi sono perso", "cosa mi sono perso stanotte", "punto della situazione", "fammi il punto", "cosa c'è da sbloccare" (si risponde dalla sezione "Mattino" di `~/ceo-vault/STATO.md`), né per una singola ricerca di posta o calendario, né per l'audit del solo Linear.
---

# check-lavoro: come sta lavorando Ale e cosa si sta perdendo


## Cosa produce

1. **Una risposta in chat corta**: è lì che Ale lavora ("ci lavoriamo sempre qui in sessione", Ale, 10/11). Prima riga = la prossima mossa; poi al massimo 5 cose in ordine di peso, ognuna con chi la fa e quanti minuti; ultima riga = un solo passo da fare subito. Italiano, niente trattini, niente riempitivo.
2. **Le fonti in ordine, nessun file del check** (Ale, 22/11: "uno unico, e togliamo il resto"). Lo stato di lavoro sta in un posto solo, `~/ceo-vault/STATO.md`, generata da `_system/tools/stato.py` (in sessione entra la sua testa, il resto si legge al momento). Il check non tiene una sua copia: mette a posto Linear, scrive i fatti confermati nel diario, segna le call smistate e lascia 2 o 3 righe di lettura in testa alla pagina (Passo 5). Niente file sul Desktop e niente "apri il file" nelle risposte.

Non si crea un documento nuovo a ogni giro. Una fotografia datata nel vault (`_system/SALAK/ANALISI_<periodo>.md`) solo se Ale dice "salva".

## Regole che valgono sempre

1. **Mai inviare mail** (solo bozze, skill `email-drafts-lemons`), mai cancellare eventi. Il resto in sola lettura finché Ale non chiede altro, salvo Linear.
2. **Linear sempre (Ale, 10/11).** Linear è la lista dei task; `STATO.md` è la lettura d'insieme e si rifà da sola. Ogni giro del check tiene in ordine Linear: chiude, aggiorna e apre le issue senza chiedere e poi riporta cosa ha cambiato, issue per issue (Ale, 08/12 e 14/12). Per cancellare serve il suo ok.
3. **Numeri commerciali del check (analisi interna) solo da `~/ceo-vault/_system/sheets/_LIVE_metrics.json`**, dichiarando `_as_of`. I numeri di casa di `LEMONS.md` (punto 7) valgono nei testi che presentano Lemons: non sono righe superate e non si correggono con il dato vivo. Proiezioni solo dai modelli, sempre dette non definitive.
4. **Un fatto detto da Ale si scrive subito nel vault** con la skill `ricorda` (diario, `LEMONS.md` se cambia il quadro, master del tema). Un fatto ricavato dalle fonti invece no: resta nella risposta in chat finché Ale non lo conferma.
5. **Non identificare e non giudicare le persone**: si riportano fatti e date ("aspetta dal 29/10"), non giudizi sul carattere.

## Passo 0: partire da quello che c'è

```bash
python3 ~/ceo-vault/_system/tools/stato.py --stampa   # la pagina di stato rifatta adesso: aperti, scadenze, chiusi, call da smistare, lavorato
head -40 ~/ceo-vault/LEMONS_DIARIO.md       # cosa è cambiato davvero
date '+%Y-%m-%d %H:%M'
```
Il periodo parte dalla riga "Ultimo check completo" di `STATO.md` (se manca: ultime 3 settimane). La pagina è già l'elenco di partenza: il check ci aggiunge quello che lo script non vede (posta, WhatsApp, incroci tra fonti) e verifica cosa si è chiuso e cosa è ancora lì.

## Passo 1: raccogliere (in parallelo, una chiamata per fonte)

| Fonte | Comando | Cosa guardare |
|---|---|---|
| Calendario "Sandro 2.0" | `python3 ~/ceo-vault/_system/tools/gcal.py eventi DAL AL` (passato e prossime 3 settimane) | eventi e viaggi, sovrapposizioni vere, giorni pieni, cose in arrivo |
| Posta, quadro | `python3 - DAL < ~/ceo-vault/_system/skills/check-lavoro/scripts/posta.py` | inviate per giorno e ora, lista A (palla ad Ale), lista B (Ale aspetta) |
| Posta, un filo | `python3 - DAL 'from:x@y' 'to:z@w' 'subject:parola' < ~/ceo-vault/_system/skills/check-lavoro/scripts/ultimi.py` | chi ha scritto per ultimo e cosa chiede, prima di dire "fermo" |
| Sessioni Claude | `python3 ~/ceo-vault/_system/skills/check-lavoro/scripts/sessioni.py DAL sum` e `… list` | giorni attivi, ore, picchi, primo messaggio di ogni sessione (tema) |
| Call | Granola: `search_meetings` sul periodo, poi `get_meetings` (10 per volta); `search_transcripts` per una frase o un numero | impegni presi, prossimi passi con il nome di Ale, cose promesse a terzi |
| Linear team CEO (**obbligatorio**) | `mcp__linear__list_issues` team CEO, stato Todo e stato Backlog (prende anche ON HOLD), `fields` titolo/priorità/scadenza/date/etichette | tutte le aperte, non solo le aggiornate: vedi Passo 2b |
| Vault | `LEMONS_DIARIO.md`, `LEMONS.md` | ultima voce del diario contro i fatti trovati: cosa manca |
| Numeri | `cat ~/ceo-vault/_system/sheets/_LIVE_metrics.json` | ARR, visori, ospedali, contratti dell'anno, con `_as_of` |

Se la posta sembra vecchia: `python3 ~/ceo-vault/_system/tools/findmail.py --aggiorna "<parole>"` (scarica adesso e cerca). Di suo la scarica il job `mail-refresh` ogni 10 minuti.

## Passo 2: incrociare

Il valore sta negli incroci, non negli elenchi. Per ogni cosa trovata chiedersi "c'è una traccia anche altrove?":

1. **Scadenze a rischio**: una data in una mail o in una call che non è in calendario, o che cade su un giorno già pieno.
2. **Palla ad Ale**: l'altro ha scritto per ultimo e chiede qualcosa. Verificare con `ultimi.py` e riportare data e richiesta in mezza riga.
3. **Promesse fatte in call** (Granola) senza mail, bozza o evento che le segua.
4. **Campagne e invii a molti**: quante risposte, quanti silenzi, c'è un secondo giro previsto.
5. **Dove va il tempo**: raggruppare le sessioni per tema dal primo messaggio (round e investitori, clienti e vendite, prodotto, hiring, sistema e tool, casa). Dirlo come stima.
6. **Ritmo**: giorni attivi sul totale, ora di inizio, quota di messaggi dopo le 20 e dopo mezzanotte, giornate oltre 100 messaggi, preparazioni fatte la sera prima.
7. **Tool costruiti e lasciati**: cose di sistema nate e chiuse nel periodo, con costo se noto.
8. **Sistema rimasto indietro**: diario fermo, `LEMONS.md` con righe superate, Linear non pulito, quante volte Ale ha chiesto "cosa mi sono perso".
9. **Numeri contro parole**: ultima vendita a diario, distanza dall'obiettivo dichiarato, cifre dette in call diverse dal dato vivo (citare il dato, la frase e a chi). I numeri di casa di `LEMONS.md` detti in una presentazione non sono uno scarto: non si segnalano (Ale, 28/11: «ogni tanto posso anche esagerare»).

## Passo 2b: Linear in ordine (ogni giro)

Ogni issue aperta si confronta con quello che hai trovato nelle altre fonti e finisce in uno di questi gruppi:

| Gruppo | Quando | Cosa si fa |
|---|---|---|
| **Chiudere** | superata dai fatti: call fatta o fissata in calendario, risposta arrivata e già risposta da Ale, chiusa fuori dalla mail (detto da Ale), regola di contatto ("non si scrive a X") | Done |
| **Aggiornare** | è arrivata una risposta, cambia il passo successivo, stato sbagliato (urgente in Backlog, "attendere" con la palla ad Ale) | nuovo titolo o stato in mezza riga |
| **Chiedere** | scritte a mano da Ale (senza allegato `salak://`), urgenti ferme da oltre 2 settimane, titoli di una parola | "ancora viva?" con risposte pronte (AskUserQuestion) |
| **Manca** | una cosa di "Da fare ora" senza issue | creare la issue |

Ogni voce di "Da fare ora" porta il suo `CEO-n` se c'è. Le issue senza allegato `salak://` sono di Ale: `linear_sync` non le tocca mai, quindi restano lì finché non le guarda lui.

Prima di chiudere una issue o dirla aperta rileggere il diario (e per i fatti di novembre `ANALISI_TRE_SETTIMANE_2026-11-09.md` §2): un fatto chiuso fuori dalla mail (WhatsApp) è già scritto lì.

## Passo 3: prima di dire "fermo"

1. **WhatsApp non si vede.** Investitori, team interno, partner e distributori passano lì: per loro "nessuna risposta in mail" non vuol dire fermo. Si mettono sotto "Da chiedere ad Ale", non sotto gli allarmi. Ospedali e clienti restano in mail: lì la posta è affidabile.
2. **Posta non ancora scaricata.** Prima di dire "bozza non inviata" cercarla con `findmail.py --aggiorna "<oggetto>"`.
3. **Le bozze non sono invii.** Nell'indice locale la copia in Drafts resta anche dopo l'invio: due righe uguali non sono un doppio invio. Gli script le escludono già; con ricerche a mano, controllare la cartella.
4. **Un evento "tutto il giorno" non prova la presenza.** Prima di scrivere che Ale era a una fiera, chiederlo o cercare un'altra traccia.
5. **Nelle trascrizioni Granola "Ale" non è sempre Ale.** "Microphone" è il lato di Ale Napoli, "System audio" sono gli altri, e in azienda ci sono altri Alessandro (Toni Romagnosi, Spagna; Bitossi). Un impegno detto da una voce "System audio" non è di Ale. Prima di attribuire un impegno, guardare da che lato viene la frase.
6. **Prima di dire "firma" o "paga", incrociare con i bandi aperti.** La scheda di un bando può vietare firme prima di una data.
7. **Gli ID di `findmail.py` non sono quelli dei file del Maildir.** Per creare una bozza si usa l'ID stampato da `findmail.py`.
8. **Medicina è in pausa voluta** (Ale, 09/11): l'assenza di blocchi di studio non si segnala finché Ale non dice che è cambiato.
9. **A Shelby Karboski non si scrive** (Ale, 10/11); regole simili sui contatti stanno nei master dei temi, leggerli prima di proporre un secondo giro.

## Passo 4: intervista (quando serve, o se Ale dice "intervistami")

Con `AskUserQuestion`, giri da 4 domande, al massimo 4 giri, dalle cose che pesano di più. Ogni domanda sta in piedi da sola (nomina la persona, la data, la cifra) e ha 3 o 4 risposte pronte, così Ale tocca e basta; "Other" resta per il testo libero. Temi tipici: soldi e cassa, vendite chiuse fuori dalla mail, stato dei fili con investitori, team e partner, cosa è stato rilasciato, decisioni in sospeso.

Dopo ogni giro: scrivere i fatti con `ricorda`, correggere le righe superate di `LEMONS.md`, poi il giro dopo. Se una risposta contraddice una voce già scritta, si corregge la voce vecchia e lo si dice.

## Passo 5: lasciare tutto nelle fonti (non c'è un file del check)

`STATO.md` si rifà dalle fonti, quindi il check si chiude mettendo a posto quelle:

1. **Linear**: le modifiche del Passo 2b (chiudere, rinominare, cambiare stato, aprire le mancanti) sono fatte; le voci "Chiedere" si applicano dopo la risposta di Ale.
2. **Fatti confermati da Ale**: skill `ricorda` (diario, master del tema, `LEMONS.md` se cambia il quadro).
3. **Call**: quando i prossimi passi di una call sono smistati (fatti, diventati issue, o non servono), `python3 ~/ceo-vault/_system/tools/stato.py --call-fatta <pezzo del nome del file>`: la call esce dalla pagina.
4. **Lettura**: `python3 ~/ceo-vault/_system/tools/stato.py --lettura "2 o 3 righe: cosa ha mangiato il tempo, cosa è chiuso, cosa pesa adesso"`. Resta in testa a `STATO.md` per 3 settimane con la data, e segna la data dell'ultimo check.

Pattern, numeri contro parole e fili da chiedere ad Ale si dicono in chat e non si salvano; se Ale dice "salva", una fotografia datata in `_system/SALAK/ANALISI_<periodo>.md`.

## Passo 6: rispondere in chat

Prima riga la mossa, poi le 5 cose, poi **una riga Linear** (aperte, chiuse, aggiornate, aperte nuove, da chiederti), poi "Scritto: …" in una riga (cosa è stato aggiornato e dove), poi un solo passo. Se durante il giro è venuto fuori un errore di una lettura precedente, dirlo in una riga senza giri di parole.
