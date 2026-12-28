#!/usr/bin/env python3
"""gcal.py: legge e scrive il calendario "Sandro 2.0" con Google Calendar API | Created: 2026-10-10 | Owner: Alessandro Napoli

Perche' l'API: funziona uguale da una sessione, da un job e da ssh, senza permessi di macOS (Ale, 10/10).

Solo libreria standard (urllib), cosi' gira con /usr/bin/python3 su entrambi i Mac.
- Client OAuth: ~/.config/gcal/client.json, client "filip-gcal" (Desktop) del progetto Google Cloud `lemons-calendar-filip`
  (org lemonsintheroom.com, consenso INTERNO, owner info@). Quello di Drive e' un client pubblico di terzi: Google rifiuta lo scope calendario.
- Token: ~/.config/gcal/token.json (chmod 600). Scope calendar.events + calendar.readonly. Con il consenso interno
  il token non ha scadenza (niente refresh_token_expires_in): muore solo se revocato o inutilizzato 6 mesi.
  Uno per macchina: se scade si rifa' con `auth --link` sulla macchina dove e' scaduto.

Uso:
  python3 gcal.py auth                         login una volta (apre il browser, porta 3000)
  python3 gcal.py setup --calendario "Matte" --email nome@lemonsintheroom.com   team (dal 16/12): login col PROPRIO account Lemons,
      vede e scrive solo i calendari che info@ gli ha condiviso (di norma solo il suo). Il vecchio codice LEMONS-MEET (login di info@,
      tutti i calendari) non vale più.
  python3 gcal.py calendari                    i calendari su cui il login può scrivere
  python3 gcal.py condividi "Matte" matteo@lemonsintheroom.com   solo Ale (login info@ fatto con `auth --admin`): dà a una persona
      «Apportare modifiche agli eventi» su un solo calendario
  python3 gcal.py auth --admin                 login di info@ con anche il permesso di condividere i calendari (calendar.acls)
  python3 gcal.py auth --link                  stampa il link invece di aprire il browser. Login di Filip dal megamac (15/10):
      ssh -L 3000:127.0.0.1:3000 filip 'python3 ~/ceo-vault/_system/tools/gcal.py auth --link'
      e il link si apre in Safari sul megamac: il ritorno su localhost:3000 passa dal tunnel e il token si salva su Filip
  python3 gcal.py eventi 2026-10-01 2026-10-10 [--da-adesso] [--id]   stampa gli eventi (--id: anche l'id per sposta/cancella)
  python3 gcal.py crea "Titolo" 2026-10-16T15:00 2026-10-16T16:00 [--luogo "..."] [--nota "..."]   (AAAA-MM-GG = tutto il giorno)
      [--meet] [--invita email]... [--ok]   --meet: link Meet + Ale invitato; con invitati Google manda l'invito via mail, quindi serve --ok:
      si mette solo dopo il suo sì su titolo, giorno, ora e invitati
  python3 gcal.py sposta <id> 2026-10-16T17:00 2026-10-16T18:00
  python3 gcal.py cancella <id>                solo dopo l'ok esplicito di Ale
Da codice:
  import gcal; gcal.eventi(dal, al, da_adesso=False) -> [{"titolo", "inizio", "fine", "tutto_il_giorno", "invitati"}]
  inizio/fine: datetime con fuso locale; per gli eventi di tutto il giorno fine = giorno dopo l'ultimo (come Google).
"""
import base64
import datetime as dt
import json
import os
import sys
import time
import urllib.parse
import urllib.request
import uuid

CALENDARIO = "Sandro 2.0"
KEYS = os.path.expanduser("~/.config/gcal/client.json")
TOKEN = os.path.expanduser("~/.config/gcal/token.json")
SCOPE = "https://www.googleapis.com/auth/calendar.events https://www.googleapis.com/auth/calendar.readonly"
if "--admin" in sys.argv:  # solo Ale su info@: serve a `condividi`
    SCOPE += " https://www.googleapis.com/auth/calendar.acls"
REDIRECT = "http://localhost:3000/oauth2callback"
API = "https://www.googleapis.com/calendar/v3"


def _client():
    k = json.load(open(KEYS))
    k = k.get("installed", k.get("web", k))
    return k["client_id"], k["client_secret"]


