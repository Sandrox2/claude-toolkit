---
name: drive-lemons
description: Lavorare su file di Google Drive di Lemons (Fogli, Documenti, Presentazioni, e .xlsx/.docx caricati su Drive) con gli strumenti giusti. Usare SEMPRE quando Ale incolla un link docs.google.com / drive.google.com, nomina un foglio, un file o una cartella su Drive, chiede di leggere, compilare, aggiornare, controllare, convertire, cercare un file su Drive, o di riempire righe/celle/campi di un foglio (indennità, trasferte, budget, piani, tabelle). Trigger anche impliciti, es. "guarda questo foglio", "compila ottobre", "metti gli attributi", "aggiorna il file su drive", "cerca su drive", "fai un foglio google". NON per Excel/Word locali sul Mac senza Drive (lì skill xlsx/docx).
allowed-tools:
  - Bash
  - Read
---

# drive-lemons: Drive, Fogli e Documenti

## Regola zero: mai scarica-modifica-ricarica un file intero mentre Ale ci lavora

Ricaricare un file intero cancella ciò che Ale sta scrivendo nel browser in quel momento, ed è lento (Ale, 09/11: persa una riga di "Indennità Lemons.xlsx").
Si scrive **solo nelle celle che servono**, sul file Google vero.

## Strumenti (tutti con l'account info@lemonsintheroom.com, proprietario dei file Lemons)

| Strumento | Per cosa |
|---|---|
| `gdrive` (CLI) | info file, cerca, versioni, commenti, converti, carica protetto, scarica |
| `gsuite` (CLI) | **celle di Fogli Google e testo di Documenti Google**: leggi, formule, scrivi, aggiungi, schede |
| connettore Google Drive (`mcp__claude_ai_Google_Drive__*`) | cercare, **leggere un .xlsx/.docx/PDF senza scaricarlo** (`read_file_content` dà anche i valori calcolati), metadati, risposte ai commenti |
| connettori Google Sheets / Docs (`mcp__claude_ai_Google_Sheets__*`, `…Docs__*`) | formattazione, grafici, struttura della griglia, suggerimenti nei Doc (facoltativi: se compare solo `authenticate`, Ale fa `/mcp`) |

Se servono i connettori Sheets/Docs (spenti, vedi `current/STRUMENTI.md`): se è disponibile, caricare prima la skill `google-workspace` e leggere `references/sheets.md` o `docs.md` (maschere di campo, `sheetId`, posizioni UTF-16).
I comandi `gdrive` e `gsuite` stanno in `~/.local/bin` e puntano a `~/ceo-vault/_system/tools/gdrive_cli.py` e `gsuite_cli.py`, con il venv `~/.ale/venvs/gdrive` e il token `~/.config/mcp-gdrive/token.json` (scope drive + spreadsheets + documents).

## 1. Primo passo: che file è (5 secondi)

```bash
gdrive info <FILE_ID>      # l'ID sta nel link: /d/<ID>/
```
1. `nativo_google: true` → Foglio o Doc Google: §2.
2. `.xlsx`/`.docx` (link con `rtpof=true`) → §3.
3. Ricerca per nome: `gdrive list --query "Indennit"`, oppure il connettore Drive `search_files` con `title contains '…'` (non `name`).

## 2. Foglio Google: come si lavora

```bash
gsuite sheet tabs <ID>                                   # schede e dimensioni
gsuite sheet read <ID> --range "'Ottobre 26'!A1:J30"     # valori come li vede Ale
gsuite sheet formulas <ID> --range "'Ottobre 26'!F2:I2"  # formule della riga modello
printf 'Lecce\t\t12/10/2026\t15/10/2026\tAlessandro\n' | gsuite sheet write <ID> --range "'Ottobre 26'!A3" --tsv -
gsuite sheet append <ID> --range "'Ottobre 26'!A1" --tsv -   # in coda alla tabella
gsuite sheet addtab <ID> "Dicembre 26"
```
"Filla i campi" / "metti gli attributi" = completare le colonne calcolate (formule) e i campi che si ricavano da quello che Ale ha scritto. I dati che mancano (cliente, date, persona) **si chiedono**, non si cercano.

