#!/usr/bin/env python3
"""Lemons docs v2 | MD -> HTML -> PDF (WeasyPrint).

Uso: python3 render_v2.py file.md [--stile documento|griglia|contratto-lemons|contratto-serio|lettera] [--out file.pdf] [--html file.html]
  documento (default): dal 08/12/2026 sulla base del Contratto serio (templates/lemons_doc.css): Georgia 11.5
    giustificato, una colonna, nero e grigio, niente logo (front matter "logo: si" per averlo).
  griglia: lo stile a sezioni del 17/11/2026 (templates/lemons_v2.css, Times, titoli a sinistra). Stessi marcatori.
  contratto-lemons: logo, titolo maiuscolo, riquadri parti, articoli in maiuscoletto (vedi build_contratto_lemons).
  contratto-serio (alias storico: contratto): Georgia giustificato, niente logo (template contratto_consulenza).
  lettera: carta intestata (_system/_ops/templates/carta_intestata_lemons.html); front matter
    a: Nome | Ruolo | Struttura | Indirizzo   data: (default oggi)   rif:   oggetto:
    saluto: (default Cordiali saluti,)   firma: Nome | Ruolo; corpo = paragrafi.

Markdown supportato (vedi ../SKILL.md, sezione v2):
  front matter opzionale tra --- e ---:
    kicker: Proposta di collaborazione     (etichetta sopra il titolo)
    title:  Medical Affairs                (altrimenti il primo "# Titolo")
    lead:   frase grande sotto il titolo   (altrimenti il testo prima del primo ##)
    to:     Per Mario Rossi · Novembre 2026
    conf:   Riservato                      (in testata e piè di pagina; vuoto = niente)
    running: testo in alto a sinistra dalla pagina 2 (default: title)
  ## Titolo sezione            -> sezione numerata 01, 02... (un "1. " iniziale viene tolto)
  ## Titolo {.newpage}         -> la sezione parte su pagina nuova
  - **Chiave** testo           -> elenco di sole voci con grassetto iniziale = righe chiave | testo
  ::: {.voce lettera="A" titolo="..."}   blocco con lettera grande (lettera facoltativa)
  ::: {.cifra valore="10%"}              cifra grande + spiegazione
  ::: {.fase n="Fase 1" titolo="Direzione" quando="Nov-dic 2026"}   fase con elenco
  ::: {.periodo quando="Dicembre 2026 · novembre 2027"}            riga data + nota
  ::: chiusura   riga finale senza chiave        ::: nota   nota in corsivo grigio
  ::: salto      salto pagina                    [Come lo misuriamo]{.lab}  etichetta
  Riquadri (08/12/2026): un tipo solo, due filetti sopra e sotto; cambia l'etichetta. titolo="..." la sostituisce:
  ::: inbreve     sintesi (prima del primo ## esce sotto la testata)
  ::: punto       il messaggio chiave     ::: azione   cosa fare     ::: attenzione  rischio o vincolo
  ::: cifre + elenco "- **valore** etichetta"      fila di cifre affiancate
  [Fatto]{.fatto} [Aperto]{.aperto} [A rischio]{.rischio}   etichette di stato (senza colore)
  lingua: en nel front matter -> etichette dei riquadri in inglese
  FIRMA_BLOCK / DATA_BLOCK: 17 novembre 2026     come nella v1
"""
import html as H
import os
import re
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS = os.path.join(ROOT, "templates", "lemons_doc.css")      # documento: sulla base del Contratto serio (08/12/2026)
CSS_GRIGLIA = os.path.join(ROOT, "templates", "lemons_v2.css")  # griglia a sezioni del 17/11/2026
LOGO = os.path.join(ROOT, "assets", "logo.png")
LETTERA_HTML = os.path.expanduser("~/ceo-vault/_system/_ops/templates/carta_intestata_lemons.html")
LOGO_DARK = os.path.join(ROOT, "assets", "logo_dark.png")
CONTRATTO_CSS = os.path.expanduser("~/ceo-vault/_system/_ops/templates/contratto_consulenza/style.css")


