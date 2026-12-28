#!/usr/bin/env python3
"""
draft_reply.py — Create a draft reply using multipart/alternative MIME.

Usage: draft_reply.py <envelope_id> <body> [--account personale|info|pec] [--all] [--cc addr] [--folder NAME]

       draft_reply.py <envelope_id> --inoltra --a "Nome <indirizzo>" [--cc addr] [--account CASELLA] [--folder NAME] [--da CASELLA]

--inoltra (Ale, 23/12/2026: «inoltra» è la mail com'è arrivata): bozza con la mail originale e tutti i suoi allegati, senza una parola
né una firma nostra. Di una PEC si inoltra il messaggio vero, non la busta. --da: la casella da cui parte (di norma la stessa; per una PEC, info).

Fetches original headers, builds a multipart/alternative reply (text/plain + text/html)
with proper In-Reply-To / References chain + quoted attribution, and saves via
`himalaya message save`. HTML part preserves paragraph spacing in Spark/Aruba
(single-part text/plain drafts render newlines as spaces there).
"""
import subprocess, sys, os, re, html, mimetypes
from email.message import EmailMessage
from email.utils import formatdate, make_msgid, getaddresses, formataddr

ACCOUNTS = {
    "personale": os.environ.get("MAIL_PERSONALE", ""),  # 30/11: indirizzo fuori dallo script (plugin privacy), in ~/.zshenv
    "info":      "info@lemonsintheroom.com",
    "pec":       "lemons@pec.it",  # PEC: Ale invia da Spark (13/11/2026)
}

# cartella bozze per casella (la PEC Aruba la chiama INBOX.Bozze)
DRAFTS = {"pec": "INBOX.Bozze"}

# Spark's own signature only applies to drafts composed in-app — it never fires on
# drafts written via IMAP APPEND (how this script saves), so we append it ourselves.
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

HEADERS_WANTED = ["Message-ID", "References", "Subject", "From", "To", "Cc", "Date"]

def run(cmd: list[str]) -> tuple[int, str, str]:
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
    return r.returncode, r.stdout, r.stderr

def fetch_headers_and_body(account: str, folder: str, eid: str) -> tuple[dict, str]:
    # 29/11/2026: prima dal file locale (findmail.leggi_locale, ~0,1 s), se manca da Aruba con himalaya
    out = None
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from findmail import leggi_locale
        out = leggi_locale(account, folder, eid, headers=HEADERS_WANTED)
    except Exception:
        out = None
    if out:
        rc, err = 0, ""
    else:
        cmd = ["himalaya", "message", "read", "-a", account, "-f", folder, "-p"]
        for h in HEADERS_WANTED:
            cmd += ["-H", h]
        cmd.append(eid)
        rc, out, err = run(cmd)
    if rc != 0 or not out.strip():
        print(f"ERROR reading message {eid} (rc={rc}): {err[:300]}", file=sys.stderr)
        sys.exit(1)

    lines = out.split("\n")
    split = next((i for i, l in enumerate(lines) if l.strip() == ""), None)
    if split is None:
        print("ERROR: no header/body separator in message output", file=sys.stderr)
        sys.exit(1)

    headers: dict[str, str] = {}
    cur_key: str | None = None
    for line in lines[:split]:
        if line and line[0] in " \t" and cur_key:
            headers[cur_key] += " " + line.strip()
        else:
            m = re.match(r"([A-Za-z\-]+):\s*(.*)", line)
            if m:
                cur_key = m.group(1)
                headers[cur_key] = m.group(2).strip()

    body = "\n".join(lines[split + 1:]).rstrip()
    return headers, body

def parse_one_address(raw: str) -> tuple[str, str]:
    """Robust parse for a single From-style header. Handles unquoted commas in names."""
    if not raw:
        return ("", "")
    pairs = getaddresses([raw], strict=False)
    valid = [(n, a) for n, a in pairs if "@" in a and "." in a.rsplit("@", 1)[-1]]
    if not valid:
        return ("", raw)
    best_name, best_addr = valid[-1]
    if len(pairs) > len(valid):
        leading = [n or a for n, a in pairs if not ("@" in a and "." in a.rsplit("@", 1)[-1])]
        reconstructed = ", ".join([*leading, best_name] if best_name else leading)
        best_name = reconstructed.strip()
    return (best_name, best_addr)

