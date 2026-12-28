---
name: cerca
version: 2.1.0
author: Alessandro Napoli
license: MIT
description: Trovare una cosa nostra ovunque (file, contratto, PDF, fattura, numero di telefono, cosa ha detto qualcuno, a che punto è un tema) prima di dire «non c'è», guardando vault, posta di tutte le caselle e inviate con allegati, call Granola, calendario, Linear, Notion, Drive. Funzione di Yugi. Usare quando Ale chiede «trova», «cerca», «dov'è», «mandami», «l'ultima versione di», «hai il», «chi è», «quando abbiamo», «cosa aveva detto». NON per ricerche sul web o su persone e aziende fuori da Lemons (skill ricerca-treg).
---

# Cerca: trovare prima di dire «non c'è»

## Quando si usa
Ale chiede una cosa che esiste da qualche parte: documento, contratto, PDF, fattura, contatto, una frase detta in call, lo stato di un tema. Vale prima di qualsiasi «non ce l'ho».

## Regola
Una ricerca finisce quando si è trovato o si è guardato ovunque (passo 0 con almeno due formulazioni, poi le fonti del punto 5 che c'entrano). Il nome del file quasi mai coincide con la parola di Ale: «carta d'identità» è `id ale.pdf`, «contratto La Torre» è `LIR_La_Torre_PROPOSTA_commissione.pdf`; un nome detto a voce arriva storpiato («ShareTab» era CertHub): provare cognome, sigla, ruolo, importo, data, e `_system/sheets/GLOSSARIO_NOMI.md`. Se manca: due righe su dove si è guardato.

## Passi

**Passo 0, sempre: un comando solo (2-3 secondi).**

```bash
python3 ~/ceo-vault/_system/tools/cerca.py "<parole>"        # es. "paggiola", "contratto la torre", "certhub fattura"
```

Dà insieme: righe dell'indice del vault, file e cartelle con quel nome, documenti `.md` che ne parlano (le call in testa), posta di tutte le caselle e delle inviate (thread più recenti con anteprima, chi ha l'ultima parola, allegati, e il **filo intero** dei tre thread principali), eventi di calendario. Di solito basta per rispondere. Opzioni: `--posta 15` per più thread, `--senza-scarico`.

Poi, solo se serve, **in un solo comando** tutto quello che manca:

1. Una seconda formulazione se la prima dà poco (cognome, azienda, dominio, sigla, importo; nome storpiato: `grep -i <pezzo> ~/ceo-vault/_system/sheets/GLOSSARIO_NOMI.md`). Più `cerca.py` nello stesso comando, separati da `;`.
2. Aprire un file trovato: `sed -n '1,60p' <file>`; un master solo la testa (fino al primo `## `). Dentro un PDF: `pdftotext file.pdf - | grep -i -n testo` (non va sulle scansioni).
3. Leggere un thread per intero: `python3 ~/ceo-vault/_system/tools/cerca.py --filo <id>` (l'id è nell'elenco della posta; testo completo di ogni messaggio e nomi degli allegati). Un allegato: `python3 ~/ceo-vault/_system/tools/findmail.py --read ID --folder F`. Non usare `findmail.py --open` per scegliere tra molti thread: apre il più recente, che spesso non è quello giusto. Sintassi notmuch in `cerca.py` e `findmail.py`: `from:`, `to:`, `subject:`, `date:2026-10..`, `attachment:pdf`.
4. Anagrafica (P.IVA, IBAN, soci, sede): `fmem identity`, `fmem sheet <nome>`. Numeri: `_LIVE_metrics.json`.
5. Solo se la domanda li riguarda, una chiamata ciascuno e in parallelo: call (MCP `granola`: cosa si è detto, parole esatte), investitori e team (MCP `notion`, sola lettura), task (MCP `linear`, team `CEO`), Drive (`gdrive list --query '<nome>'`; se dà errore di login scrivi in testa che Drive non è stato guardato), lavori già fatti (`grep -i <parola> ~/ceo-vault/_system/SESSIONI/*.md ~/ceo-vault/_system/HERMES_FATTO.md`).

**Mai** `grep -r` o `find` sulla radice del vault: ci mette più di un minuto (PDF, archivi, `.stversions`). Cercare dentro una cartella precisa, con `--include='*.md'`.

I file di Desktop, Documents e Downloads di Ale si vedono solo dal Mac. Se la prima riga di `_system/sheets/HERMES_CASA.txt` non è «megamac», gli agenti Hermes non li vedono: lo dicono e cercano la stessa cosa in posta e vault.

## Dove sta cosa

| Cosa | Dove |
|---|---|
| Contratto o accordo di una persona (team, advisor, procacciatori) | `PEOPLE/<NOME>/` (`00_NOTE_CONTRATTI.md` dice qual è l'ultimo) |
| Documenti d'identità di soci e team | `LEGAL/SOCIETARIO/ID/` |
| Visura, statuto, bilanci, verbali | `LEGAL/SOCIETARIO/` |
| NDA | `LEGAL/NDA/` |
| SAFE firmati, Techstars, Ikigai | `LEGAL/CONVERTIBILI/` |
| Aumento di capitale, cap table | `LEGAL/ATTO_NOTARILE_2026/` |
| Gare e bandi | `BANDI_E_GARE/<pratica>/` |
| Partner, pharma | `BIZDEV/<partner>/` |
| Studi clinici | `RESEARCH/STUDI/<studio>/` |
| Progetti con un cliente | `PROGETTI/<progetto>/` |
| Fatture | `FINANCE/FATTURE_SU_DRIVE.md` (elenco e link), poi posta |
| Numeri commerciali | `_system/sheets/_LIVE_metrics.json` (dire `_as_of`) |
| Stato di lavoro | `STATO.md` |

Le altre cartelle: `00_GUIDA.md` §3.

## Trappole
1. `search_files` distingue maiuscole e minuscole e sulla radice del vault dà rumore (`.stversions`, `node_modules`): usare `cerca.py` o una cartella precisa.
2. Un file in `_archive/` è storia: si usa solo se non c'è altro, dichiarandolo.
3. Se Ale chiede «il documento» si dà il file, non i dati copiati.
4. Stato di un investitore: Notion prima della posta. Un thread con l'ultima parola di Ale è «in attesa».

## Risposta
Il risultato (il dato, o il percorso del file), la fonte, e se non trovato: dove si è guardato, passo per passo, e cosa si può ancora provare.
