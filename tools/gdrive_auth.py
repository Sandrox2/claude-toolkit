#!/usr/bin/env python3
"""gdrive_auth.py: login di Google Drive, Fogli e Documenti per `gdrive` e `gsuite` | Created: 2026-12-08 | Owner: Alessandro Napoli

Il client OAuth pubblico di terzi usato fino al 07/12 è stato cancellato dal suo proprietario (`deleted_client`).
Da ora si usa il nostro: client «filip-gcal» del progetto Google Cloud `lemons-calendar-filip` (consenso interno
dell'organizzazione, non scade), lo stesso del calendario (`~/.config/gcal/client.json`).

  gdrive_auth.py           apre il browser
  gdrive_auth.py --link    stampa il link (da aprire in Safari); il ritorno è su localhost:3000
  Sul server Filip dal megamac:
      ssh -L 3000:127.0.0.1:3000 filip 'python3 ~/ceo-vault/_system/tools/gdrive_auth.py --link'

Scrive ~/.config/mcp-gdrive/token.json (refresh_token, client_id, client_secret): `gdrive_cli.py` e `gsuite_cli.py`
lo leggono così com'è. Se dopo il login una chiamata risponde «API has not been used in project»: nel progetto vanno
accese Google Drive API, Google Sheets API e Google Docs API (console Google Cloud, una volta sola).
"""
import http.server
import json
import os
import secrets
import sys
import urllib.parse
import urllib.request
import webbrowser

KEYS = os.path.expanduser("~/.config/gcal/client.json")
TOKEN = os.path.expanduser("~/.config/mcp-gdrive/token.json")
REDIRECT = "http://localhost:3000/oauth2callback"
SCOPE = " ".join(["https://www.googleapis.com/auth/drive", "https://www.googleapis.com/auth/spreadsheets",
                  "https://www.googleapis.com/auth/documents"])


def main():
    k = json.load(open(KEYS))
    k = k.get("installed") or k.get("web") or k
    cid, sec = k["client_id"], k["client_secret"]
    stato = secrets.token_urlsafe(16)
    url = "https://accounts.google.com/o/oauth2/v2/auth?" + urllib.parse.urlencode({
        "client_id": cid, "redirect_uri": REDIRECT, "response_type": "code", "scope": SCOPE,
        "access_type": "offline", "prompt": "consent select_account", "state": stato,
        "hd": "lemonsintheroom.com"})      # il client è interno all'organizzazione: con un account personale Google dà errore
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
        print("Apri questo link nel browser (login Google: Drive, Fogli, Documenti):\n" + url, flush=True)
    else:
        webbrowser.open(url)
    while "code" not in preso:
        srv.handle_request()
    dati = urllib.parse.urlencode({"code": preso["code"], "client_id": cid, "client_secret": sec,
                                   "redirect_uri": REDIRECT, "grant_type": "authorization_code"}).encode()
    tok = json.loads(urllib.request.urlopen(urllib.request.Request("https://oauth2.googleapis.com/token", data=dati), timeout=30).read())
    if "refresh_token" not in tok:
        sys.exit("Google non ha dato il refresh_token: riprova")
    os.makedirs(os.path.dirname(TOKEN), exist_ok=True)
    with open(TOKEN, "w") as f:
        json.dump({"type": "authorized_user", "client_id": cid, "client_secret": sec, "refresh_token": tok["refresh_token"]}, f)
    os.chmod(TOKEN, 0o600)
    print("OK, token in", TOKEN)


if __name__ == "__main__":
    main()