def addrs_without(email_list: str, exclude: set[str]) -> str:
    if not email_list:
        return ""
    pairs = getaddresses([email_list], strict=False)
    kept, seen = [], set(exclude)
    for n, a in pairs:
        if a and "@" in a and a.lower() not in seen:
            seen.add(a.lower())
            kept.append((n, a))
    return ", ".join(formataddr((n, a)) for (n, a) in kept)

def body_to_html_with_quote(reply_body: str, attribution: str, orig_body: str) -> str:
    """HTML reply body. Uses <br><br> between paragraphs (v3 fix 2026-04-20):
    Spark does not render visual spacing between <div> blocks, so paragraphs
    looked glued together. Flat <br><br> is the confirmed-working layout."""
    def to_html(text: str) -> str:
        return html.escape(text).replace("\n\n", "<br><br>").replace("\n", "<br>")

    quote_html = (
        "<blockquote style='margin:0 0 0 0.8ex; border-left:1px #ccc solid; padding-left:1ex'>"
        f"{to_html(orig_body)}</blockquote>"
    )
    reply_body, firma_html = separa_firma(reply_body)
    firma = f"<br><br>{firma_html}" if firma_html else ""
    return (
        "<html><body>"
        f"{to_html(reply_body)}"
        f"{firma}"
        "<br><br>"
        f"<span style='color:#666'>{html.escape(attribution)}</span><br>"
        f"{quote_html}"
        "</body></html>"
    )

def _originale(account: str, folder: str, eid: str):
    """La mail intera com'è arrivata. Se non è ancora in locale si scarica una volta."""
    import email
    from email import policy
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from findmail import _file_locale
    percorso = _file_locale(account, folder, eid)
    if not percorso:
        subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "findmail.py"), "--aggiorna"],
                       capture_output=True, timeout=180)
        percorso = _file_locale(account, folder, eid)
    if not percorso:
        print(f"ERROR: la mail {eid} non è in {account}/{folder}", file=sys.stderr)
        sys.exit(1)
    with open(percorso, "rb") as f:
        m = email.message_from_binary_file(f, policy=policy.default)
    for p in m.walk():          # PEC: dentro la busta c'è il messaggio vero
        if p.get_content_type() == "message/rfc822" and (p.get_filename() or "").lower() == "postacert.eml":
            return p.get_payload(0)
    return m


def messaggio_inoltrato(orig, da: str, a: str, cc: str = "") -> EmailMessage:
    """Solo la mail originale: intestazione del messaggio inoltrato, testo, immagini e allegati. Niente di nostro."""
    campo = lambda n: " ".join(str(orig.get(n) or "").split())
    righe = [(it, campo(en)) for it, en in (("Da", "From"), ("Data", "Date"), ("Oggetto", "Subject"), ("A", "To"), ("Cc", "Cc")) if campo(en)]
    testa = "---------- Messaggio inoltrato ----------"
    piano, ricco = orig.get_body(preferencelist=("plain",)), orig.get_body(preferencelist=("html",))
    from findmail import _testo_da_html
    h = ricco.get_content() if ricco else ""
    t = piano.get_content() if piano else _testo_da_html(h)
    msg = EmailMessage()
    msg["From"], msg["To"] = da, a
    if cc:
        msg["Cc"] = cc
    oggetto = campo("Subject") or "(senza oggetto)"
    msg["Subject"] = oggetto if re.match(r"^\s*(fwd?|i)\s*:", oggetto, re.I) else f"Fwd: {oggetto}"
    msg["Date"], msg["Message-ID"] = formatdate(localtime=True), make_msgid(domain="lemonsintheroom.com")
    if campo("Message-ID"):
        msg["References"] = (campo("References") + " " + campo("Message-ID")).strip()
    msg.set_content(testa + "\n" + "\n".join(f"{n}: {v}" for n, v in righe) + "\n\n" + t, charset="utf-8", cte="quoted-printable")
    sopra = "<div>" + testa + "<br>" + "<br>".join(f"<b>{n}:</b> {html.escape(v)}" for n, v in righe) + "</div><br>"
    h = h or "<div>" + html.escape(t).replace("\n", "<br>") + "</div>"
    m = re.search(r"<body[^>]*>", h, re.I)
    msg.add_alternative(h[:m.end()] + sopra + h[m.end():] if m else sopra + h, subtype="html", charset="utf-8", cte="quoted-printable")
    parte_html, corpi = msg.get_payload()[1], {id(p) for p in (piano, ricco) if p is not None}
    dentro = set()             # le parti di un messaggio allegato viaggiano con lui, non da sole
    for p in orig.walk():
        if id(p) in dentro or id(p) in corpi or (p.is_multipart() and p.get_content_type() != "message/rfc822"):
            continue
        if p.get_content_type() == "message/rfc822":
            dentro |= {id(x) for x in p.walk()}
            msg.add_attachment(p.get_payload(0), filename=p.get_filename() or "messaggio.eml")
            continue
        cid, nome, dati = str(p.get("Content-ID") or "").strip(), p.get_filename(), p.get_payload(decode=True) or b""
        tipo, sotto = p.get_content_type().split("/", 1)
        if cid and cid.strip("<>") in h:
            parte_html.add_related(dati, maintype=tipo, subtype=sotto, cid=cid, **({"filename": nome} if nome else {}))
        elif nome or p.get_content_disposition() == "attachment":
            msg.add_attachment(dati, maintype=tipo, subtype=sotto, filename=nome or "allegato")
    return msg


