#!/usr/bin/env python3
import sys

template_path, body_path, out_path = sys.argv[1], sys.argv[2], sys.argv[3]
logo, label, title, subtitle, date = sys.argv[4], sys.argv[5], sys.argv[6], sys.argv[7], sys.argv[8]
meta_label = sys.argv[9] if len(sys.argv) > 9 else 'Documento'
meta_value = sys.argv[10] if len(sys.argv) > 10 else date
manufacturer = sys.argv[11] if len(sys.argv) > 11 else (
    'Lemons in the Room S.r.l.<br>Via Circondaria 59, 50127 Firenze<br>P.IVA IT07331220488'
)

FIRMA_LABEL_STYLE = (
    'font-size:7pt;font-weight:500;letter-spacing:0.1em;text-transform:uppercase;'
    'color:#999999;margin-bottom:8px'
)

FIRMA_HTML = (
    # Layout B (scelto 29/07): impilato verticale, non tabella affiancata —
    # data poi firma, piu' respiro. Linea firma 80px, max-width 320px.
    '<div style="page-break-inside:avoid;margin-top:28px;padding-top:24px;border-top:1px solid #E5DED2">'
    f'<div style="{FIRMA_LABEL_STYLE}">Luogo e data</div>'
    '<div style="font-size:11pt;color:#333333;margin-bottom:36px">Firenze, ______________________</div>'
    f'<div style="{FIRMA_LABEL_STYLE}">Firma</div>'
    '<div style="height:80px;border-bottom:1px solid #333333;max-width:320px;margin-bottom:14px"></div>'
    '<div style="font-size:11pt;font-weight:600;color:#0A0A0A">Alessandro Napoli</div>'
    '<div style="font-size:9pt;color:#666666;margin-top:2px;line-height:1.4">'
    'CEO<br>Lemons in the Room</div>'
    '<div style="margin-top:30px;padding-top:12px;border-top:1px solid #F0EAE0;'
    'font-size:8pt;color:#A8A196">'
    'info@lemonsintheroom.com<br>www.lemonsintheroom.com'
    '</div>'
    '</div>'
)

with open(template_path) as f:
    html = f.read()
with open(body_path) as f:
    body = f.read()

body = body.replace('<p>FIRMA_BLOCK</p>', FIRMA_HTML)

import re
body = re.sub(
    r'<p>DATA_BLOCK:\s*(.*?)</p>',
    r'<p class="doc-date">\1</p>',
    body,
)

import os
logo_dark = os.path.join(os.path.dirname(logo), 'logo_dark.png')
html = html.replace('$LOGO_DARK_PATH$', logo_dark)
html = html.replace('$LOGO_PATH$', logo)
html = html.replace('$DOC_LABEL$', label)
html = html.replace('$DOC_TITLE$', title)
html = html.replace('$DOC_SUBTITLE$', subtitle)
html = html.replace('$DOC_DATE$', date)
html = html.replace('$DOC_MANUFACTURER$', manufacturer)
# Se meta_value non e' stato passato esplicitamente (coincide col default = date),
# la colonna centrale duplicherebbe la colonna Data. In quel caso la rimuoviamo
# e allarghiamo Fabbricante/Data a 2 colonne invece di 3 identiche.
meta_provided = len(sys.argv) > 10 and sys.argv[10].strip() != ''
if not meta_provided:
    html = re.sub(
        r'<div class="cover-footer-col">\s*<div class="cover-footer-label">\$DOC_META_LABEL\$</div>.*?</div>\s*</div>',
        '',
        html,
        flags=re.S,
    )
    html = html.replace('width: 38%;', 'width: 48%;')
    html = html.replace('width: 24%;', 'width: 34%;')
else:
    html = html.replace('$DOC_META_LABEL$', meta_label)
    html = html.replace('$DOC_META_VALUE$', meta_value)
html = html.replace('$BODY$', body)

with open(out_path, 'w') as f:
    f.write(html)