1. **Leggere** solo la scheda utile e le **formule** di una riga già compilata: è il modello da copiare (giorni, importo, menu del tipo).
2. **Scrivere solo le celle da riempire, in una sola chiamata**, con `--json` e `null` sulle celle da lasciare com'erano:
   ```bash
   gsuite sheet write <ID> --range "'Ottobre 26'!F4" --json '[["=D4-C4+1", null, "=IFS(…)", "=F4*H4"]]'
   ```
   **Attenzione:** in `--tsv` una cella vuota **cancella** il contenuto (provato), in `--json` `null` la **salta**. Le celle che Ale ha già scritto non si riscrivono.
3. **Locale italiano** (fogli Lemons): nelle formule si usa **`;` come separatore e `,` per i decimali**: `=IFS(G3="";"";LEFT(G3;3)="IT3";46,48)`. Con `,` e `.` esce `#ERROR!` (provato). Il modo più sicuro è riscrivere la formula letta con `formulas`, cambiando solo il numero di riga. **`formulas` stampa in formato CSV**: una formula con virgolette esce come `"=IFS(G2="""";…)"`. Prima di riusarla, togliere le virgolette esterne e trasformare ogni `""` in `"`.
4. Date `GG/MM/AAAA` scritte come testo vengono lette come date (USER_ENTERED). `--literal` solo per il testo che non va interpretato.
5. **Verificare**: `gsuite sheet read` sullo stesso range dopo la scrittura. Nessun `#ERROR!`, `#VALUE!`, `#REF!`; i totali tornano.
6. **Rispondere** breve: tabella di cosa è cambiato, cosa resta da decidere, "link invariato". Ale non deve ricaricare la pagina: le sue modifiche e quelle di Claude convivono. Formati non uniformi (es. date 2026-10-01 accanto a 01/10/2026) si segnalano, non si correggono.

Riempire righe di un foglio è lavoro di routine: niente riga nel diario. Il diario serve solo per conversioni, file nuovi condivisi o cambi di struttura (§5).

**Documento Google:** `gsuite doc read <ID>` · `doc append <ID> "testo"` · `doc replace <ID> "cerca" "sostituisci"` · `doc insert <ID> <indice> "testo"` · `doc create "Titolo" --text - --folder <ID>`. Mai `doc clear` su un documento di Ale.

## 3. File .xlsx / .docx caricati su Drive