def front_matter(md):
    meta = {}
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", md, re.S)
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip().lower()] = v.strip().strip('"')
        md = md[m.end():]
    if "title" not in meta:
        t = re.search(r"^# (.+)$", md, re.M)
        if t:
            meta["title"] = re.split(r"\s+\|\s+", re.sub(r"\*\*", "", t.group(1)))[0].strip()
            md = md[: t.start()] + md[t.end():]
    return meta, md


def pandoc(md):
    r = subprocess.run(
        ["pandoc", "--from", "markdown", "--to", "html5", "--syntax-highlighting=none"],
        input=md, capture_output=True, text=True, check=True,
    )
    return r.stdout


def inline(md_text):
    """Markdown inline (per gli attributi dei blocchi) -> HTML senza <p>."""
    out = pandoc(md_text).strip()
    return re.sub(r"^<p>(.*)</p>$", r"\1", out, flags=re.S)


def attr(attrs, name):
    m = re.search(r'data-%s="([^"]*)"' % name, attrs) or re.search(r'\b%s="([^"]*)"' % name, attrs)
    return inline(H.unescape(m.group(1))) if m else ""


def strip_p(s):
    s = s.strip()
    if s.count("<p>") == 1 and s.startswith("<p>") and s.endswith("</p>"):
        return s[3:-4]
    return s


# riquadri (07/12/2026): un tipo solo, cambia l'etichetta. (it, en)
ETICHETTE = {
    "inbreve": ("In breve", "In short"),
    "punto": ("Punto chiave", "Key point"),
    "azione": ("Da fare", "Next steps"),
    "attenzione": ("Attenzione", "Watch out"),
}
BLOCCHI = "voce|cifra|cifre|fase|periodo|chiusura|nota|salto|" + "|".join(ETICHETTE)


def components(body, en=False):
    def row(cls, k, v):
        return f'<div class="r {cls}"><div class="k">{k}</div><div class="v">{v}</div></div>'

    def div(m):
        cls, attrs, inner = m.group(1), m.group(2), m.group(3)
        if cls == "voce":
            L = attr(attrs, "lettera")
            k = (f'<span class="L">{L}</span>' if L else "") + f'<b>{attr(attrs, "titolo")}</b>'
            return row("exp", k, inner)
        if cls == "cifra":
            return row("fig", f'<span class="big">{attr(attrs, "valore")}</span>', strip_p(inner))
        if cls == "fase":
            k = (f'<span class="f">{attr(attrs, "n")}</span><b>{attr(attrs, "titolo")}</b>'
                 f'<span class="d">{attr(attrs, "quando")}</span>')
            return row("ph", k, inner)
        if cls == "periodo":
            return row("per", attr(attrs, "quando"), strip_p(inner))
        if cls == "chiusura":
            return row("close last", "", strip_p(inner))
        if cls == "nota":
            return f'<div class="note">{inner}</div>'
        if cls == "salto":
            return '<div class="salto"></div>'
        if cls in ETICHETTE:
            lab = attr(attrs, "titolo") or ETICHETTE[cls][1 if en else 0]
            return f'<div class="box {cls}"><span class="bl">{lab}</span>{inner}</div>'
        if cls == "cifre":
            tiles = []
            for it in re.findall(r"<li>(.*?)</li>", inner, re.S):
                km = re.match(r"\s*<strong>(.*?)</strong>\s*(.*)$", strip_p(it), re.S)
                if km:
                    tiles.append(f'<div class="t"><span class="big">{km.group(1)}</span>'
                                 f'<span class="d">{km.group(2)}</span></div>')
            return f'<div class="tiles">{"".join(tiles)}</div>'
        return m.group(0)

    body = re.sub(r'<div class="(%s)"([^>]*)>(.*?)</div>' % BLOCCHI, div, body, flags=re.S)

    # elenco di sole voci "**Chiave** testo" -> righe chiave | testo
    def kv_list(m):
        items = re.findall(r"<li>(.*?)</li>", m.group(1), re.S)
        rows = []
        for it in items:
            it = strip_p(it)
            km = re.match(r"\s*<strong>(.*?)</strong>\s*[:.]?\s*(.*)$", it, re.S)
            if not km:
                return m.group(0)
            k = km.group(1).rstrip(".:")
            rows.append(f'<div class="r"><div class="k"><b>{k}</b></div><div class="v">{km.group(2)}</div></div>')
        return "\n".join(rows)

    body = re.sub(r"<ul>\s*((?:<li>\s*(?:<p>)?<strong>.*?</li>\s*)+)</ul>", kv_list, body, flags=re.S)
    body = body.replace("<ol type=\"1\">", "<ol>")
    return body


