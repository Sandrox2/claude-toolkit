---
name: make-pdf-lemons
description: >-
  Skill unica per fare documenti e PDF di Lemons in the Room, in locale. Prima chiede ad Ale quale template usare (documento, contratto Lemons, contratto serio, lettera su carta intestata, dossier MDR), poi prepara il Markdown nel formato del template, genera il PDF, lo controlla a vista e lo apre. Usare SEMPRE quando Ale chiede "fai un documento", "fammi un pdf", "fai il pdf", "genera pdf", "converti in pdf", "esporta pdf", "impaginalo", "prepara una lettera", "fai il contratto in pdf", o porta un .md da trasformare in documento Lemons. NON per slide/deck (make-slides-lemons), NON per Google Docs su Drive (drive-lemons).
allowed-tools:
  - Bash
  - Read
  - Write
  - Edit
  - AskUserQuestion
---

# make-pdf-lemons: documenti e PDF Lemons (skill unica)

Motore: `~/ceo-vault/_system/tools/lemons-docs/engine/render_v2.py` (pandoc + WeasyPrint, in locale).
Fac simile dei 5 template: rigenerabili con gli esempi qui sotto; riferimenti veri indicati per ognuno.

## Step 1: chiedi SEMPRE il template (Ale, 17/11/2026)

Prima di scrivere o generare, chiedi con **AskUserQuestion** (una domanda, max 4 opzioni: metti le 4
più adatte, il quinto resta su "Other"), mettendo per prima con "(Recommended)" quella che il tipo di
documento suggerisce. Per un contratto: Contratto Lemons (Recommended), Contratto serio, Documento, Lettera.
Dossier MDR tra le opzioni solo per materiale MDR.

| Template | Per cosa | Aspetto |
|---|---|---|
| **Documento** | proposte, report, piani, schede, documenti per persone, investitori o ospedali | sulla base del Contratto serio, con carattere e spaziatura più curati: Charter 10,3 giustificato, margini laterali 3 cm, una colonna, titolo centrato, titoli numerati in grassetto, solo nero e grigio, niente logo (`logo: si` nel front matter per averlo); tocchi discreti: filetti sottili, etichette in maiuscole piccole spaziate, aria. Fac simile: `ceo-vault/_system/_ops/templates/documento_lemons/esempio.pdf` |
| **Contratto Lemons** | contratti e accordi da mandare fuori (distribuzione, partner, clienti, fornitori); il preferito di Ale (17/11) | logo centrato, titolo maiuscolo spaziato, riquadri delle due parti, articoli in maiuscoletto, Georgia giustificato, "Pagina X di Y". Riferimento: `ceo-vault/_system/_ops/templates/contratto_lemons/esempio_en.pdf` (originale di Ale: `modello_originale.pdf`, stessa cartella) |
| **Contratto serio** | contratti sobri senza grafica: consulenze, commissioni, NDA, WFE | Georgia giustificato, niente logo, numero pagina in basso. Riferimento: `ceo-vault/PEOPLE/ALESSANDRO_CALZAVARA/_passati/LIR_Calzavara_PROPOSTA_commissione.pdf` |
| **Lettera** | lettere su carta intestata (una pagina) | logo, indirizzo, destinatario, data e rif., oggetto, firma, dati legali in fondo |
| **Dossier MDR** | documentazione regolatoria MDR | copertina a pagina intera con Fabbricante, EUDAMED e data |

Salta la domanda solo se Ale ha già nominato il template in questa richiesta.

## Step 2: prepara il .md nel formato del template

Se Ale dà un .md esistente, lavora su quello (non copiarlo altrove). Se il contenuto va scritto,
scrivilo prima (se il documento presenta Lemons: sezione «Come si presenta Lemons» in testa a `~/ceo-vault/LEMONS.md` e `~/ceo-vault/LEMONS_NARRATIVA.md` per cosa dire e per i numeri; per gli altri file da comporre `00_GUIDA.md` §8).
Dove salvare: regole del vault (`_system/_ops/REGOLE_VAULT.md`); mai sul Desktop se non lo chiede.

