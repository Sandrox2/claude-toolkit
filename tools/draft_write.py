#!/usr/bin/env python3
"""
draft_write.py — Create a new email draft using multipart/alternative MIME.

Usage: draft_write.py <to> <subject> <body> [--account personale|info|pec] [--cc addr] [--attach path ...]

Builds a multipart/alternative draft (text/plain + text/html) and saves via
`himalaya message save`. HTML uses Spark's native div structure with
messageBodySection marker to prevent Spark from mis-detecting paragraphs as
signature blocks when the draft is opened.
"""
import subprocess, sys, html, os, mimetypes
from email.message import EmailMessage
from email.utils import formatdate, make_msgid

ACCOUNTS = {
    "personale": os.environ.get("MAIL_PERSONALE", ""),  # 30/11: indirizzo fuori dallo script (plugin privacy), in ~/.zshenv
    "info":      "info@lemonsintheroom.com",
    "pec":       "lemons@pec.it",  # PEC: Ale invia da Spark (13/11/2026)
}

# cartella bozze per casella (la PEC Aruba la chiama INBOX.Bozze)
DRAFTS = {"pec": "INBOX.Bozze"}

# Spark's own signature only applies to drafts composed in-app — it never fires on
# drafts written via IMAP APPEND (how these scripts save), so we append it ourselves.
# 15/12/2026: firma da tools/firma_mail.py (fonte unica, testo + HTML con logo e link)
from firma_mail import TESTO as SIGNATURES, separa as separa_firma

def _already_signed(body: str) -> bool:
    """True se il corpo si chiude gia con la firma di Ale.

    Serve perche un modello propone corpi che l'LLM firma da solo ("A presto,\nAlessandro",
    "Un cordiale saluto,\n\nAlessandro Napoli"): appendere la firma sopra a quella
    produce una bozza con DUE firme. Guardiamo solo la CODA (ultimi 220 char): una
    citazione del nome a meta testo non e' una firma.
    """
    tail = (body or "").rstrip()[-220:]
    if "Alessandro Napoli" in tail:
        return True
    for line in reversed([l.strip() for l in tail.splitlines() if l.strip()]):
        return line.rstrip(",.").lower() in ("alessandro", "ale")
    return False


def with_signature(body: str, account: str) -> str:
    """Appende la firma SOLO se non c'e' gia' (idempotente)."""
    sig = SIGNATURES.get(account)
    if not sig or _already_signed(body):
        return body
    return f"{body}\n\n{sig}"

def body_to_html(body: str) -> str:
    body, firma_html = separa_firma(body)
    escaped = html.escape(body)
    lines = escaped.split("\n")
    divs = []
    for line in lines:
        if line.strip() == "":
            divs.append("<div>&#160;</div>")
        else:
            divs.append(f"<div>{line}</div>")
    if firma_html:
        divs.append("<div>&#160;</div>")
        divs.append(firma_html)
    inner = "\n".join(divs)
    return (
        '<html xmlns="http://www.w3.org/1999/xhtml">\n'
        '<head><title></title></head>\n'
        '<body>\n'
        f'<div name="messageBodySection">\n{inner}\n</div>\n'
        '</body>\n</html>'
    )

def build_msg(from_addr, to, cc, subject, body, attachments=None, extra_headers=None, html_body=None, inline_images=None):
    msg = EmailMessage()
    msg["From"]       = from_addr
    msg["To"]         = to
    if cc:
        msg["Cc"]     = cc
    msg["Subject"]    = subject
    msg["Date"]       = formatdate(localtime=True)
    msg["Message-ID"] = make_msgid(domain="lemonsintheroom.com")
    for k, v in (extra_headers or {}).items():
        if v:
            msg[k] = v
    msg.set_content(body, subtype="plain", charset="utf-8",
                    cte="quoted-printable", disposition="inline")
    msg.add_alternative(html_body or body_to_html(body), subtype="html", charset="utf-8",
                        cte="quoted-printable", disposition="inline")
    # immagini inline referenziate nell'HTML come src="cid:<nome>" (multipart/related)
    if inline_images:
        html_part = msg.get_payload()[1]
        for cid, path in inline_images:
            mime_type, _ = mimetypes.guess_type(path)
            maintype, subtype = (mime_type or "image/png").split("/", 1)
            with open(path, "rb") as f:
                html_part.add_related(f.read(), maintype=maintype, subtype=subtype,
                                      cid=f"<{cid}>", filename=os.path.basename(path),
                                      disposition="inline")
    for path in (attachments or []):
        mime_type, _ = mimetypes.guess_type(path)
        maintype, subtype = (mime_type or "application/octet-stream").split("/", 1)
        with open(path, "rb") as f:
            data = f.read()
        msg.add_attachment(data, maintype=maintype, subtype=subtype,
                           filename=os.path.basename(path))
    return msg