VOID = {"br", "hr", "img", "input", "meta", "link", "col", "wbr"}


def split_first(html):
    """Divide l'HTML nel primo elemento di primo livello e il resto."""
    depth, started = 0, False
    for m in re.finditer(r"<(/?)([a-zA-Z0-9]+)[^>]*?(/?)>", html):
        closing, tag, selfc = m.group(1), m.group(2).lower(), m.group(3)
        if tag in VOID or selfc:
            if depth == 0 and started is False:
                return html[: m.end()], html[m.end():]
            continue
        depth += -1 if closing else 1
        started = True
        if depth == 0:
            return html[: m.end()], html[m.end():]
    return html, ""


FIRMA = (
    '<div class="firma"><span class="lab">Luogo e data</span>'
    '<p>Firenze, ______________________</p>'
    '<span class="lab" style="margin-top:6mm">Firma</span><div class="linea"></div>'
    '<div class="nome">Alessandro Napoli</div>'
    '<div class="ruolo">CEO, Lemons in the Room</div></div>'
)


def build(md_path, griglia=False):
    md = open(md_path, encoding="utf-8").read()
    meta, md = front_matter(md)
    body = pandoc(md)
    body = body.replace("<p>FIRMA_BLOCK</p>", FIRMA)
    body = re.sub(r"<p>DATA_BLOCK:\s*(.*?)</p>", r'<p class="doc-date">\1</p>', body)

    en = meta.get("lingua", "it").lower().startswith("en")
    parts = re.split(r"(<h2[^>]*>.*?</h2>)", body, flags=re.S)
    intro, secs, n = parts[0].strip(), [], 0
    # riquadri e cifre scritti prima della prima sezione: a tutta larghezza sotto la testata
    alto = re.findall(r'<div class="(?:cifre|%s)"[^>]*>.*?</div>' % "|".join(ETICHETTE), intro, flags=re.S)
    for a in alto:
        intro = intro.replace(a, "")
    intro = intro.strip()
    alto = components("".join(alto), en)
    for i in range(1, len(parts), 2):
        h2, content = parts[i], parts[i + 1]
        t = re.sub(r"<[^>]+>", "", re.sub(r"^<h2[^>]*>|</h2>$", "", h2, flags=re.S)).strip()
        t = " ".join(t.split())
        num = re.match(r"(\d+)\.\s*(.*)", t)
        n = int(num.group(1)) if num else n + 1
        t = num.group(2) if num else t
        cls = "sec" + (" first" if not secs else "") + (" newpage" if "newpage" in h2 else "")
        nn = f"{n:02d}"
        first, rest = split_first(components(content, en).strip())
        rail = f'<div class="rail"><span class="n">{nn if griglia else f"{n}."}</span><h2>{t}</h2></div>'
        secs.append(
            f'<div class="{cls}" data-n="{nn}" data-t="{H.escape(t)}">'
            f'<div class="keep">{rail}<div class="body">{first}</div></div>'
            + (f'<div class="body">{rest}</div>' if rest.strip() else "")
            + "</div>"
        )

    title = meta.get("title", os.path.splitext(os.path.basename(md_path))[0])
    conf = meta.get("conf", "")
    lead = meta.get("lead")
    lead_html = inline(lead) if lead else intro
    kicker = meta.get("kicker", "")
    to = meta.get("to", "")
    running = meta.get("running", re.sub(r"<[^>]+>", "", title))
    footer = "Lemons in the Room" + (f" · {conf}" if conf else "")

    strings = (
        f'<div class="strings" data-title="{H.escape(running)}" data-footer="{H.escape(footer)}"'
        f' data-pagina="{"Page" if en else "Pagina"}" data-di="{"of" if en else "di"}"></div>'
    )
    # documento: come il Contratto serio, niente logo; "logo: si" nel front matter lo mette, piccolo e centrato
    con_logo = griglia or meta.get("logo", "").lower() in ("si", "sì", "yes", "true")
    mast = (f'<div class="mast">' + (f'<img src="file://{LOGO}">' if con_logo else "")
            + f'<span class="lab">{conf}</span></div>')
    kick = f'<div class="lab">{kicker}</div>' if kicker else ""
    lead_d = f'<div class="lead">{lead_html}</div>' if lead_html else ""
    to_d = f'<div class="to">{to}</div>' if to else ""
    alto_d = f'<div class="alto">{alto}</div>' if alto else ""
    if griglia:
        head = f'{strings}{mast}{kick}<h1>{title}</h1><div class="acc"></div>{lead_d}{to_d}{alto_d}'
    else:
        # professionale: testata centrata chiusa da un filetto, poi sintesi e riquadri
        head = f'{strings}<div class="head">{mast}{kick}<h1>{title}</h1>{to_d}</div>{lead_d}{alto_d}'
    return (
        f'<!doctype html><html lang="{"en" if en else "it"}"><head><meta charset="utf-8">'
        f'<link rel="stylesheet" href="file://{CSS_GRIGLIA if griglia else CSS}"></head>'
        f'<body>{head}{"".join(secs)}</body></html>'
    )


