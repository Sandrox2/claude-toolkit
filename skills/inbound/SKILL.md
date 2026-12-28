---
name: inbound
version: 1.2.0
author: Alessandro Napoli
license: MIT
description: Cosa è arrivato dall'ultimo controllo (posta delle tre caselle, call da smistare, calendario dei prossimi giorni, richieste di firma, issue per Yugi su Linear), ordinato per cosa chiede una mossa ad Ale. Funzione di Yugi. Usare quando Ale chiede «cosa è arrivato», «novità», «inbound», «posta nuova», «c'è qualcosa di urgente». NON per «cosa mi sono perso», «cosa mi sono perso stanotte», «punto della situazione», «cosa c'è da sbloccare» (sezione «Mattino» di STATO.md), né per cercare una mail precisa (skill cerca / findmail), né per l'analisi di settimane (skill check-lavoro).
---

# Inbound: cosa è arrivato

## Quando si usa
«Cosa è arrivato?», «novità?», «posta nuova», «c'è qualcosa di urgente». Sola lettura: non crea task, non manda messaggi, non archivia niente.

## Passi (un comando solo, poi si ragiona una volta)

```bash
python3 ~/ceo-vault/_system/tools/inbound.py            # dall'ultimo controllo (se è il primo: 24 ore), e aggiorna il segnalibro
python3 ~/ceo-vault/_system/tools/inbound.py --ore 12   # una finestra precisa, senza toccare il segnalibro
```

Mezzo secondo più lo scarico della posta. Dà tutto il grezzo: posta in arrivo delle tre caselle con anteprima dell'ultimo messaggio di ogni thread e chi ha l'ultima parola («ultima: ALE» = in attesa, non da fare), probabile rumore (solo oggetti), inviate da Ale, firme aperte, scadenze, calendario e call da smistare presi da `STATO.md`.

1. Leggi l'uscita **una volta** e ordina. Le anteprime bastano quasi sempre: apri una mail (`python3 ~/ceo-vault/_system/tools/findmail.py --open "<oggetto>"`) solo se la mossa dipende da un dettaglio che l'anteprima non dà (una data, un importo, un allegato), al massimo cinque e tutte in un solo comando. Il calendario dei prossimi giorni è già nell'uscita, sotto «In arrivo». Poi scrivi la risposta.
2. Linear: issue aperte con etichetta `yugi` (MCP `linear`, `list_issues`, team `CEO`), una chiamata.
3. Se «Giro» nella riga «DA STATO.md» ha più di 3 ore, scadenze e call possono essere vecchie: dillo in una riga (il giro completo lo decide chi consegna).
4. Se lo scarico dà ERRORE: dillo in testa alla risposta (la posta può essere vecchia).

## Come si ordina
1. **Chiede una mossa ad Ale**: risposta attesa da una persona vera (investitore, ospedale, partner, team, commercialista, PA), firma, scadenza entro 7 giorni, invito da accettare. Per ognuna: chi, cosa chiede, entro quando, e la mossa proposta (una riga).
2. **Da sapere**: risposte arrivate a cose che Ale aspettava, conferme, call fatte con passi aperti.
3. **Rumore**: newsletter, notifiche, report automatici, pubblicità. Solo il numero, mai l'elenco.

Regole: nomi storpiati e chi è chi con la rubrica di findmail e `_system/sheets/GLOSSARIO_NOMI.md`; investitori, team e partner scrivono spesso su WhatsApp (mail muta non vuol dire fermo); archiviato in Spark non vuol dire fatto; un thread con l'ultima parola di Ale è «in attesa».

## Risposta
Tre blocchi numerati (mosse, da sapere, rumore in una riga). Massimo 15 righe piene, o il limite scritto nella consegna: le mosse non si tagliano mai; le firme aperte stanno in una riga sola (sigle F#, la più urgente per prima); i «da sapere» si accorpano o diventano un numero. Poi «Guardato: posta dalle HH:MM del GG/MM, N thread; call; calendario; firme; Linear».
