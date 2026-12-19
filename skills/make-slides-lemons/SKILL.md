---
name: make-slides-lemons
description: >-
  Genera slide/deck branded Lemons in the Room con la skill lemons-slides IN LOCALE su megamac (Chromium/Playwright + Bricolage Grotesque). Usare per: investor update, pitch, team deck, presentazioni. Trigger: "fai una slide", "fai un deck", "crea una presentazione", "genera slide su X".
allowed-tools:
  - Bash
  - Read
  - Write
---

# make-slides-lemons — Deck branded Lemons, in locale

Genera PDF 16:9 con lo stile ufficiale Lemons in the Room (pitch/investor style).
Stack: HTML (scritto da Claude) → link a `lemons_brand.css` → Chromium (Playwright) → PDF.
Engine e stile vivono in `~/ceo-vault/_system/tools/lemons-slides/`, in locale dal 29/08 (unica fonte —
mai ridefinire stile nell'HTML del deck, solo contenuto e classi layout).

Questo NON è il motore documenti (WeasyPrint/Inter+Source Serif) — deck e doc sono
due sistemi separati con scopi diversi: deck = pitch/investor (poche parole, card,
chip, pill), doc = istituzionale/formale (prosa, tabelle, firma). Per documenti
usare la skill `make-pdf-lemons`.

## Lingua

Deck in **INGLESE di default**. Italiano solo se l'utente lo chiede esplicitamente
("fai il deck in italiano"). Se il brief è in italiano ma non specifica la lingua,
l'output resta comunque inglese.

## Densità testo — LEGGE

Queste sono slide da pitch, NON un documento. Poche parole per slide:
- **No bullet list.** `.chip` (pillola navy) per focus/aree, `.pill` (pillola arancione) per KPI.
- Ogni chip/pill: un'etichetta corta, max ~10 parole.
- Un'idea per slide. Se una slide spiega due cose, farne due.
- Headline: max ~8 parole. Eyebrow: 2-4 parole.
- Se una card sembra vuota con poco testo, è CORRETTO — aumentare il font (`.card vc`,
  body 18-20px), NON aggiungere testo per riempirla.

## Workflow

### Step 1 — Contenuto e struttura

Determina dal contesto: titolo/argomento del deck, 3-6 slide (cover, 1-3 contenuto,
closing), dati/numeri da mostrare. Se poco chiaro, chiedi.

Se il deck presenta Lemons, cosa dire e in che ordine lo decide lo standard di narrativa
(Ale, 28/11/2026): sezione «Come si presenta Lemons» in testa a `~/ceo-vault/LEMONS.md` e, per il pubblico,
`~/ceo-vault/LEMONS_NARRATIVA.md`. Questa skill decide solo la forma.

### Step 2 — Scrivi l'HTML

Scrivi il file HTML dove vuoi (es. `/tmp/deck_NOME.html`). Per gli asset di brand usa i
**segnaposto**, mai path assoluti: il motore li risolve al render, quindi il deck resta
valido su qualunque macchina e qualunque utente.

```html
<link rel="stylesheet" href="{{BRAND_CSS}}">
<img class="logo-tr" src="{{LOGO}}">
```

Segnaposto disponibili: `{{BRAND_CSS}}`, `{{LOGO}}` (colore), `{{LOGO_WHITE}}`.

**Perché (fix 29/08):** prima la skill imponeva `file:///Users/ale/...`, l'home di Filip.
Su megamac quel CSS non si carica **affatto**: il deck esce senza font e senza logo, e
senza errore — solo un PDF sbagliato. Misurato: `document.fonts` vuoto, 3 richieste
fallite, PDF 51 KB invece di 2.599 KB. `render_deck.py` ora ripara anche i deck vecchi
scritti con i path di Filip, e **avvisa su stderr** se un asset non carica o se nessun
`@font-face` è stato caricato.

Usa SOLO i pattern esistenti (vedi `engine/example_team_deck.html` per riferimento
completo): `.slide.cover`, `.slide.closing`, `.grid.g2/g3` di `.card`, `.row` con `.card cream vc`
+ `.fill`, `.org`/`.orgv` per org chart, `.chips`/`.pills` per etichette (mai `<ul>`/`<li>`).

**Una sola card di contenuto sotto `.head`:** NON dargli `style="flex:1"` — riempirebbe
tutta l'altezza residua della slide anche se il contenuto (es. una riga di chip) è
minuscolo, lasciando un vuoto enorme sopra. Lasciala sizzare al contenuto, o usa
`.row`/`.grid` con almeno 2 card affiancate (vedi Gotcha "Card troppo vuote").

**Cover (layout locked 29/07):** `<div class="pad">` senza `justify-content` inline —
il CSS ancora il contenuto in basso (poster style, non centrato/top). Markup:
eyebrow → `.h1` → `<div class="rule"></div>` → `.subtitle`, nessuno stile inline su
nessuno di questi (font-size, justify-content compresi). Vedi `example_team_deck.html`.

Logo: sempre colore, `<img class="logo-tr" src="{{LOGO}}">`.

### Step 3 — Render

```bash
~/.ale/venvs/render/bin/python \
  ~/ceo-vault/_system/tools/lemons-slides/engine/render_deck.py \
  "/tmp/deck_NOME.html" "PERCORSO_OUTPUT.pdf"

open "PERCORSO_OUTPUT.pdf"
```

Playwright + Chromium vivono in `~/.ale/venvs/render/` — **usare quel python**, non
quello di sistema (che non ha playwright).

**Controlla sempre le due righe di output:**

```
OK -> ....pdf  (2599 KB)
   riferimenti risolti: 8 · font: ['Bricolage:loaded']
```

`font: NESSUNO` o un avviso `asset non caricati` significa deck **non brandizzato**: non
consegnarlo, sistema il riferimento.

### Step 4 — Conferma

Riporta: `Deck generato: PERCORSO_OUTPUT.pdf`. Se una card sembra vuota o sbilanciata,
segnalalo (vedi Gotcha).

## Gotcha noti

- **Font "Q" con coda lunga**: Bricolage Grotesque disegna la "Q" con una coda
  orizzontale lunga a tutti i pesi — può sembrare un sottolineato involontario
  (es. "Q3 2026"). NON è un bug CSS, è la forma del glifo. Non fixabile senza
  cambiare font per quella lettera — solo da tenere a mente in cover/eyebrow con "Q".
- **Card troppo vuote**: se una stat-card o card-testo lascia troppo spazio bianco,
  non è un problema di allineamento verticale (helper `.vc`/`.center` già gestiscono
  quello) — è che il contenuto è troppo poco per la card. Bump font o aggiungi un
  elemento secondario (delta %, nota), non allungare il testo artificialmente.
- **Mai restyle inline nel deck HTML** — se uno stile sembra sbagliato, il fix va in
  `engine/lemons_brand.css`, non in uno style inline nella slide.
- **Mai bullet list** — sempre chip/pill.
- **Mai trattino lungo (—) nel testo di una slide** (Ale, 20/09: «non voglio mai vederlo»): virgola, punto o due punti.

## Reference

- Engine + stile: `~/ceo-vault/_system/tools/lemons-slides/engine/lemons_brand.css` (unica fonte)
- Runtime: `~/.ale/venvs/render/bin/python` (playwright + chromium)
- Font: `assets/fonts/BricolageGrotesque-Regular.ttf`, referenziato dal CSS con path **relativo**
- Renderer: `~/ceo-vault/_system/tools/lemons-slides/engine/render_deck.py`
- Esempio completo: `~/ceo-vault/_system/tools/lemons-slides/engine/example_team_deck.html`
- Brand facts: arancione `#F05A28`, navy `#182B6A`, magenta `#D0358A`, crema `#FAF5ED`,
  font unico Bricolage Grotesque (variable, 200-900), slide 1280×720.