MESI = ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio",
        "agosto", "settembre", "ottobre", "novembre", "dicembre"]


def build_lettera(md_path):
    """Carta intestata: front matter a / data / rif / oggetto / saluto / firma, corpo = paragrafi."""
    import datetime
    md = open(md_path, encoding="utf-8").read()
    meta, md = front_matter(md)
    oggi = datetime.date.today()
    data = meta.get("data", f"Firenze, {oggi.day} {MESI[oggi.month - 1]} {oggi.year}")
    rif = meta.get("rif", "")
    dest = [x.strip() for x in meta.get("a", "").split("|") if x.strip()]
    firma = [x.strip() for x in meta.get("firma", "Alessandro Napoli | CEO & Co-Founder, Lemons in the Room").split("|")]
    page = open(LETTERA_HTML, encoding="utf-8").read()
    page = re.sub(r'<img src="[^"]*"', f'<img src="file://{LOGO_DARK}"', page, count=1)
    rec = (f'<div class="name">{dest[0]}</div>' + "<br>".join(dest[1:])) if dest else ""
    page = re.sub(r'(<div class="recipient">).*?(</div>\s*<div class="date-ref">)', lambda m: m.group(1) + rec + "</div>\n    " + m.group(2)[6:], page, flags=re.S)
    page = re.sub(r'(<div class="date-ref">).*?(</div>)', lambda m: m.group(1) + data + (f"<br>Rif. {rif}" if rif else "") + m.group(2), page, count=1, flags=re.S)
    page = re.sub(r'(<div class="subject-text">).*?(</div>)', lambda m: m.group(1) + inline(meta.get("oggetto", "")) + m.group(2), page, count=1, flags=re.S)
    if meta.get("lingua", "it").lower().startswith("en"):
        page = page.replace('<div class="subject-label">Oggetto</div>', '<div class="subject-label">Subject</div>', 1).replace("<br>Rif. ", "<br>Ref. ", 1)
    if not meta.get("oggetto"):
        page = re.sub(r'<div class="subject">.*?</div>\s*</div>', "", page, count=1, flags=re.S)
    body = pandoc(md.strip())
    page = re.sub(r'(<div class="body">).*?(</div>)', lambda m: m.group(1) + body + m.group(2), page, count=1, flags=re.S)
    page = re.sub(r'(<div class="sign-closing">).*?(</div>)', lambda m: m.group(1) + meta.get("saluto", "Cordiali saluti,") + m.group(2), page, count=1, flags=re.S)
    page = re.sub(r'(<div class="sign-name">).*?(</div>)', lambda m: m.group(1) + firma[0] + m.group(2), page, count=1, flags=re.S)
    page = re.sub(r'(<div class="sign-role">).*?(</div>)', lambda m: m.group(1) + (" ".join(firma[1:])) + m.group(2), page, count=1, flags=re.S)
    return page


