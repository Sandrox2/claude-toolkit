---
name: vault
version: 1.1.0
author: Alessandro Napoli
license: MIT
description: Scrivere nel vault nel posto giusto (documento nuovo, modifica, file arrivato da archiviare, master da aggiornare) e tenerlo in ordine (cura, master troppo lunghi, riferimenti rotti, doppioni, conflitti di Syncthing, file fuori posto). Funzione di Yugi. Usare quando Ale dice «scrivi nel vault», «salva questo», «archivia», «metti a posto», «aggiorna il master», «cura del vault», «controlla il vault», «riordina», «pulisci». NON per un singolo fatto detto da Ale (una riga nel diario o nel master, skill ricorda), né per cercare una cosa (skill cerca).
---

# Vault: scrivere e curare

## Quando si usa
Un documento da creare o archiviare, un master da aggiornare, un controllo di ordine. Per un singolo fatto detto da Ale: skill `ricorda`.

## Scrivere (prima di toccare un file)
1. **Dove va**: `grep -i <tema> ~/ceo-vault/_system/00_INDICE_VAULT.md`, poi la tabella dei confini in `~/ceo-vault/_system/_ops/REGOLE_VAULT.md` §4 (un contratto con una persona va in `PEOPLE/`, un NDA sempre in `LEGAL/NDA/`, una gara in `BANDI_E_GARE/`, un paese in `MARKETS/`). Una cartella per tema, un file in un solo posto: altrove un rimando nel master, mai una copia.
2. **Fonte unica**: se il dato ha una fonte (`00_GUIDA.md` §1 punto 7: anagrafica, IBAN, prezzo, team, numeri, quote, stato di lavoro) si modifica la fonte e gli altri file rimandano. Numeri commerciali mai a mano: `_LIVE_metrics.json`.
3. **Nome**: MAIUSCOLO con underscore, dice cos'è, data `AAAA-MM-GG` quando conta la versione o è una serie; mai «copia», «finale», «v3», due punti o barre. Un documento ricevuto tiene il nome d'origine se dice cos'è. Mai rinominare cartelle di primo livello, originali firmati, pacchetti presentati, il fascicolo `MDR/` (§5.7).
4. **Testata**: `# Titolo | Created: AAAA-MM-GG | Owner: Alessandro Napoli`, data vera da `date`. Niente trattini come punti elenco: elenchi numerati o prosa.
5. **Master**: il documento nuovo entra nella tabella «Cosa c'è» del `00_MASTER.md` della cartella, con una riga di Changelog. Testa al massimo ~400 token, master intero ~2.500: oltre, il corpo va in un file `01_…` e nel master resta una riga.
6. **Stato**: se il documento cambia lo stato di un tema, una voce in testa a `LEMONS_DIARIO.md` (`### AAAA-MM-GG — [tema] titolo`) e, se cambia il quadro, la riga di `LEMONS.md`. `STATO.md` e `00_INDICE_VAULT.md` non si modificano a mano: si rifanno con il giro.
7. **Mai**: sovrascrivere un firmato o generarci sopra un PDF; cancellare fuori dalla regola di `_ops/REGOLE_VAULT.md` §2.4 (in breve: dentro `_system` i file morti vanno nel Cestino dopo il controllo di chi li usa; nelle cartelle dei temi e sul Desktop si propone e decide Ale; gli agenti Hermes non cancellano, propongono); ripristinare un file sparito citato da un master (si chiede: può averlo cancellato Ale); `.bak` e copie del `.env` nel vault; spostare gli md di lavoro dal Desktop di Ale.
8. Una rinomina o uno spostamento: nella stessa passata si cercano e si correggono i riferimenti (`grep -rl "<nome vecchio>" ~/ceo-vault --include='*.md'`, skill, memoria).
9. Alla fine: dire dove è stato scritto, in una riga.

## Curare
`python3 ~/ceo-vault/_system/tools/cura_vault.py` (mezzo secondo, sola lettura; `--tutto` per l'elenco intero, `--json` per gli script). Sei controlli, e cosa fare. Per tutto ciò che si cancella vale `_ops/REGOLE_VAULT.md` §2.4:

| Controllo | Da soli | Con l'ok di Ale |
|---|---|---|
| Master mancante, senza titolo, testa o intero troppo lunghi | creare il master dal modello `_system/_ops/templates/00_MASTER_TEMPLATE.md`; spostare il corpo in `01_…` lasciando il rimando | |
| Riferimenti rotti | correggere il percorso se il file è stato solo spostato o rinominato | se il file non esiste più: chiedere, non ripristinare |
| Conflitti di Syncthing (`sync-conflict`) | aprire i due file, unire tenendo tutto | cancellare il doppione dopo l'unione |
| `.bak`, copie di `.env`, nomi «copia/finale» | | cancellare o rinominare |
| Doppioni (stesso contenuto in due posti) | mettere il rimando nel master dell'altro tema | togliere la copia |
| Documenti recenti senza testata | aggiungere la testata (non sui file ricevuti da fuori) | |
| File sciolti nella radice | | spostare nella cartella del tema |

Poi `python3 ~/ceo-vault/_system/tools/indice_vault.py` per rifare l'indice. Le cose aperte del sistema stanno solo in `_system/APERTI.md`.

## Risposta della cura
1. Quante voci per controllo, e cosa è stato sistemato (file per file, una riga).
2. Cosa serve l'ok di Ale: elenco numerato, ogni voce con il comando pronto (`mv`, `trash`), così basta «ok 1, 3».
3. Una riga in `_system/HERMES_FATTO.md`.