Nessuna API li modifica cella per cella. Per **leggerli** basta il connettore Drive `read_file_content`. Per **modificarli**, in quest'ordine:
1. **Proporre la conversione** (una volta, con l'ok di Ale): `gdrive convert <ID>` crea il Foglio o Doc Google nella stessa cartella e stampa il link nuovo. L'originale resta: con l'ok di Ale si sposta in un archivio, **mai cestinato**. Il link cambia: dire ad Ale a chi va mandato quello nuovo (per le indennità: Fulvio Andreozzi e Martello). Da lì in poi si lavora con §2.
2. Se il file deve restare `.xlsx` (commercialista, consulente esterno):
   1. Ale **chiude la scheda del file nel browser**;
   2. `gdrive download <ID> --out <scratchpad>/f.xlsx`, poi `gdrive info <ID>` per l'md5;
   3. modifica con openpyxl (skill `xlsx`), mai con regex sull'XML;
   4. `gdrive replace <ID> <file> --if-md5 <md5>`: carica solo se il file su Drive è ancora quello letto, e fissa la versione precedente. Se esce `STOP`, riscaricare e rifare la modifica.

## 4. Altri comandi `gdrive`

```bash
gdrive revisions <ID> [--limit 10]   # cronologia versioni
gdrive comments <ID> [--all]         # commenti aperti (es. richieste di Fulvio)
gdrive download <ID> --out <path> [--export-mime ...]   # i file Google si esportano (default PDF)
gdrive upload <file> [--folder <ID>] [--convert sheet|doc|slides]
gdrive mkdir <nome> [--parent <ID>]
```
`gdrive rm` mette nel cestino di Drive (30 giorni per recuperarlo): solo su richiesta esplicita di Ale. Per i file di prova creati da Claude si usa una cartella `_TEST …` e si cancella alla fine dicendolo.

## 5. Regole Lemons sui fogli

Se il documento o il foglio presenta Lemons (descrizione, testo per un bando, one-pager), cosa dire lo decidono la sezione «Come si presenta Lemons» in `~/ceo-vault/LEMONS.md` e `~/ceo-vault/LEMONS_NARRATIVA.md`.

1. **Solo i dati che dà Ale.** Non dedurre date, persone o tipi da posta, calendario, Notion o ricevute, a meno che Ale lo chieda. Se manca un dato, chiedere in una riga, oppure lasciare la cella vuota e segnalarla.
2. **Non correggere quello che ha scritto Ale.** Se un dato sembra sbagliato (es. Lecce 12/09 nel foglio di ottobre), lasciarlo e segnalarlo nella risposta.
3. **Non toccare i mesi o le schede passate**, salvo richiesta. Gli errori trovati nel passato si elencano, non si correggono.
4. **Fogli finanziari** (Financial Plan 3.0 `1A4oeY9h…`, PIANO FINANZIARIO LEMONS, modelli in `FINANCE/`): sola lettura; si toccano solo singole celle con l'ok di Ale, mai ricostruire (memoria `feedback_fogli_finanza`).
5. Numeri commerciali in un foglio di lavoro solo da `_LIVE_metrics.json`, mai scritti a mano; in un documento che presenta Lemons valgono i numeri di casa di `LEMONS.md` (punto 7).
6. Mai cestinare o cancellare file senza richiesta. Mai creare un doppione per evitare una modifica.
7. Lavoro con conseguenze (conversione, nuovo file condiviso, cambio di struttura): una riga nel diario o nel master del tema (regola "se non è scritto non esiste").
8. **Si condivide per nome.** «Chiunque abbia il link» mai su soldi, contratti, bandi o persone (Ale, 23/12/2026: tolto a 1.331 file). Prima di togliere un link si invita per nome chi ci lavora solo da lì, e si guarda il proprietario: un file di un altro conto, chiuso il link, sparisce anche a info@.

## 6. Problemi noti

| Sintomo | Causa | Cosa fare |
|---|---|---|
| `#ERROR!` dopo aver scritto una formula | sintassi inglese su un foglio italiano, oppure virgolette CSV copiate da `formulas` | `;` e decimali con `,`; togliere le `""` (§2.3) |
| Una cella di Ale è sparita dopo una scrittura | TSV con cella vuota | usare `--json` con `null` (§2.2); recuperare da Cronologia versioni |
| `no such file or directory: …python …gdrive_cli.py` | variabile `$G` con spazi in zsh | usare i comandi `gdrive` / `gsuite` |
| L'API Sheets non apre il file | è un `.xlsx` | §3 |
| 403 / non trovato | file di un altro account (due modelli di ottobre nel Drive personale di Ale: `FINANCE/01_MODELLI_FINANZIARI.md`) | `gdrive info`: proprietario; chiedere ad Ale di condividerlo con info@ |
| `invalid_grant` dal token | refresh token scaduto o revocato | dirlo ad Ale; il token sta in `~/.config/mcp-gdrive/token.json` |
| Solo `…__authenticate` nei connettori | connettore non collegato | Ale: `/mcp`, autorizzare con info@; intanto usare `gsuite` |
| `Unsupported query field: name` | ricerca del connettore Drive | `title contains '…'` |