CONTRATTO_LEMONS_CSS = os.path.join(ROOT, "templates", "contratto_lemons.css")
IDENTITY = os.path.expanduser("~/ceo-vault/_system/sheets/COMPANY_IDENTITY.json")


def parte_lemons(en):
    """Riquadro Lemons dai dati di COMPANY_IDENTITY.json (fonte unica: dopo l'atto si aggiorna da solo)."""
    import json
    try:
        a = json.load(open(IDENTITY, encoding="utf-8"))["azienda"]
        nome, sede = a["ragione_sociale"], a["sede_legale"].replace(" (FI)", "")
        piva, rea = a["partita_iva_estesa"], a["rea"]
    except Exception:
        nome, sede, piva, rea = "Lemons in the Room S.r.l.", "Via Circondaria 59, 50127 Firenze", "IT07331220488", "FI-696118"
    if en:
        return f"Lemons | {nome} | {sede.replace('Firenze', 'Florence')}, Italy | VAT {piva} · REA {rea}"
    return f"Lemons | {nome} | {sede} | P.IVA {piva} · REA {rea}"


def build_contratto_lemons(md_path):
    """Contratto Lemons (modello Distribution Agreement, 17/11/2026).
    Front matter: title, sub, running, lingua (it|en), parte1, parte2 (Etichetta | Nome | riga | riga),
    firma1/firma2 (Nome | Ruolo), pre. Corpo: ## articoli (numerati da soli), paragrafi "1.1 testo"
    = clausole, righe "(a) testo" = punti rientrati, FIRME_BLOCK = due firme affiancate."""
    md = open(md_path, encoding="utf-8").read()
    meta, md = front_matter(md)
    en = meta.get("lingua", "it").lower().startswith("en")
    title = meta.get("title", os.path.splitext(os.path.basename(md_path))[0])
    running = meta.get("running", re.sub(r"<[^>]+>", "", title) + (" — Draft" if en and "draft" in meta.get("sub", "").lower() else ""))

    def party(spec):
        p = [x.strip() for x in spec.split("|")]
        return (f'<div class="party"><div class="pl">{inline(p[0])}</div><b>{inline(p[1]) if len(p) > 1 else ""}</b>'
                + "".join(f"<br>{inline(x)}" for x in p[2:]) + "</div>")

    p1 = meta.get("parte1") or parte_lemons(en)
    p2 = meta.get("parte2", "")
    parties = f'<div class="parties">{party(p1)}{party(p2) if p2 else ""}</div>'
    pre = meta.get("pre", "")

    # "(a) testo" a inizio riga: pandoc lo leggerebbe come elenco; lo proteggo come paragrafo
    md = re.sub(r"^[ \t]*\(([a-z]{1,3})\)[ \t]+", r"LIRPT\1LIRPT ", md, flags=re.M)
    body = pandoc(md)
    body = re.sub(r"<p>LIRPT([a-z]{1,3})LIRPT\s*", r'<p class="li"><span class="cn">(\1)</span>', body)
    body = re.sub(r"<p>(\d+\.\d+(?:\.\d+)?)\.?\s+", r'<p class="cl"><span class="cn">\1</span>', body)
    body = body.replace("<p>::: salto</p>", '<div class="salto"></div>')
    body = re.sub(r'<div class="salto">\s*</div>', '<div class="salto"></div>', body)

    n = [0]

    def h2(m):
        attrs, t = m.group(1), re.sub(r"<[^>]+>", "", m.group(2)).strip()
        num = re.match(r"(?:Art(?:icolo|icle|\.)?\s*)?(\d+)[.)]?\s+(.*)", t)
        n[0] = int(num.group(1)) if num else n[0] + 1
        t = num.group(2) if num else t
        cls = ' class="newpage"' if "newpage" in attrs else ""
        return f'<h2{cls}><span class="n">{n[0]}</span>{t}</h2>'

    body = re.sub(r"<h2([^>]*)>(.*?)</h2>", h2, body, flags=re.S)

    def firma(spec, lab):
        p = [x.strip() for x in spec.split("|")]
        return (f'<div class="firma"><div class="pl">{lab}</div><div class="linea"></div>'
                f'<b>{p[0]}</b>' + (f'<div class="ruolo">{" ".join(p[1:])}</div>' if len(p) > 1 else "") + "</div>")

    lab1 = p1.split("|")[0].strip()
    lab2 = p2.split("|")[0].strip() if p2 else ("Counterparty" if en else "Controparte")
    f1 = meta.get("firma1", "Alessandro Napoli | CEO, Lemons in the Room" if en else
                  "Alessandro Napoli | Presidente del CdA, Lemons in the Room")
    f2 = meta.get("firma2", "[Name] | [Title]" if en else "[Nome] | [Ruolo]")
    luogo = ('<p class="pre">' + ("Place and date" if en else "Luogo e data") + ": ______________________</p>")
    body = body.replace("<p>FIRME_BLOCK</p>", f'<div class="firme-blocco">{luogo}<div class="firme">{firma(f1, lab1)}{firma(f2, lab2)}</div></div>')

    head = (
        f'<div class="strings" data-running="{H.escape(running)}" data-pagina="{"Page" if en else "Pagina"}"'
        f' data-di="{"of" if en else "di"}"></div>'
        f'<section class="first"><img class="logo" src="file://{LOGO}"><h1>{title}</h1>'
        + (f'<div class="sub">{inline(meta["sub"])}</div>' if meta.get("sub") else '<div class="sub"></div>')
        + parties + (f'<p class="pre">{inline(pre)}</p>' if pre else "") + "</section>"
    )
    return (f'<!doctype html><html lang="{"en" if en else "it"}"><head><meta charset="utf-8">'
            f'<link rel="stylesheet" href="file://{CONTRATTO_LEMONS_CSS}"></head><body>{head}{body}</body></html>')