def inoltra(argomenti: list) -> None:
    import argparse
    ap = argparse.ArgumentParser(prog="draft_reply.py <id> --inoltra")
    ap.add_argument("eid"); ap.add_argument("--inoltra", action="store_true"); ap.add_argument("--a", required=True)
    ap.add_argument("--cc", default=""); ap.add_argument("--account", default="personale", choices=list(ACCOUNTS))
    ap.add_argument("--folder", default="INBOX"); ap.add_argument("--da", choices=list(ACCOUNTS)); ap.add_argument("--prova", action="store_true")
    x = ap.parse_args(argomenti)
    da = x.da or ("info" if x.account == "pec" else x.account)
    msg = messaggio_inoltrato(_originale(x.account, x.folder, x.eid), ACCOUNTS[da], x.a, x.cc)
    allegati = [p.get_filename() for p in msg.iter_attachments()]
    if not x.prova:
        r = subprocess.run(["himalaya", "message", "save", "-a", da, "-f", DRAFTS.get(da, "INBOX.Drafts")],
                           input=msg.as_bytes(), capture_output=True, timeout=120)
        if r.returncode:
            print("ERROR saving draft: " + r.stderr.decode(errors="replace")[:400], file=sys.stderr)
            sys.exit(1)
    print(f"{'PROVA, non salvata' if x.prova else 'OK: bozza di inoltro salvata'} ({da})\n  To: {x.a}\n  Subject: {msg['Subject']}\n  Allegati: {', '.join(map(str, allegati)) or 'nessuno'}")


