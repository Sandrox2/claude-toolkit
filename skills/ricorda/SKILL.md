---
name: ricorda
version: 3.1.0
description: |
  Registra un fatto detto da Alessandro nel posto giusto del vault (diario di stato, master del tema, definizioni). La memoria è il vault (mem0 è spenta): niente inbox, niente promozione.
  Use when asked to "ricorda", "ricordati", "segnati", "metti in memoria", "tieni presente che", "X ha accettato".
allowed-tools:
  - Bash
  - Read
  - Edit
triggers:
  - ricorda
  - ricordati
  - segnati
---

# ricorda: dove si scrive un fatto

La memoria è il vault (`~/ceo-vault/`). Un fatto si scrive **una volta, nel posto dove verrà cercato**, con le parole di Ale (non parafrasare numeri, nomi, date).

| Il fatto è… | Dove | Come |
|---|---|---|
| un cambio di stato dell'azienda (round, cliente, contratto, team, regolatorio, bando) | `~/ceo-vault/LEMONS_DIARIO.md`, **subito sotto la riga `<!-- VOCI -->`** (mai dentro l'intestazione) | `### AAAA-MM-GG — [tema] titolo` + 1-3 righe: importo, controparte, fonte ("Ale in sessione", "Ale da Telegram") |
| …e cambia il quadro dell'azienda | anche `~/ceo-vault/LEMONS.md`, la riga della sezione giusta | solo la riga che cambia, aggiornare `Aggiornato:` |
| un fatto di un tema preciso (uno studio, un partner, una gara, un bando, una persona) | il `00_MASTER.md` di quel tema (trovarlo: `grep -i <tema> ~/ceo-vault/_system/00_INDICE_VAULT.md`) | riga in **Stato** se lo cambia, sempre una riga nel Changelog del master |
| una definizione o una regola ferma ("X significa Y", "da oggi si fa Z") | `~/ceo-vault/LEMONS.md` §Definizioni ferme (dette da Ale) | una riga, con "(Ale, GG/MM)" |
| un dato anagrafico che cambia (IBAN, sede, P.IVA, prezzo) | la scheda in `~/ceo-vault/_system/sheets/` o `COMPANY_IDENTITY.json` | modificare il JSON, poi una riga nel diario |
| "X ha accettato" (collegamento LinkedIn) | `~/ceo-vault/BIZDEV/COLLEGAMENTI_LINKEDIN.md` | vedi sotto |
| una cosa che riguarda Ale: da fare, decisione che lo aspetta, scadenza, attesa da altri | Linear (team CEO) | la tiene Yugi, senza chiedere (Ale, 14/12; regole in `CLAUDE.md` §Task e Linear); un cambio di stato va comunque anche nel diario |
| un feedback di Ale su come lavorano agenti, pagine, messaggi o strumenti | `~/ceo-vault/_system/FEEDBACK_SISTEMA.md`, in testa | la regola generale che ne viene (Ale, 17/12) |
| una correzione di Ale a un testo su Lemons (cosa dire, cosa mettere davanti, una parola, un numero di casa) | `~/ceo-vault/LEMONS_NARRATIVA.md`, nella parte del pubblico; `~/ceo-vault/LEMONS.md` (sezione in testa) se cambia una regola generale | una riga con le sue parole e "(Ale, GG/MM)" |
| una correzione di Ale alla forma di una mail (lunghezza, saluto, chiusura, una parola) o di un post | `~/ceo-vault/_system/skills/email-drafts-lemons/references/STILE_ALE.md`; per un post `~/ceo-vault/MARKETING/LINKEDIN/01_PLAYBOOK.md` §8 | una riga con le sue parole e "(Ale, GG/MM)" |
| un modo di lavorare (preferenza, correzione di Ale a un'AI) | memoria di Claude, `~/ceo-vault/_system/memoria_claude/` | file `feedback_*.md` + riga in `MEMORY.md` |

Regole:
1. **Ora e data vere**: leggerle con `date` prima di scrivere. Mai inventarle né arrotondarle.
2. **Aggiungere, non ristrutturare**: diario e master crescono in testa; le voci vecchie non si riordinano. Il formato è quello delle voci che ci sono già.
3. **Numeri commerciali** (ARR, visori, strutture) non si scrivono mai a mano: stanno in `_LIVE_metrics.json`. Eccezione: i numeri di casa e quelli che Ale detta si scrivono come li dice, in `LEMONS.md` punto 7. Si registra il fatto, non il conteggio. **Proiezioni** non si registrano: stanno nei modelli finanziari.
4. Se il fatto contraddice qualcosa già scritto, si corregge il punto vecchio (non si aggiunge un secondo fatto in conflitto) e lo si dice ad Ale.
5. Una scheda che non esiste: chiedere dove, prima di crearla.
6. Alla fine dire ad Ale in una riga dove è stato scritto.

## "X ha accettato" (LinkedIn)

1. Aprire `BIZDEV/COLLEGAMENTI_LINKEDIN.md`, trovare la persona, segnare `inviata: sì` con la data di oggi.
2. Adattare la bozza assegnata alla persona: una riga su un suo post o una sua mossa recente (fonti nella scheda).
3. Dare ad Ale il testo da incollare. **Mai inviare nulla**: i messaggi LinkedIn li manda Ale a mano.
4. Tono: caldo, breve, niente vendita al primo messaggio, niente numeri commerciali, inglese per le aziende estere.
5. Se la persona non è in scheda: chiedere ad Ale scopo e testo prima di aggiungerla.
6. Se il messaggio presenta Lemons, la descrizione si ricompone dalla sezione «Come si presenta Lemons» in `~/ceo-vault/LEMONS.md` e da `~/ceo-vault/LEMONS_NARRATIVA.md`, nella parte del pubblico (angel e fondi §3.3, partner commerciali §3.5, pharma §3.6): le righe di `COLLEGAMENTI_LINKEDIN.md` con «immersive VR therapies» sono vecchie e non si copiano.