def main():
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    md_path = os.path.abspath(args[0])
    out = os.path.splitext(md_path)[0] + ".pdf"
    keep_html = None
    if "--out" in args:
        out = os.path.abspath(args[args.index("--out") + 1])
    if "--html" in args:
        keep_html = os.path.abspath(args[args.index("--html") + 1])
    stile = args[args.index("--stile") + 1] if "--stile" in args else "documento"
    if stile == "contratto-serio":
        stile = "contratto"
    if stile == "contratto":
        # stile contratti: quello del template contratto_consulenza (Georgia, giustificato,
        # niente logo), fonte unica in _system/_ops/templates/contratto_consulenza/style.css
        subprocess.run(
            ["pandoc", md_path, "--standalone", "--css", CONTRATTO_CSS, "--metadata", "title=",
             "--metadata", "pagetitle=contratto", "--embed-resources", "-o", out + ".html"],
            check=True,
        )
        subprocess.run(["weasyprint", out + ".html", out], check=True)
        os.remove(out + ".html")
        print(f"PDF: {out}")
        return
    if stile == "lettera":
        page = build_lettera(md_path)
    elif stile == "contratto-lemons":
        page = build_contratto_lemons(md_path)
    else:
        page = build(md_path, griglia=(stile == "griglia"))
    with tempfile.TemporaryDirectory() as d:
        tmp = keep_html or os.path.join(d, "doc.html")
        open(tmp, "w", encoding="utf-8").write(page)
        # niente stderr nascosto: nella v1 nascondeva gli errori (render muto, 29/08)
        subprocess.run(["weasyprint", tmp, out], check=True)
    print(f"PDF: {out}")


if __name__ == "__main__":
    main()