def main() -> None:
    if "--inoltra" in sys.argv:
        return inoltra(sys.argv[1:])
    if len(sys.argv) < 3:
        print("Usage: draft_reply.py <envelope_id> <body> [--account X] [--all] [--folder NAME]")
        sys.exit(1)

    eid       = sys.argv[1]
    body      = sys.argv[2]
    account   = "personale"
    reply_all = False
    extra_cc  = ""
    folder    = "INBOX"

    attachments = []
    stile_ok  = False
    i = 3
    while i < len(sys.argv):
        a = sys.argv[i]
        if a == "--account" and i + 1 < len(sys.argv):
            account = sys.argv[i + 1]; i += 2
        elif a == "--all":
            reply_all = True; i += 1
        elif a == "--cc" and i + 1 < len(sys.argv):
            extra_cc = sys.argv[i + 1]; i += 2
        elif a == "--folder" and i + 1 < len(sys.argv):
            folder = sys.argv[i + 1]; i += 2
        elif a == "--attach" and i + 1 < len(sys.argv):
            attachments.append(sys.argv[i + 1]); i += 2
        elif a == "--stile-ok":
            stile_ok = True; i += 1
        else:
            i += 1

    # 30/11/2026: stile di Ale controllato prima di salvare (tools/stile_bozza.py)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from stile_bozza import applica
    applica(body, forza=stile_ok)

    if account not in ACCOUNTS:
        print(f"ERROR: unknown account '{account}'", file=sys.stderr)
        sys.exit(1)
    my_addr = ACCOUNTS[account]
    if not my_addr:
        print("ERROR: manca MAIL_PERSONALE nell'ambiente (~/.zshenv)", file=sys.stderr)
        sys.exit(1)

    headers, orig_body = fetch_headers_and_body(account, folder, eid)

    orig_msg_id = headers.get("Message-ID", "").strip()
    orig_refs   = headers.get("References", "").strip()
    orig_subj   = headers.get("Subject", "").strip() or "(no subject)"
    orig_from   = headers.get("From", "").strip()
    orig_to     = headers.get("To", "").strip()
    orig_cc     = headers.get("Cc", "").strip()
    orig_date   = headers.get("Date", "").strip()

    subject = orig_subj if re.match(r"^\s*re:", orig_subj, re.I) else f"Re: {orig_subj}"

    from_name, from_addr_only = parse_one_address(orig_from)
    reply_to = formataddr((from_name, from_addr_only)) if from_addr_only else orig_from
    if from_addr_only.lower() == my_addr.lower() and orig_to:
        # follow-up su una mail inviata da me: si scrive di nuovo al destinatario
        reply_to = orig_to
    reply_cc = ""
    if reply_all:
        exclude = {my_addr.lower(), from_addr_only.lower()}
        cc_combined = ", ".join(x for x in (orig_to, orig_cc) if x)
        reply_cc = addrs_without(cc_combined, exclude)
    if extra_cc:
        reply_cc = ", ".join(x for x in [reply_cc, extra_cc] if x)

    new_refs = (orig_refs + " " + orig_msg_id).strip() if orig_refs else orig_msg_id

    author = from_name or from_addr_only
    attribution = f"On {orig_date}, {author} wrote:" if orig_date else f"{author} wrote:"
    quoted_plain = "\n".join("> " + l for l in orig_body.split("\n"))
    reply_body = with_signature(body, account)
    full_plain = f"{reply_body}\n\n{attribution}\n{quoted_plain}\n"

    msg = EmailMessage()
    msg["From"]       = my_addr
    msg["To"]         = reply_to
    if reply_cc:
        msg["Cc"]     = reply_cc
    msg["Subject"]    = subject
    msg["Date"]       = formatdate(localtime=True)
    msg["Message-ID"] = make_msgid(domain="lemonsintheroom.com")
    if orig_msg_id:
        msg["In-Reply-To"] = orig_msg_id
    if new_refs:
        msg["References"] = new_refs

    msg.set_content(full_plain, subtype="plain", charset="utf-8",
                    cte="quoted-printable", disposition="inline")
    msg.add_alternative(
        body_to_html_with_quote(reply_body, attribution, orig_body),
        subtype="html", charset="utf-8",
        cte="quoted-printable", disposition="inline",
    )

    for path in attachments:
        mime_type, _ = mimetypes.guess_type(path)
        maintype, subtype = (mime_type or "application/octet-stream").split("/", 1)
        with open(path, "rb") as f:
            data = f.read()
        filename = os.path.basename(path)
        msg.add_attachment(data, maintype=maintype, subtype=subtype, filename=filename)

    r = subprocess.run(
        ["himalaya", "message", "save", "-a", account, "-f", DRAFTS.get(account, "INBOX.Drafts")],
        input=msg.as_string(), capture_output=True, text=True, timeout=30,
    )
    if r.returncode == 0:
        from stile_bozza import registra_bozza
        registra_bozza(reply_to, subject, body, account)
        print(f"OK: draft saved to {DRAFTS.get(account, 'INBOX.Drafts')} ({account})")
        print(f"  To: {reply_to}")
        if reply_cc: print(f"  Cc: {reply_cc}")
        print(f"  Subject: {subject}")
        print(f"  In-Reply-To: {orig_msg_id}")
        for line in body.split("\n")[:3]:
            print(f"  | {line}")
    else:
        print(f"ERROR saving draft (rc={r.returncode})", file=sys.stderr)
        if r.stderr: print(r.stderr[:400], file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
