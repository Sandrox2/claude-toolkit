#!/usr/bin/env python3
"""firma_mail.py — firma email di Ale, fonte unica (15/12/2026).

La usano draft_reply.py e draft_write.py (testo e HTML) e da qui si copia in Spark:
    python3 firma_mail.py --anteprima   # scrive firma_anteprima.html in MARKETING/FIRMA_EMAIL e la apre in Safari
Da Safari: Cmd+A, Cmd+C, poi Spark > Impostazioni > Firme > incolla.

Regole di compatibilita (perche la firma non finisca in spam e si veda ovunque):
  logo (scritta completa, MARKETING/FIRMA_EMAIL/logo_firma.png, 320x90 mostrato a 160x45) ospitato in https, mai allegato o base64
  (niente graffetta, niente peso); niente SVG, font web, classi CSS, tabelle (Spark le rompe); colori con <font>, testo senza colore forzato;
  link senza tracciamento e col testo che dice il dominio vero; una sola immagine.
"""
import html as _html
import os, subprocess, sys

SITO = "https://www.lemonsintheroom.com/en/"  # versione inglese (Ale, 15/12)
LINKEDIN = "https://www.linkedin.com/in/alessandro-napolix2"
# logo con la scritta (Ale, 15/12): progetto Framer «Logo firma email - NON CANCELLARE» del workspace Lemons
# (pubblicato su enchanted-color-814749.framer.app solo per tenere l'immagine sul CDN), 320x90, 5,6 KB
LOGO = "https://framerusercontent.com/images/xlO93K7JR4BOh2gFso0zhGncmE.png"

TESTO = {
    "personale": "Alessandro Napoli\nCEO\nLemons in the Room\nlemonsintheroom.com/en · linkedin.com/in/alessandro-napolix2",
    "pec":       "Alessandro Napoli\nLegale rappresentante\nLemons in the Room",
}

GRIGIO = "#8A8A8A"  # link: si legge su fondo chiaro e in dark mode; niente arancio nel testo (Ale, 15/12)


def _html_firma(ruolo: str) -> str:
    """Senza tabelle e senza contare sugli stili: l'editor di Spark trasforma ogni <table>
    in una griglia con bordi grigi e toglie gli attributi style (verificato 29/09, skill
    email-drafts-lemons). Quindi div, b, font, a, img con width/height come attributi.
    Il testo non ha colore forzato (Spark in dark mode)."""
    def link(url, testo):
        return f'<a href="{url}" style="text-decoration:none;"><font color="{GRIGIO}">{testo}</font></a>'
    return (
        '<div><b>Alessandro Napoli</b></div>'
        f'<div>{_html.escape(ruolo)}, Lemons in the Room</div>'
        f'<div><font size="2">{link(SITO, "lemonsintheroom.com")}<font color="{GRIGIO}">&nbsp;&nbsp;·&nbsp;&nbsp;</font>'
        f'{link(LINKEDIN, "LinkedIn")}</font></div>'
        '<div><br></div>'
        f'<div><a href="{SITO}"><img src="{LOGO}" width="160" height="45" alt="Lemons in the Room" '
        'border="0" style="display:block;width:160px;height:45px;border:0;"></a></div>'
    )


# la PEC resta solo testo: posta formale, niente immagini
HTML = {
    "personale": _html_firma("CEO"),
}


def separa(text: str):
    """Se il testo finisce con una firma di testo che ha la sua versione HTML, ritorna
    (testo senza firma, firma HTML). Altrimenti (testo, None): la bozza resta com'era."""
    t = (text or "").rstrip()
    for account, sig_html in HTML.items():
        sig = TESTO[account]
        if t.endswith(sig):
            return t[: -len(sig)].rstrip(), sig_html
    return text, None


def _anteprima():
    cartella = os.path.expanduser("~/ceo-vault/MARKETING/FIRMA_EMAIL")
    os.makedirs(cartella, exist_ok=True)
    out = os.path.join(cartella, "firma_anteprima.html")
    with open(out, "w") as f:
        f.write(
            '<!DOCTYPE html><html><head><meta charset="utf-8"><title>Firma email</title></head>'
            '<body style="margin:40px;background:#fff;">'
            '<div style="font-family:-apple-system,Helvetica,Arial,sans-serif;font-size:14px;color:#222;">'
            'Ciao Marco,<br><br>ti mando in allegato il deck.<br><br>A presto<br><br>'
            f'{HTML["personale"]}</div>'
            '</body></html>'
        )
    print(out)
    return out


if __name__ == "__main__":
    if "--anteprima" in sys.argv:
        p = _anteprima()
        if "--non-aprire" not in sys.argv:
            subprocess.run(["open", "-a", "Safari", p])
    elif "--html" in sys.argv:
        print(HTML["personale"])
    else:
        print(TESTO["personale"])