def _post(url, dati):
    req = urllib.request.Request(url, data=urllib.parse.urlencode(dati).encode(), method="POST")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def _salva(tok):
    os.makedirs(os.path.dirname(TOKEN), mode=0o700, exist_ok=True)
    fd = os.open(TOKEN, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f:
        json.dump(tok, f, indent=2)


def auth():
    """Login OAuth una volta sola: server locale sulla porta 3000 (redirect gia' registrato nel client)."""
    import http.server
    import secrets
    import webbrowser
    cid, _ = _client()
    stato = secrets.token_urlsafe(16)
    url = "https://accounts.google.com/o/oauth2/v2/auth?" + urllib.parse.urlencode({
        "client_id": cid, "redirect_uri": REDIRECT, "response_type": "code", "scope": SCOPE,
        "access_type": "offline", "prompt": "consent select_account", "state": stato})
    preso = {}

    class H(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
            if q.get("state", [""])[0] == stato and "code" in q:
                preso["code"] = q["code"][0]
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write("Fatto, puoi chiudere questa pagina.".encode())

        def log_message(self, *a):
            pass

    srv = http.server.HTTPServer(("127.0.0.1", 3000), H)
    if "--link" in sys.argv:
        print("Apri questo link nel browser (login Google, calendario lettura e scrittura):\n" + url, flush=True)
    else:
        print("Apro il browser per il login Google (calendario lettura e scrittura)...")
        webbrowser.open(url)
    while "code" not in preso:
        srv.handle_request()
    cid, sec = _client()
    tok = _post("https://oauth2.googleapis.com/token", {
        "code": preso["code"], "client_id": cid, "client_secret": sec, "redirect_uri": REDIRECT,
        "grant_type": "authorization_code"})
    if "refresh_token" not in tok:
        sys.exit("Google non ha dato il refresh_token: riprova")
    tok["scadenza"] = time.time() + tok.get("expires_in", 3600) - 60
    try:  # tiene l'id del calendario gia' trovato
        tok.setdefault("calendario_id", json.load(open(TOKEN)).get("calendario_id"))
    except (OSError, ValueError):
        pass
    _salva(tok)
    print("OK, token in", TOKEN)


def _accesso():
    tok = json.load(open(TOKEN))
    if tok.get("access_token") and tok.get("scadenza", 0) > time.time():
        return tok["access_token"]
    cid, sec = _client()
    nuovo = _post("https://oauth2.googleapis.com/token", {
        "refresh_token": tok["refresh_token"], "client_id": cid, "client_secret": sec, "grant_type": "refresh_token"})
    tok["access_token"] = nuovo["access_token"]
    tok["scadenza"] = time.time() + nuovo.get("expires_in", 3600) - 60
    _salva(tok)
    return tok["access_token"]


def _get(percorso, **par):
    url = API + percorso + ("?" + urllib.parse.urlencode(par) if par else "")
    req = urllib.request.Request(url, headers={"Authorization": "Bearer " + _accesso()})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def _id_calendario():
    tok = json.load(open(TOKEN))
    if tok.get("calendario_id"):
        return tok["calendario_id"]
    pagina = None
    while True:
        r = _get("/users/me/calendarList", **({"pageToken": pagina} if pagina else {}))
        for c in r.get("items", []):
            if c.get("summary") == CALENDARIO:
                tok = json.load(open(TOKEN))
                tok["calendario_id"] = c["id"]
                _salva(tok)
                return c["id"]
        pagina = r.get("nextPageToken")
        if not pagina:
            raise RuntimeError(f"calendario '{CALENDARIO}' non trovato nell'account Google del token")


def eventi(dal, al, da_adesso=False):
    """Eventi tra dal e al (date, estremi inclusi), ricorrenze espanse, ordinati per inizio. Cancellati esclusi."""
    if isinstance(dal, str):
        dal = dt.date.fromisoformat(dal[:10])
    if isinstance(al, str):
        al = dt.date.fromisoformat(al[:10])
    lo = dt.datetime.combine(dal, dt.time.min).astimezone()
    hi = dt.datetime.combine(al + dt.timedelta(days=1), dt.time.min).astimezone()
    if da_adesso:
        lo = max(lo, dt.datetime.now().astimezone())
    cid = urllib.parse.quote(_id_calendario(), safe="")
    out, pagina = [], None
    while True:
        par = {"timeMin": lo.isoformat(), "timeMax": hi.isoformat(), "singleEvents": "true",
               "orderBy": "startTime", "maxResults": 2500}
        if pagina:
            par["pageToken"] = pagina
        r = _get(f"/calendars/{cid}/events", **par)
        for e in r.get("items", []):
            if e.get("status") == "cancelled":
                continue
            s, f = e.get("start", {}), e.get("end", {})
            tutto = "date" in s
            if tutto:
                ini = dt.datetime.combine(dt.date.fromisoformat(s["date"]), dt.time.min).astimezone()
                fin = dt.datetime.combine(dt.date.fromisoformat(f.get("date", s["date"])), dt.time.min).astimezone()
            else:
                ini = dt.datetime.fromisoformat(s["dateTime"].replace("Z", "+00:00")).astimezone()
                fin = dt.datetime.fromisoformat(f.get("dateTime", s["dateTime"]).replace("Z", "+00:00")).astimezone()
            invitati = [a.get("displayName") or a.get("email", "") for a in e.get("attendees", []) if not a.get("resource")]
            out.append({"titolo": e.get("summary", ""), "inizio": ini, "fine": fin, "tutto_il_giorno": tutto,
                        "invitati": [x for x in invitati if x], "id": e.get("id", ""),
                        "email": [a["email"].lower() for a in e.get("attendees", []) if a.get("email") and not a.get("resource")]})
        pagina = r.get("nextPageToken")
        if not pagina:
            break
    out.sort(key=lambda x: (x["inizio"], x["titolo"]))
    return out


# Scrittura (15/10/2026, Ale: "lettura e scrittura"). Orari senza fuso = Europe/Rome; AAAA-MM-GG = tutto il giorno
# (la fine e' il giorno DOPO l'ultimo, come Google). Cancellare: solo dopo l'ok esplicito di Ale (skill calendario).


def _calendari_2():
    # 16/12/2026: i calendari di info@ non finiscono più in «2.0» («Matte», «Sandro»…): quelli scrivibili, senza il principale
    # dell'account (per il team è il suo calendario personale di Google, non quello di Lemons)
    r = _get("/users/me/calendarList", maxResults="250")
    return {c["summary"]: c["id"] for c in r.get("items", [])
            if c.get("accessRole") in ("owner", "writer") and not c.get("primary")}


def condividi(calendario, email):
    """Solo Ale, login di info@ con `auth --admin` (16/12/2026): una persona scrive solo sul suo calendario.
    Condivisione Google nativa (ruolo writer = «Apportare modifiche agli eventi»), senza mail di notifica."""
    cal = _calendari_2()
    if calendario not in cal:
        sys.exit(f"calendario «{calendario}» non trovato. Ci sono: " + ", ".join(sorted(cal)))
    url = API + "/calendars/" + urllib.parse.quote(cal[calendario]) + "/acl?sendNotifications=false"
    corpo = json.dumps({"role": "writer", "scope": {"type": "user", "value": email.strip().lower()}}).encode()
    req = urllib.request.Request(url, data=corpo, method="POST",
                                 headers={"Authorization": "Bearer " + _accesso(), "Content-Type": "application/json"})
    try:
        urllib.request.urlopen(req, timeout=30).read()
    except urllib.error.HTTPError as e:
        if e.code == 403:
            sys.exit("manca il permesso di condividere: rifai il login di info@ con `gcal.py auth --admin`")
        raise
    print(f"Fatto: {email} può modificare gli eventi di «{calendario}» (e solo di quello).")


def setup(cod=None, calendario=None, email=None):
    """Team (dal 16/12/2026): i calendari («Matte», «Berni»…) sono di info@, ognuno condiviso solo a chi lo usa.
    Login col proprio account Lemons, poi si sceglie il calendario e la mail da invitare a ogni Meet. Si può fare in più passi."""
    if cod:
        sys.exit("dal 16/12 il codice LEMONS-MEET non si usa più: lancia `gcal.py setup` senza codice e fai il login col tuo account Lemons")
    if not os.path.exists(TOKEN):
        print("Login col tuo account Lemons (nome@lemonsintheroom.com): vedrai solo il calendario che ti è stato condiviso.")
        auth()
    cal = _calendari_2()
    if not cal:
        sys.exit("nessun calendario condiviso con questo account: chiedi ad Alessandro di condividerti il tuo")
    if not calendario:
        print("Accesso ok. Calendari:", ", ".join(sorted(cal)))
        sys.exit(2)
    if calendario not in cal:
        sys.exit(f"calendario «{calendario}» non trovato. Ci sono: " + ", ".join(sorted(cal)))
    tok = json.load(open(TOKEN))
    tok["calendario_id"] = cal[calendario]
    if email:
        tok["invita_sempre"] = email.strip().lower()
    _salva(tok)
    if not tok.get("invita_sempre"):
        sys.exit(f"calendario «{calendario}» salvato; manca la mail da invitare: setup --email nome@lemonsintheroom.com")
    print(f"Fatto: le call partono da info@, vanno su «{calendario}» e invitano sempre {tok['invita_sempre']}.")


def _scrivi(metodo, percorso, corpo=None):
    req = urllib.request.Request(API + percorso, method=metodo, data=json.dumps(corpo).encode() if corpo is not None else None,
                                 headers={"Authorization": "Bearer " + _accesso(), "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        testo = r.read()
    return json.loads(testo) if testo else {}


def _orario(s):
    return {"date": s} if len(s) == 10 else {"dateTime": s if len(s) > 16 else s + ":00", "timeZone": "Europe/Rome"}


def crea(titolo, inizio, fine, luogo=None, descrizione=None, invitati=(), meet=False):
    """Con meet=True: link Google Meet e chi usa il calendario sempre invitato (MAIL_PERSONALE in ~/.zshenv, o `invita_sempre` del token). Con invitati: Google manda l'invito
    a tutti (sendUpdates=all). Dal 05/12/2026 sostituisce skills/calendar-meet-lemons/scripts/create_event.py (gcalcli tolto)."""
    corpo = {"summary": titolo, "start": _orario(inizio), "end": _orario(fine)}
    if luogo:
        corpo["location"] = luogo
    if descrizione:
        corpo["description"] = descrizione
    invitati = list(invitati)
    if meet and _id_calendario() != "primary":  # i calendari «Nome 2.0» sono di info@: chi lo usa va invitato, sennò il Meet non gli arriva
        io = os.environ.get("MAIL_PERSONALE") or json.load(open(TOKEN)).get("invita_sempre", "")
        if not io:
            sys.exit("non so chi invitare: manca MAIL_PERSONALE in ~/.zshenv (Ale) o `gcal.py setup --email` (team). Evento NON creato")
        if io not in invitati:
            invitati.append(io)
    if meet:
        corpo["conferenceData"] = {"createRequest": {"requestId": uuid.uuid4().hex, "conferenceSolutionKey": {"type": "hangoutsMeet"}}}
    if invitati:
        corpo["attendees"] = [{"email": e} for e in invitati]
    q = "?conferenceDataVersion=1&sendUpdates=" + ("all" if invitati else "none")
    return _scrivi("POST", f"/calendars/{urllib.parse.quote(_id_calendario(), safe='')}/events{q}", corpo)


def sposta(evento_id, inizio, fine):
    return _scrivi("PATCH", f"/calendars/{urllib.parse.quote(_id_calendario(), safe='')}/events/{urllib.parse.quote(evento_id, safe='')}",
                   {"start": _orario(inizio), "end": _orario(fine)})


def cancella(evento_id):
    return _scrivi("DELETE", f"/calendars/{urllib.parse.quote(_id_calendario(), safe='')}/events/{urllib.parse.quote(evento_id, safe='')}")


if __name__ == "__main__":
    a = sys.argv[1:]

    def opzione(nome):
        return a[a.index(nome) + 1] if nome in a and a.index(nome) + 1 < len(a) else None

    if a[:1] == ["auth"]:
        auth()
    elif a[:1] == ["eventi"] and len(a) >= 3:
        for e in eventi(a[1], a[2], da_adesso="--da-adesso" in a):
            q = e["inizio"].strftime("%Y-%m-%d") if e["tutto_il_giorno"] else e["inizio"].strftime("%Y-%m-%d %H:%M") + "-" + e["fine"].strftime("%H:%M")
            print(q, e["titolo"], ("· " + ", ".join(e["invitati"])) if e["invitati"] else "", f"[{e['id']}]" if "--id" in a else "")
    elif a[:1] == ["setup"]:
        setup(opzione("--codice"), opzione("--calendario"), opzione("--email"))
    elif a[:1] == ["calendari"]:
        print("\n".join(sorted(_calendari_2())))
    elif a[:1] == ["condividi"] and len(a) >= 3:
        condividi(a[1], a[2])
    elif a[:1] == ["crea"] and len(a) >= 4:
        invitati = [a[i + 1] for i, x in enumerate(a[:-1]) if x == "--invita"]
        if invitati and "--ok" not in a:      # 22/12/2026: la regola del 05/12 («sempre conferma») stava solo scritta; ora la fa rispettare il comando
            sys.exit(f"NON creato: con --invita parte una mail a {', '.join(invitati)}. Prima si mostrano titolo, giorno, ora e invitati a chi ha "
                     f"chiesto la call («{a[1]}», {a[2]} - {a[3][-5:]}); dopo il suo sì si rilancia lo stesso comando con --ok in fondo.")
        e = crea(a[1], a[2], a[3], luogo=opzione("--luogo"), descrizione=opzione("--nota"), invitati=invitati, meet="--meet" in a)
        print("creato:", e.get("summary"), e.get("start"), f"[{e.get('id')}]", e.get("htmlLink", ""))
        if e.get("hangoutLink"):
            print("meet:", e["hangoutLink"])
        if e.get("attendees"):
            print("invito mandato a:", ", ".join(x["email"] for x in e["attendees"]))
    elif a[:1] == ["sposta"] and len(a) >= 4:
        e = sposta(a[1], a[2], a[3])
        print("spostato:", e.get("summary"), e.get("start"), "->", e.get("end"))
    elif a[:1] == ["cancella"] and len(a) >= 2:
        cancella(a[1])
        print("cancellato:", a[1])
    else:
        print(__doc__)