def save_draft(account, raw_mime):
    r = subprocess.run(
        ["himalaya", "message", "save", "-a", account, "-f", DRAFTS.get(account, "INBOX.Drafts")],
        input=raw_mime, capture_output=True, text=True, timeout=30,
    )
    return r.returncode, r.stdout, r.stderr

def main():
    if len(sys.argv) < 4:
        print("Usage: draft_write.py <to> <subject> <body> [--account X] [--cc addr] [--attach path ...] [--html-file path] [--inline cid=path ...] [--no-sign]")
        sys.exit(1)

    to_addr     = sys.argv[1]
    subject     = sys.argv[2]
    body        = sys.argv[3]
    account     = "personale"
    cc          = ""
    attachments = []
    html_body   = None
    inline_images = []
    no_sign     = False
    stile_ok    = False
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

    i = 4
    while i < len(sys.argv):
        if sys.argv[i] == "--account" and i + 1 < len(sys.argv):
            account = sys.argv[i + 1]; i += 2
        elif sys.argv[i] == "--no-sign":
            # bozza senza firma (es. mail personali di Ale dalla casella di Lemons), 28/11/2026
            no_sign = True; i += 1
        elif sys.argv[i] == "--cc" and i + 1 < len(sys.argv):
            cc = sys.argv[i + 1]; i += 2
        elif sys.argv[i] == "--html-file" and i + 1 < len(sys.argv):
            # HTML gia' impaginato (con firma dentro); body resta la parte text/plain
            with open(sys.argv[i + 1], encoding="utf-8") as f:
                html_body = f.read()
            i += 2
        elif sys.argv[i] == "--inline" and i + 1 < len(sys.argv):
            # --inline nome=path  ->  nell'HTML: <img src="cid:nome">
            cid, _, path = sys.argv[i + 1].partition("=")
            inline_images.append((cid, path)); i += 2
        elif sys.argv[i] == "--attach" and i + 1 < len(sys.argv):
            i += 1
            while i < len(sys.argv) and not sys.argv[i].startswith("--"):
                attachments.append(sys.argv[i]); i += 1
        elif sys.argv[i] == "--stile-ok":
            stile_ok = True; i += 1
        else:
            i += 1

    # 30/11/2026: stile di Ale controllato prima di salvare (tools/stile_bozza.py);
    # le newsletter impaginate (--html-file) hanno regole loro e restano fuori
    from stile_bozza import applica
    applica(body, forza=stile_ok or html_body is not None)

    if account not in ACCOUNTS:
        print(f"ERROR: unknown account '{account}' (use: {list(ACCOUNTS)})", file=sys.stderr)
        sys.exit(1)

    for p in attachments + [p for _, p in inline_images]:
        if not os.path.isfile(p):
            print(f"ERROR: attachment not found: {p}", file=sys.stderr)
            sys.exit(1)

    if not no_sign:
        body = with_signature(body, account)
    if not ACCOUNTS[account]:
        sys.exit("ERROR: manca MAIL_PERSONALE nell'ambiente (~/.zshenv)")
    msg = build_msg(ACCOUNTS[account], to_addr, cc, subject, body, attachments, html_body=html_body,
                    inline_images=inline_images)
    rc, _, err = save_draft(account, msg.as_string())
    if rc == 0:
        if html_body is None:
            from stile_bozza import registra_bozza
            registra_bozza(to_addr, subject, body, account)
        print(f"OK: draft saved to {DRAFTS.get(account, 'INBOX.Drafts')} ({account})")
        print(f"  To: {to_addr}")
        if cc: print(f"  Cc: {cc}")
        print(f"  Subject: {subject}")
        if attachments:
            for p in attachments:
                print(f"  Attach: {os.path.basename(p)}")
    else:
        print(f"ERROR saving draft (rc={rc})", file=sys.stderr)
        if err: print(err[:400], file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
