#!/bin/bash
# render.sh — Lemons in the Room | MD → PDF
# Uso: render.sh <file.md> [etichetta] [sottotitolo] [meta_label] [meta_value] [fabbricante] [data]
# meta_label/meta_value = riquadro "Documento" in cover (default: Documento / data).
# Per dossier regolatori MDR passare meta_label="Documento" meta_value="EUDAMED IT-MF-000053057<br>DATA"
# fabbricante = blocco "Fabbricante" in cover (default: ragione sociale + sede + P.IVA Lemons)
# data = valore colonna "Data" in cover (default: mese/anno corrente)

set -e

SKILL_DIR="$HOME/ceo-vault/_system/tools/lemons-docs"
WORK_DIR="$HOME/.ale/work"
LOGO_PATH="$SKILL_DIR/assets/logo.png"
TEMPLATE="$SKILL_DIR/templates/lemons_template.html"

INPUT="$1"
DOC_LABEL="${2:-Documento Interno}"
DOC_SUBTITLE="${3:-}"
DOC_META_LABEL="${4:-Documento}"
DOC_META_VALUE="${5:-}"
DOC_MANUFACTURER="${6:-Lemons in the Room S.r.l.<br>Via Circondaria 59, 50127 Firenze<br>P.IVA IT07331220488}"
DOC_DATE_OVERRIDE="${7:-}"

if [ -z "$INPUT" ]; then
  echo "Uso: render.sh <file.md> [etichetta] [sottotitolo]"
  exit 1
fi

[[ "$INPUT" != /* ]] && INPUT="$WORK_DIR/$INPUT"
[ ! -f "$INPUT" ] && echo "File non trovato: $INPUT" && exit 1

DOC_TITLE=$(grep -m1 '^# ' "$INPUT" | sed 's/^# //' | sed 's/\*\*//g')
[ -z "$DOC_TITLE" ] && DOC_TITLE=$(basename "$INPUT" .md)

DOC_DATE="${DOC_DATE_OVERRIDE:-$(date '+%B %Y')}"
# NON riempire DOC_META_VALUE qui — render_inject.py usa "vuoto" come segnale
# per rimuovere la colonna centrale della cover (altrimenti duplica la Data).
OUTPUT="${INPUT%.md}.pdf"

# mktemp con le X non in fondo (`/tmp/lbXXXXXX.html`) su BSD/macOS NON sostituisce:
# crea un file col nome letterale e alla seconda esecuzione fallisce con
# "mkstemp failed: File exists". Una dir temporanea evita il problema e tiene
# l'estensione .html, che serve a WeasyPrint per risolvere gli asset relativi.
TMP_DIR=$(mktemp -d)
trap 'rm -rf "$TMP_DIR"' EXIT
TMP_BODY="$TMP_DIR/body.html"
TMP_HTML="$TMP_DIR/full.html"

pandoc "$INPUT" --from markdown --to html5 --syntax-highlighting=none -o "$TMP_BODY"

python3 "$SKILL_DIR/engine/render_inject.py" \
  "$TEMPLATE" "$TMP_BODY" "$TMP_HTML" \
  "$LOGO_PATH" "$DOC_LABEL" "$DOC_TITLE" "$DOC_SUBTITLE" "$DOC_DATE" \
  "$DOC_META_LABEL" "$DOC_META_VALUE" "$DOC_MANUFACTURER"

# WeasyPrint: su megamac brew installa il BINARIO, non il modulo python (il
# python3 di sistema e' 3.14 e non ha weasyprint). Su Filip vale il contrario.
# Provare il binario per primo rende lo stesso engine buono su entrambe.
# Niente 2>/dev/null: nascondeva l'errore e il render falliva in silenzio
# (megamac, 29/08: "PDF NON generato" senza una riga di diagnosi).
if command -v weasyprint >/dev/null 2>&1; then
  weasyprint "$TMP_HTML" "$OUTPUT"
else
  python3 -m weasyprint "$TMP_HTML" "$OUTPUT"
fi

echo "PDF: $OUTPUT"
