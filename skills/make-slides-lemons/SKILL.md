---
name: make-slides-lemons
description: >-
  Fa slide e deck di Lemons in the Room in PDF, in locale, in due stili: quello del pitch (sempre, se Ale non dice altro) e lo «stile Ale» blu su crema, solo se lo chiede. Usare per investor update, pitch, deck del team, presentazioni: «fai una slide», «fai un deck», «crea una presentazione», «genera slide su X», «fai il deck in stile Ale», «come Strategea», «quel Canva». NON per documenti e PDF di testo (make-pdf-lemons).
allowed-tools:
  - Bash
  - Read
  - Write
---

# make-slides-lemons: deck branded Lemons, in locale

Genera PDF 16:9 con lo stile ufficiale Lemons in the Room (pitch/investor style).
Stack: HTML (scritto da Claude) → link a `lemons_brand.css` → Chromium (Playwright) → PDF.
Engine e stile vivono in `~/ceo-vault/_system/tools/lemons-slides/` (unica fonte:
mai ridefinire stile nell'HTML del deck, solo contenuto e classi layout).

**Due stili, un motore.** Sotto c'è lo stile del pitch, che vale sempre. Se Ale chiede lo «stile Ale» («questo stile», «come Strategea», «quel Canva») si legge `references/stile_ale.md` accanto a questo file: cambia l'aspetto, il resto vale uguale.

Questo NON è il motore documenti (WeasyPrint/Inter+Source Serif): deck e doc sono
due sistemi separati con scopi diversi: deck = pitch/investor (poche parole, card,
chip, pill), doc = istituzionale/formale (prosa, tabelle, firma). Per documenti
usare la skill `make-pdf-lemons`.

## Lingua

Deck in **INGLESE di default**. Italiano solo se l'utente lo chiede esplicitamente
("fai il deck in italiano"). Se il brief è in italiano ma non specifica la lingua,
l'output resta comunque inglese.

## Densità testo: LEGGE

Queste sono slide da pitch, NON un documento. Poche parole per slide:
1. **No bullet list.** `.chip` (fondo viola chiaro) per focus/aree, `.pill` (fondo arancio chiaro) per KPI, sempre con la scritta nera.
2. Ogni chip/pill: un'etichetta corta, max ~10 parole.
3. Un'idea per slide. Se una slide spiega due cose, farne due.
4. Headline: max ~8 parole. Eyebrow: 2-4 parole.
5. Se una card sembra vuota con poco testo, è CORRETTO: aumentare il font (`.card vc`,
  body 18-20px), NON aggiungere testo per riempirla.

## Workflow

### Step 1: Contenuto e struttura

Determina dal contesto: titolo/argomento del deck, 3-6 slide (cover, 1-3 contenuto,
closing), dati/numeri da mostrare. Se poco chiaro, chiedi.

Se il deck presenta Lemons, cosa dire e in che ordine lo decide lo standard di narrativa
(Ale, 28/11/2026): sezione «Come si presenta Lemons» in testa a `~/ceo-vault/LEMONS.md` e, per il pubblico,
`~/ceo-vault/LEMONS_NARRATIVA.md`. Questa skill decide solo la forma.

### Step 2: Scrivi l'HTML

Scrivi il file HTML dove vuoi (es. `deck_NOME.html` nella cartella scratch). Per gli asset di brand usa i
**segnaposto**, mai path assoluti: il motore li risolve al render, quindi il deck resta
valido su qualunque macchina e qualunque utente.

```html
<link rel="stylesheet" href="{{BRAND_CSS}}">
<img class="logo-tr" src="{{LOGO}}">
```

Segnaposto disponibili: `{{BRAND_CSS}}`, `{{LOGO}}` (colore), `{{LOGO_WHITE}}`.

**Perché:** un path assoluto verso il CSS di un'altra macchina non si carica, e il deck esce senza font e
senza logo senza fermarsi (PDF di circa 50 KB invece di 2.600 KB). `render_deck.py` ripara i deck vecchi con
i path assoluti e **avvisa su stderr** se un asset non carica o se nessun `@font-face` è stato caricato.

Usa SOLO i pattern esistenti (vedi `engine/example_team_deck.html` per riferimento
completo): `.slide.cover`, `.slide.closing`, `.grid.g2/g3` di `.card`, `.row` con `.card cream vc`
+ `.fill`, `.org`/`.orgv` per org chart, `.chips`/`.pills` per etichette (mai `<ul>`/`<li>`).

**Una sola card di contenuto sotto `.head`:** NON dargli `style="flex:1"`: riempirebbe
tutta l'altezza residua della slide anche se il contenuto (es. una riga di chip) è
minuscolo, lasciando un vuoto enorme sopra. Lasciala sizzare al contenuto, o usa
`.row`/`.grid` con almeno 2 card affiancate (vedi Gotcha "Card troppo vuote").

**Cover (layout bloccato):** `<div class="pad">` senza `justify-content` inline:
il CSS ancora il contenuto in basso (poster style, non centrato/top). Markup:
eyebrow → `.h1` → `<div class="rule"></div>` → `.subtitle`, nessuno stile inline su
nessuno di questi (font-size, justify-content compresi). Vedi `example_team_deck.html`.

Logo: sempre colore, `<img class="logo-tr" src="{{LOGO}}">`. In copertina mai testo bianco né logo bianco: sul crema non si vedono.

**Numeri in una griglia** (Ale, 29/07: il numero arancione gigante era «troppo giocoso»): `.grid g3` di `.card stat-card`, numero nero, arancione solo il puntino. Le tre zone hanno altezza fissa, così `14`, `€480k` e `92%` poggiano sulla stessa linea.

```html
<div class="card stat-card">
  <div class="dot-zone"><div class="dot"></div></div>
  <div class="num-zone"><div class="stat">14</div></div>
  <div class="lbl-zone"><div class="stat-label">Hospitals live</div></div>
</div>
```

**Niente vuoti**: mai altezze fisse sulle aree di contenuto (`.fill`, `.grid`, `.row` prendono lo spazio che resta sotto `.head`); un solo blocco di testo in una card vuole `.card vc`, testo più pillole `.card between`; una `.hbox` sotto una griglia va per ultima.

### Step 3: Render

```bash
~/.ale/venvs/render/bin/python \
  ~/ceo-vault/_system/tools/lemons-slides/engine/render_deck.py \
  "<cartella scratch>/deck_NOME.html" "PERCORSO_OUTPUT.pdf"

open "PERCORSO_OUTPUT.pdf"
```

Playwright + Chromium vivono in `~/.ale/venvs/render/`: **usare quel python**, non
quello di sistema (che non ha playwright).

**Controlla sempre le due righe di output:**

```
OK -> ....pdf  (2599 KB)
   riferimenti risolti: 8 · font: ['Bricolage:loaded']
```

`font: NESSUNO` o un avviso `asset non caricati` significa deck **non brandizzato**: non
consegnarlo, sistema il riferimento.

### Step 4: Conferma

Riporta: `Deck generato: PERCORSO_OUTPUT.pdf`. Se una card sembra vuota o sbilanciata,
segnalalo (vedi Gotcha).

## Gotcha noti

1. **Font "Q" con coda lunga**: Bricolage Grotesque disegna la "Q" con una coda
  orizzontale lunga a tutti i pesi e può sembrare un sottolineato involontario
  (es. "Q3 2026"). NON è un bug CSS, è la forma del glifo. Non fixabile senza
  cambiare font per quella lettera: solo da tenere a mente in cover/eyebrow con "Q".
2. **Card troppo vuote**: se una stat-card o card-testo lascia troppo spazio bianco,
  non è un problema di allineamento verticale (helper `.vc`/`.center` già gestiscono
  quello): è che il contenuto è troppo poco per la card. Bump font o aggiungi un
  elemento secondario (delta %, nota), non allungare il testo artificialmente.
3. **Mai restyle inline nel deck HTML**: se uno stile sembra sbagliato, il fix va in
  `engine/lemons_brand.css`, non in uno style inline nella slide.
4. **Mai bullet list**: sempre chip/pill.
5. **Mai trattino lungo nel testo di una slide** (Ale, 20/09: «non voglio mai vederlo»): virgola, punto o due punti.

## Reference

1. Engine + stile: `~/ceo-vault/_system/tools/lemons-slides/engine/lemons_brand.css` (unica fonte)
2. Runtime: `~/.ale/venvs/render/bin/python` (playwright + chromium)
3. Font: `assets/fonts/BricolageGrotesque-Regular.ttf`, referenziato dal CSS con path **relativo**; i font del brand sono anche in `~/Library/Fonts/lemons-brand/`
4. Renderer: `~/ceo-vault/_system/tools/lemons-slides/engine/render_deck.py`
5. Esempio completo: `~/ceo-vault/_system/tools/lemons-slides/engine/example_team_deck.html`
6. **Colori: quelli del brandbook** (`~/ceo-vault/MARKETING/BRANDBOOK_2025-12.pdf`; Ale, 22/12/2026): arancio `#FF8731`, nero `#03091B`, viola `#8756FA`, fondo `#FFF5EE`.
   6.1 Titoli e numeri neri. L'arancio va su forme, linee e una parola chiave di un titolo; il viola è il secondo accento, poco.
   6.2 Le scritte piccole sono sempre nere o grigie: l'arancio su crema ha contrasto 2,2 e non si legge. Vale anche per uno stile scritto a mano nel deck.
   6.3 Un deck fatto prima e rigenerato adesso esce con questi colori: le classi hanno gli stessi nomi.
   6.4 Font unico Bricolage Grotesque (variable, 200-900), slide 1280×720.