### Documento
Front matter facoltativo:
```markdown
---
kicker: Proposta di collaborazione        # etichetta sopra il titolo
title: Medical Affairs                    # altrimenti il primo "# Titolo" (taglia "| Created: ...")
lead: "Frase grande sotto il titolo."     # altrimenti il testo prima del primo ##
to: Per Mario Rossi · Novembre 2026
conf: Riservato                           # testata e piè di pagina; ometti se non serve
---
```
Ogni `##` è una sezione numerata. Marcatori per dare risalto ai contenuti chiave (Ale vuole risalto
a ruolo, aspettative, cifre; un MD normale esce comunque pulito):
1. `- **Chiave** testo` (elenco di sole voci col grassetto iniziale) → righe chiave | testo
2. `::: {.voce lettera="A" titolo="..."}` … `:::` → voce con lettera tra parentesi, come le premesse di un contratto (lettera facoltativa)
3. `::: {.cifra valore="10%"}` … `:::` → cifra in grassetto + spiegazione
4. `::: {.fase n="Fase 1" titolo="Direzione" quando="Nov-dic 2026"}` + elenco numerato → fase
5. `::: {.periodo quando="Dicembre 2026 · novembre 2027"}` → riga data + nota in corsivo
6. `::: chiusura` (riga finale) · `::: nota` (corsivo grigio) · `::: salto` (salto pagina)
7. `## Titolo {.newpage}` → sezione su pagina nuova · `[Etichetta]{.lab}` → etichetta piccola
8. `FIRMA_BLOCK` e `DATA_BLOCK: 17 novembre 2026` su riga singola
Esempio completo: `ceo-vault/PEOPLE/ALESSANDRO_CALZAVARA/PROPOSTA_RUOLO_MEDICAL_AFFAIRS.md`.

**Aspetto (Ale, 07-08/12/2026: «stile quelli che fa Fidanza, professionali, e quelli che ho fatto io per gli investitori, ma con tocchi discreti, non così tanto colore e disomogeneità; come il mio SAFE ma più leggibilità», poi «in questo spirito, ma sulla base di contratto serio nostro»).** Il documento è un Contratto serio reso più leggibile: testo che scorre, nessun colore. Versione in Charter approvata (Ale, 08/12: «mi piace»). Voci, cifre, fasi e periodi escono tutti nella stessa forma (chiave in grassetto a sinistra, testo a destra, senza filetti). C'è un solo tipo di riquadro, chiuso da due filetti sottili sopra e sotto; cambia solo l'etichetta in maiuscoletto:

| Marcatore | Etichetta | Quando |
|---|---|---|
| `::: inbreve` | In breve | sintesi in testa, prima del primo `##`: cosa si propone, quanto vale, cosa si chiede. In ogni documento sopra una pagina |
| `::: punto` | Punto chiave | la frase da portarsi via di una sezione |
| `::: azione` + elenco numerato | Da fare | passi, decisioni, chi e per quando; di solito ultima sezione |
| `::: attenzione` | Attenzione | rischio o vincolo che cambia la decisione |
| `::: cifre` + elenco `- **valore** etichetta` | (nessuna) | tre o quattro numeri in fila, tra gli stessi due filetti |
| `[Fatto]{.fatto}` `[Aperto]{.aperto}` `[A rischio]{.rischio}` | | stato dentro tabelle e righe, senza colore |

`titolo="..."` cambia l'etichetta (`::: {.azione titolo="Decisioni"}`); `lingua: en` nel front matter le mette in inglese.
Regole: un riquadro una cosa sola e poche righe, al massimo due per pagina; nessun colore, nessun fondo, nessun bordo chiuso. I marcatori si scelgono sul contenuto, senza chiedere.
Fac simile: `ceo-vault/_system/_ops/templates/documento_lemons/esempio.md`.
La griglia (Times, titolo di sezione a sinistra, cifre grandi; riferimento `ceo-vault/PEOPLE/ALESSANDRO_CALZAVARA/PROPOSTA_RUOLO_MEDICAL_AFFAIRS.pdf`) resta con `--stile griglia`, stessi marcatori: solo se Ale la chiede.

### Contratto Lemons
```markdown
---
title: Distribution Agreement            # titolo (maiuscolo spaziato in automatico)
sub: Draft for discussion · 17 November 2026   # riga corsiva sotto il titolo
lingua: en                               # en o it (default it): "Page/Pagina", "VAT/P.IVA", luogo e data
parte2: Distributor | [Ragione sociale] | [Sede] | VAT [numero]   # Etichetta | Nome | righe...
pre: Lemons and the Distributor are each referred to as a "Party"...  # frase corsiva sotto le parti
running: Distribution Agreement, Draft  # testata dalla pagina 2 (default: title)
firma2: [Nome] | [Ruolo], [Società]      # firma1 default: Alessandro Napoli | Presidente del CdA / CEO
---

## Scope and Appointment                 # articolo numerato da solo (o "## 3 Titolo" per forzare il numero)

1.1 Testo della clausola.                # "N.N " a inizio paragrafo = numero clausola in grassetto

(a) punto rientrato;                     # (a) (b) (c) a inizio riga, una riga vuota tra i punti

FIRME_BLOCK                              # luogo e data + due firme affiancate
```
Riquadro Lemons automatico da `_system/sheets/COMPANY_IDENTITY.json` (ragione sociale, sede, P.IVA, REA);
`parte1:` lo sostituisce. `## Titolo {.newpage}` = articolo su pagina nuova, `::: salto` = salto pagina.
Esempio completo: `ceo-vault/_system/_ops/templates/contratto_lemons/esempio_en.md`.

