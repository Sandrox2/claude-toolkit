#!/usr/bin/env python3
"""
Lemons deck renderer — Chromium (Playwright) → PDF.
Renders full modern CSS at exact 1280x720 per slide, retina-crisp.

Usage:
    render_deck.py INPUT.html OUTPUT.pdf

The HTML uses placeholders for brand assets; the engine resolves them:
    {{BRAND_CSS}}   → engine/lemons_brand.css
    {{LOGO}}        → assets/lemons_logo_color.png
    {{LOGO_WHITE}}  → assets/lemons_logo_white.png

Why placeholders (fix 2026-08-29, migrazione su megamac): l'HTML dell'esempio e
le istruzioni della skill linkavano `file:///Users/ale/...`, l'home di Filip.
Su un'altra macchina il brand CSS non si carica AFFATTO e il deck esce senza
font e senza logo — senza un errore, solo un PDF sbagliato. Misurato:
`document.fonts` vuoto e 3 richieste fallite. Un path assoluto in un asset
condiviso e' un bug che aspetta di cambiare macchina: qui il motore sa dove
vive lui e riscrive i riferimenti prima di renderizzare.
"""
import os
import re
import sys
import tempfile

from playwright.sync_api import sync_playwright

ENGINE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(ENGINE)
ASSETS = os.path.join(SKILL, "assets")

SUBST = {
    "{{BRAND_CSS}}": "file://" + os.path.join(ENGINE, "lemons_brand.css"),
    "{{LOGO}}": "file://" + os.path.join(ASSETS, "lemons_logo_color.png"),
    "{{LOGO_WHITE}}": "file://" + os.path.join(ASSETS, "lemons_logo_white.png"),
}

# Deck vecchi scritti con i path di Filip: si riparano da soli invece di
# renderizzare sbagliato in silenzio.
LEGACY = [
    (re.compile(r"file:///Users/[^/]+/ceo-vault/_system/tools/lemons-slides/engine/lemons_brand\.css"),
     SUBST["{{BRAND_CSS}}"]),
    (re.compile(r"file:///tmp/lemons_logo_color\.png"), SUBST["{{LOGO}}"]),
    (re.compile(r"file:///tmp/lemons_logo_white\.png"), SUBST["{{LOGO_WHITE}}"]),
]


def resolve(html: str) -> tuple:
    """Sostituisce segnaposto e path legacy. Ritorna (html, n_sostituzioni)."""
    n = 0
    for k, v in SUBST.items():
        c = html.count(k)
        if c:
            html = html.replace(k, v)
            n += c
    for rx, v in LEGACY:
        html, c = rx.subn(v, html)
        n += c
    return html, n


def render(html_path: str, pdf_path: str) -> None:
    html_path = os.path.abspath(html_path)
    with open(html_path, encoding="utf-8") as f:
        html = f.read()
    html, n = resolve(html)

    # Il file risolto sta nella stessa dir dell'originale, cosi' eventuali
    # riferimenti relativi del deck continuano a funzionare.
    d = os.path.dirname(html_path)
    fd, tmp = tempfile.mkstemp(prefix=".render_", suffix=".html", dir=d)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(html)

        failed = []
        with sync_playwright() as p:
            browser = p.chromium.launch(
                args=["--no-sandbox", "--font-render-hinting=none"])
            page = browser.new_page(device_scale_factor=2)
            page.on("requestfailed", lambda r: failed.append(r.url))
            page.goto("file://" + tmp, wait_until="networkidle")
            page.emulate_media(media="print")
            # Wait for @font-face to be ready so first paint isn't a fallback.
            page.evaluate("document.fonts.ready")
            page.wait_for_timeout(350)
            fonts = page.evaluate(
                "Array.from(document.fonts).map(f=>f.family+':'+f.status)")
            page.pdf(
                path=pdf_path,
                width="1280px", height="720px",
                print_background=True,
                margin={"top": "0", "bottom": "0", "left": "0", "right": "0"},
                prefer_css_page_size=True,
            )
            browser.close()
    finally:
        os.unlink(tmp)

    print(f"OK -> {pdf_path}  ({os.path.getsize(pdf_path)//1024} KB)")
    print(f"   riferimenti risolti: {n} · font: {fonts or 'NESSUNO'}")
    # Un asset che non carica e' un deck sbagliato, non un warning: va detto.
    if failed:
        print("   ATTENZIONE, asset non caricati:", file=sys.stderr)
        for u in dict.fromkeys(failed):
            print(f"     {u}", file=sys.stderr)
    if not fonts:
        print("   ATTENZIONE: nessun @font-face caricato, il deck e' in "
              "fallback di sistema (non brand).", file=sys.stderr)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: render_deck.py INPUT.html OUTPUT.pdf")
    render(sys.argv[1], sys.argv[2])