### Contratto serio
Markdown normale: intestazione LIR, premesse, `### Articolo N – Titolo`, elenchi numerati,
sotto-punti a/b/c con elenco indentato. Testo base dei contratti di consulenza:
`ceo-vault/_system/_ops/templates/contratto_consulenza/template.md`. Clausole rafforzate di default
(No Liability, No Veto, Cap chiaro). **Mai generare sopra un contratto firmato: file nuovo.**

### Lettera
```markdown
---
a: Dott. Mario Rossi | Direttore Sanitario | AOU Careggi | Largo Brambilla 3, 50134 Firenze
rif: LIR-2026-001                 # facoltativo
oggetto: Oggetto della lettera    # facoltativo
data: Firenze, 17 novembre 2026   # default: oggi
saluto: Cordiali saluti,          # default
firma: Alessandro Napoli | CEO & Co-Founder, Lemons in the Room   # default
---

Gentile Dott. Rossi,

testo in paragrafi.
```
Template: `ceo-vault/_system/_ops/templates/carta_intestata_lemons.html`. Pensata per una pagina. `lingua: en` mette «Subject» e «Ref.» al posto di «Oggetto» e «Rif.».

### Dossier MDR
Markdown normale con `# Titolo`. Parametri di copertina (chiedili): etichetta, sottotitolo,
EUDAMED (`IT-MF-000053057` solo per dossier MDR veri), fabbricante (default ragione sociale + sede + P.IVA),
data (default mese/anno corrente). Serve rete (Google Fonts).

## Step 3: genera

```bash
E=~/ceo-vault/_system/tools/lemons-docs/engine
python3 $E/render_v2.py /percorso/file.md                       # Documento (aggiungi --stile griglia per la griglia)
python3 $E/render_v2.py /percorso/file.md --stile contratto-lemons   # Contratto Lemons
python3 $E/render_v2.py /percorso/file.md --stile contratto-serio    # Contratto serio (vale anche --stile contratto)
python3 $E/render_v2.py /percorso/file.md --stile lettera       # Lettera
bash $E/render.sh /percorso/file.md 'ETICHETTA' 'SOTTOTITOLO' 'Documento' 'EUDAMED IT-MF-000053057' '' ''   # Dossier MDR
```
Il PDF esce accanto al .md, stesso nome.

## Step 4: controlla a vista, poi apri

```bash
pdftoppm -r 45 -png /percorso/file.pdf <cartella scratch>/pdfcheck   # poi Read delle pagine
```
Cerca: titoli soli in fondo pagina, pagine mezze vuote, testo che esce dalla pagina (lettera > 1 pagina).
Correggi con `{.newpage}` / `::: salto`, oppure accorciando. Poi `open /percorso/file.pdf` e scrivi ad Ale
il percorso del PDF, il template usato e il numero di pagine.

## Cosa Ale ha bocciato (non riproporre)
Copertina poster sui documenti; stile colorato o "scherzoso" (pallini arancio, pastiglie viola);
fondi grigi e riquadri senza funzione ("confusionario"); titoli in font sottili e allungati (Source Serif Display).
(Ale, 07/12) Bocciata la versione con riquadri a fondo colorato e tre colori (arancio, viola, rosso): «così tanto colore e disomogeneità». (Ale, 08/12) «Ancora non il max»: la versione sulla base del Contratto Lemons (logo centrato, etichette viola, riquadri bordati, filetti tra le righe). Il riferimento è il Contratto serio.

## Note tecniche
1. Dipendenze: `pandoc`, `weasyprint` (brew) e `pdftoppm`. Il motore è `pandoc` poi WeasyPrint.
2. WeasyPrint: i flexbox non si spezzano bene tra pagine (le sezioni usano float); `font-weight` a intervalli non valido.
3. v1 (`render.sh` + `templates/lemons_template.html`, solo dossier MDR): importa Inter e Source Serif 4 da Google Fonts al momento del render, quindi serve rete. Il titolo di copertina è il primo `# Titolo`; con META_VALUE vuoto la copertina ha due colonne (Fabbricante e Data) invece di tre; il logo in bianco e nero è un file a parte (`assets/logo_dark.png`: `filter: grayscale()` non funziona in WeasyPrint); una lista vuole la riga vuota prima, sennò pandoc non la vede.
4. Se si tocca `render.sh`: usare il comando `weasyprint` (il modulo `python3 -m weasyprint` non c'è); su macOS le `X` di `mktemp` vanno in fondo al nome.
5. Un PDF che non esce o esce senza stile: controllare prima il template e il messaggio di errore, non dare la colpa a WeasyPrint.
