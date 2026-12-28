#!/usr/bin/env python3
"""guardia_leggi.py: le LEGGI di CLAUDE.md rese eseguibili | Created: 2026-11-22 | Owner: Alessandro Napoli

Aggancio PreToolUse di Claude Code. Le leggi scritte in CLAUDE.md sono testo: il
modello le legge e di solito le segue, ma niente le applica. Qui diventano un
controllo che gira prima di ogni chiamata e vale anche in `bypassPermissions`.

Cosa fa (decisione `deny` = non parte, `ask` = chiede conferma ad Ale):
  chiavi      deny  stampare o copiare un file `.env` (Read, cat, grep che mostra i valori)
  firmati     deny  scrivere sopra un file firmato (nome con "firmato"/"signed" o .p7m)
  posta       deny  inviare una mail (msmtp, sendmail, himalaya send, smtplib, API di invio)
  pubblicare  deny  pubblicare o inviare sui social via treg (post.create, message.send...)
  notion      ask   ogni scrittura su Notion (MCP o curl), con scritto se il bersaglio è in allowlist
  chat        ask   toccare dati o app di WhatsApp e Telegram
  calendario  ask   cancellare un evento (`gcal.py cancella`)
  finestre    deny  (dal 22/12) aprire una finestra nuova di Safari o Terminale quando ce n'è già una,
                    o riaprire una pagina che è già in una scheda. Ale lo ha ripetuto quattro volte.
                    Vede solo i comandi del terminale, non i gesti di Mani.
  github      deny  (dal 22/12) `gh pr merge`: GitHub firma l'unione con la mail personale di Ale, e 13 commit
                    pubblici sono usciti così. `git push --no-verify`: ask.

Limiti, detti chiari: guarda la forma del comando, non il suo effetto. Uno script
Python che legge il `.env` e lo stampa passa. È una rete per gli errori comuni,
non una cassaforte.

Qualunque errore interno = nessuna decisione (exit 0): la guardia non deve mai
fermare una sessione perché si è rotta lei.

Prova a mano:
  echo '{"tool_name":"Bash","tool_input":{"command":"cat ~/ceo-vault/_system/.env"}}' | python3 guardia_leggi.py
Registro dei blocchi (senza il comando, per non scrivere segreti): ~/.claude/guardia_leggi.jsonl
"""
import json
import os
import re
import shlex
import subprocess
import sys
from datetime import datetime

HOME = os.path.expanduser("~")
REGISTRO = os.path.join(HOME, ".claude", "guardia_leggi.jsonl")
ALLOWLIST_NOTION = os.path.join(HOME, "ceo-vault/_system/_ops/domini_indirizzi.json")

# ---------------------------------------------------------------- testi

MSG_CHIAVI = (
    "LEGGE chiavi: il contenuto di un file .env non si stampa e non si copia. "
    "Nomi delle chiavi: grep -o '^[A-Z_]*' FILE. Usare una chiave: set -a; source FILE; set +a, "
    "oppure K=$(grep '^NOME=' FILE | cut -d= -f2-). Controllare una voce: grep -c '^NOME=valore' FILE. "
    "Passare un valore ad Ale: aggiungere | pbcopy."
)
MSG_FIRMATI = (
    "LEGGE firmati: un documento firmato non si sovrascrive mai. "
    "La nuova versione è un file nuovo, con un altro nome (data nel nome)."
)
MSG_POSTA = (
    "LEGGE posta: mai inviare, solo bozze. Usa draft_write.py o draft_reply.py "
    "(skill email-drafts-lemons): Ale invia da Spark."
)
MSG_GITHUB = (
    "REGOLA github: niente unioni fatte da GitHub, le firma con la mail personale di Ale. Si unisce in locale: "
    "git merge --no-ff RAMO, poi git push (la PR si chiude da sola). La regola si toglie quando Ale accende "
    "«Keep my email addresses private» nel suo account."
)
UNIONE = re.compile(r"(?:^|\s)pr\s+(?:(?:-R|--repo)[ =]\S+\s+)*merge(?:\s|$)|pulls/\d+/merge\b")
DOCUMENTO = re.compile(r"<<-?\s*(['\"]?)(\w+)\1[^\n]*\n.*?\n\s*\2\b", re.S)      # il testo passato a un comando con <<
MSG_PUBBLICARE = (
    "LEGGE: mai pubblicare né inviare sui social. Prepara il testo come bozza, pubblica Ale."
)

# ---------------------------------------------------------------- .env

ENV_NOME = re.compile(r"\.env(?!\.(?:example|sample|template|dist)$)(?:\.[\w.-]+)?$")

STAMPA = {"cat", "head", "tail", "less", "more", "bat", "nl", "strings", "base64",
          "xxd", "od", "hexdump", "tac"}
FILTRA = {"grep", "egrep", "fgrep", "rg", "ag", "awk", "sed", "cut", "sort"}
COPIA = {"cp", "scp", "rsync", "ditto"}
SCARICHI_SICURI = {"pbcopy", "wc", "md5", "md5sum", "shasum", "sha256sum"}
INVOLUCRI = {"filip", "ssh", "bash", "sh", "zsh", "eval"}
PREFISSI = {"sudo", "command", "time", "nohup", "exec", "env", "noglob", "builtin"}

# ---------------------------------------------------------------- firmati

FIRMATO_RE = re.compile(r"(?i)firmat[oaie](?![a-z])|(?<!un)signed|sottoscritt|\.p7m$")

# ---------------------------------------------------------------- treg / social

PIATTAFORME = {"linkedin", "x", "facebook", "instagram", "tiktok", "slack", "threads",
               "bluesky", "reddit", "youtube", "telegram", "whatsapp", "discord",
               "pinterest", "gmail", "email", "sms"}
AZIONI = {"create", "send", "publish", "reply", "repost", "like", "follow", "unfollow",
          "delete", "update", "remove", "post", "comment", "share", "connect", "invite"}

# ---------------------------------------------------------------- chat private

CHAT_RE = re.compile(
    r"group\.net\.whatsapp|ChatStorage\.sqlite|keepcoder\.Telegram|"
    r"net\.whatsapp\.WhatsApp/Data/(?!tmp/documents/)"
)
CHAT_APP = re.compile(r"(?i)whatsapp|telegram")

# ---------------------------------------------------------------- notion

NOTION_SCRIVE = re.compile(r"(?i)patch|update|delete|create|move|duplicate|append|archive|trash|post-page")
NOTION_LEGGE = re.compile(r"(?i)search|query|retrieve|get-|list|fetch")
UUID_RE = re.compile(r"[0-9a-fA-F]{8}-?[0-9a-fA-F]{4}-?[0-9a-fA-F]{4}-?[0-9a-fA-F]{4}-?[0-9a-fA-F]{12}")

POSTA_API = re.compile(
    r"smtps?://|api\.resend\.com/emails|api\.sendgrid\.com/v3/mail/send|"
    r"api\.mailgun\.net/[^\s'\"]*/messages|gmail/v1/users/[^/\s]+/(?:messages|drafts)/send"
)


# ================================================================ shell

def spezza(cmd):
    """Divide un comando di shell in pipeline e stadi, rispettando gli apici.

    Ritorna una lista di (stadi, catturata): `stadi` sono i pezzi separati da `|`,
    `catturata` è vera se la pipeline sta dentro `$( )` o tra apici inversi, cioè
    il suo output finisce in una variabile e non a schermo.
    """
    fatte = []
    pila = [{"q": None, "tipo": "top", "stadi": [], "buf": []}]

    def chiudi_stadio(c):
        c["stadi"].append("".join(c["buf"]))
        c["buf"] = []

    def chiudi_pipeline(c):
        chiudi_stadio(c)
        stadi = [s for s in c["stadi"] if s.strip()]
        if stadi:
            fatte.append((stadi, c["tipo"] in ("sub", "bt")))
        c["stadi"] = []

    i, n = 0, len(cmd)
    while i < n:
        c = pila[-1]
        ch = cmd[i]
        if c["q"] == "'":
            if ch == "'":
                c["q"] = None
            c["buf"].append(ch)
            i += 1
            continue
        if ch == "\\" and i + 1 < n:
            c["buf"].append(cmd[i:i + 2])
            i += 2
            continue
        if cmd.startswith("$(", i):
            pila.append({"q": None, "tipo": "sub", "stadi": [], "buf": []})
            i += 2
            continue
        if ch == "`":
            if c["tipo"] == "bt":
                chiudi_pipeline(c)
                pila.pop()
                pila[-1]["buf"].append(" _SUB_ ")
            else:
                pila.append({"q": None, "tipo": "bt", "stadi": [], "buf": []})
            i += 1
            continue
        if c["q"] == '"':
            if ch == '"':
                c["q"] = None
            c["buf"].append(ch)
            i += 1
            continue
        if ch in "'\"":
            c["q"] = ch
            c["buf"].append(ch)
        elif ch == "(":
            pila.append({"q": None, "tipo": "par", "stadi": [], "buf": []})
        elif ch == ")":
            if len(pila) > 1:
                chiudi_pipeline(c)
                pila.pop()
                pila[-1]["buf"].append(" _SUB_ ")
        elif cmd.startswith("||", i) or cmd.startswith("&&", i):
            chiudi_pipeline(c)
            i += 2
            continue
        elif ch == "&" and (cmd[i - 1:i] == ">" or cmd[i + 1:i + 2] == ">"):
            c["buf"].append(ch)
        elif ch in ";\n&":
            chiudi_pipeline(c)
        elif ch == "|":
            chiudi_stadio(c)
        else:
            c["buf"].append(ch)
        i += 1
    while pila:
        chiudi_pipeline(pila.pop())
    return fatte


def parole(stadio):
    try:
        return shlex.split(stadio, posix=True)
    except ValueError:
        return stadio.split()


def lettore(tok):
    """Il comando vero di uno stadio, saltando VAR=valore, sudo e simili."""
    for j, t in enumerate(tok):
        if re.match(r"^[A-Za-z_]\w*=", t) or t in PREFISSI:
            continue
        return os.path.basename(t), tok[j + 1:]
    return "", []


def percorso(p, cwd):
    p = os.path.expandvars(os.path.expanduser(p.replace("$HOME", HOME)))
    return p if os.path.isabs(p) else os.path.normpath(os.path.join(cwd or HOME, p))


def argomenti(resto):
    """Gli argomenti di uno stadio senza bandiere e senza i file di destinazione di > e >>."""
    arg, salta = [], False
    for t in resto:
        if salta:
            salta = False
        elif re.match(r"^(\d|&)?>{1,2}$", t):
            salta = True
        elif re.match(r"^(\d|&)?>{1,2}.", t) or (t.startswith("-") and len(t) > 1):
            continue
        else:
            arg.append(t)
    return arg


def e_env(t):
    return bool(ENV_NOME.match(os.path.basename(t.rstrip("/"))))


def legge_env(nome, resto):
    """Vero se tra i file che lo stadio legge c'è un .env (il pattern di grep e lo script di sed non contano)."""
    arg = argomenti(resto)
    if nome in ("grep", "egrep", "fgrep", "rg", "ag", "sed", "awk"):
        arg = arg[1:]
    return any(e_env(a) for a in arg)


def firmato_esistente(p, cwd):
    full = percorso(p, cwd)
    return bool(FIRMATO_RE.search(os.path.basename(full))) and os.path.isfile(full)


# ================================================================ regole Bash

def env_stadio_sicuro(nome, stadio, tok):
    """Uno stadio che legge un .env ma non ne mostra i valori."""
    if nome in ("grep", "egrep", "fgrep", "rg", "ag"):
        bandiere = "".join(t[1:] for t in tok if re.match(r"^-[A-Za-z]+$", t))
        lunghe = {t for t in tok if t.startswith("--")}
        if set(bandiere) & set("cqlL") or lunghe & {"--count", "--quiet", "--files-with-matches"}:
            return True
        if "o" in bandiere or "--only-matching" in lunghe:
            return not re.search(r"=(?:\.|\[|\(|\\[SswWdD.])", stadio)
        return False
    if nome == "sed":
        if any(re.match(r"^(-i|--in-place)", t) for t in tok):
            return True
        return bool(re.search(r"s(.)=\.\*\$?\1", stadio))
    if nome == "awk":
        return "$1" in stadio and "$2" not in stadio and "$0" not in stadio
    if nome == "cut":
        return bool(re.search(r"-f\s*1(?![\d,-])", stadio))
    return False


def scarico_sicuro(stadi_dopo):
    for s in stadi_dopo:
        tok = parole(s)
        nome, resto = lettore(tok)
        if nome in SCARICHI_SICURI:
            return True
        if nome in FILTRA and env_stadio_sicuro(nome, s, resto):
            return True
    return False


REDIR = re.compile(r"(?<![&\d>])>{1,2}\s*(\"[^\"]+\"|'[^']+'|[^\s&|;]+)")


def redirezioni(stadio):
    """I file verso cui uno stadio scrive con > o >>, ignorando i > dentro gli apici."""
    tra_apici, q = [], None
    for ch in stadio:
        if q:
            tra_apici.append(True)
            if ch == q:
                q = None
        elif ch in "'\"":
            q = ch
            tra_apici.append(True)
        else:
            tra_apici.append(False)
    return [m.group(1).strip("'\"") for m in REDIR.finditer(stadio) if not tra_apici[m.start()]]


def va_su_file(stadi):
    """Redirezione verso un file vero: è una copia."""
    for s in stadi:
        for d in redirezioni(s):
            if not d.startswith("/dev/"):
                return True
    return False


# ================================================================ finestre

MSG_FINESTRE = (
    "REGOLA finestre (Ale, detta quattro volte): c'è già una finestra di %s aperta, si usa una scheda lì dentro. %s"
)
COME_SAFARI = "Safari: tell application \"Safari\" to tell front window to set current tab to (make new tab with properties {URL:\"...\"})."
COME_TERMINALE = ("Una sessione di Claude nuova: python3 ~/Documents/deus-ex-machina/src/voice/scheda.py \"Nome breve\" <<'FINE' … FINE, che la mette in una scheda. "
                  "Altro: do script \"...\" in front window solo se è libera.")


def osa(script):
    try:
        r = subprocess.run(["/usr/bin/osascript", "-e", script], capture_output=True, text=True, timeout=3)
        return r.stdout.strip() if r.returncode == 0 else ""
    except Exception:
        return ""


def ha_finestra(app):
    """True se l'app è accesa e ha almeno una finestra vera, anche ridotta nel Dock. Non accende mai l'app
    (niente pgrep: non vede il Terminale da cui parte questa sessione)."""
    n = osa('if application "%s" is running then\ntell application "%s" to return (count of (windows whose visible is true)) '
            '+ (count of (windows whose miniaturized is true))\nend if\nreturn 0' % (app, app))
    return n.isdigit() and int(n) > 0


def schede_safari():
    """[(finestra, scheda, url)] delle schede aperte."""
    if not ha_finestra("Safari"):
        return []
    testo = osa('set o to ""\ntell application "Safari"\nrepeat with w from 1 to count of windows\ntry\n'
                'repeat with t from 1 to count of tabs of window w\n'
                'set o to o & w & " " & t & " " & (URL of tab t of window w) & linefeed\n'
                'end repeat\nend try\nend repeat\nend tell\nreturn o')
    return [tuple(r.split(" ", 2)) for r in testo.splitlines() if r.count(" ") >= 2]


def url_uguale(a, b):
    def n(u):
        return re.sub(r"^https?://(www\.)?", "", u.split("#")[0]).rstrip("/")
    # con un'ancora diversa la pagina è la stessa ma il punto no: conta solo se l'ancora manca o coincide
    ancora = b.partition("#")[2]
    return n(a) == n(b) and (not ancora or ancora == a.partition("#")[2])


def finestre(nome, resto, stadio):
    """Motivo del blocco, oppure None."""
    if nome == "open":
        app = ""
        for j, t in enumerate(resto):
            if re.match(r"^-[a-zA-Z]*a$", t) and j + 1 < len(resto):
                app = resto[j + 1]
        nuova = any(re.match(r"^-[a-zA-Z]*n[a-zA-Z]*$", t) for t in resto)
        for a in ("Safari", "Terminal"):
            if nuova and app.lower().startswith(a.lower()) and ha_finestra(a):
                return MSG_FINESTRE % (a, COME_SAFARI if a == "Safari" else COME_TERMINALE)
        if app and not app.lower().startswith("safari"):
            return None
        for u in (t for t in resto if re.match(r"https?://", t)):
            for w, t, aperta in schede_safari():
                if url_uguale(aperta, u):
                    return ("REGOLA finestre: questa pagina è già aperta in Safari (finestra %s, scheda %s). Porta davanti quella: "
                            "tell application \"Safari\" to set current tab of window %s to tab %s of window %s, poi activate."
                            % (w, t, w, t, w))
    if nome == "osascript":
        if re.search(r"(?i)safari", stadio) and re.search(r"(?i)make\s+new\s+(document|window)", stadio) and ha_finestra("Safari"):
            return MSG_FINESTRE % ("Safari", COME_SAFARI)
        if re.search(r"(?i)application\s+\\?\"Terminal\\?\"", stadio) and ha_finestra("Terminal"):
            for m in re.finditer(r"(?i)\bdo\s+script\b[^\n]*", stadio):
                if not re.search(r"(?i)\bin\s+(front\s+window|window|selected\s+tab|tab|first\s+window|\w+$)", m.group(0)):
                    return MSG_FINESTRE % ("Terminale", COME_TERMINALE)
    return None


HEREDOC = re.compile(r"<<-?[ \t]*(['\"]?)(\w+)\1([^\n]*)\n(.*?)\n[ \t]*\2[ \t]*(?=\n|$)", re.S)


def finestre_cmd(cmd):
    """La regola sulle finestre su tutto il comando: il testo di un heredoc conta solo se lo legge osascript."""
    if not re.search(r"\b(open|osascript)\b", cmd):
        return None
    corpi = [m.group(4) for m in HEREDOC.finditer(cmd)]
    for stadi, _ in spezza(HEREDOC.sub(lambda m: " " + m.group(3), cmd)):
        for stadio in stadi:
            nome, resto = lettore(parole(stadio))
            if nome in ("open", "osascript"):
                da_heredoc = nome == "osascript" and "-e" not in resto
                motivo = finestre(nome, resto, stadio + ("\n" + "\n".join(corpi) if da_heredoc else ""))
                if motivo:
                    return motivo
    return None


def bash(cmd, cwd, profondita=0):
    """Ritorna (decisione, regola, motivo) oppure None."""
    testo = cmd.strip()
    if testo == "true # guardia-prova-ask":
        return ("ask", "prova", "Prova della guardia: conferma per far passare un comando vuoto.")
    if testo == "true # guardia-prova-deny":
        return ("deny", "prova", "Prova della guardia: blocco riuscito.")

    if CHAT_RE.search(cmd):
        return ("ask", "chat", "LEGGE chat: i dati di WhatsApp e Telegram non si toccano senza richiesta esplicita di Ale. Confermi?")
    if re.search(r"gcal\.py[\"']?\s+cancella\b", cmd):
        return ("ask", "calendario", "LEGGE calendario: un evento si cancella solo con l'ok di Ale. Confermi?")
    if POSTA_API.search(cmd) and not re.match(r"\s*(grep|rg|echo|printf)\b", cmd):
        return ("deny", "posta", MSG_POSTA)
    if "smtplib" in cmd and re.search(r"\.send(?:mail|_message)\(", cmd):
        return ("deny", "posta", MSG_POSTA)

    if profondita == 0:
        try:
            motivo = finestre_cmd(cmd)
        except Exception:
            motivo = None       # un guaio qui non deve spegnere le leggi sotto
        if motivo:
            return ("deny", "finestre", motivo)

    for stadi, catturata in spezza(cmd):
        for k, stadio in enumerate(stadi):
            tok = parole(stadio)
            nome, resto = lettore(tok)
            if not nome:
                continue
            if nome == "cd" and resto:
                cwd = percorso(resto[0], cwd)
                continue

            # dentro ssh, filip, bash -c: si guarda anche il comando tra apici
            if nome in INVOLUCRI and profondita < 3:
                dentro = [t for t in resto if " " in t]
                if nome == "filip" and len(resto) > 1:
                    dentro.append(shlex.join(resto))
                for t in dentro:
                    r = bash(t, cwd, profondita + 1)
                    if r:
                        return r

            # --- posta
            if nome in ("msmtp", "sendmail", "swaks", "mutt", "mailx"):
                return ("deny", "posta", MSG_POSTA)
            if nome == "mail" and "-s" in resto:
                return ("deny", "posta", MSG_POSTA)
            if nome == "himalaya" and "send" in resto:
                return ("deny", "posta", MSG_POSTA)
            if nome == "osascript" and re.search(r"(?i)application\s+\\?\"Mail\\?\"", stadio) and re.search(r"(?i)\bsend\b", stadio):
                return ("deny", "posta", MSG_POSTA)

            # --- app delle chat
            if nome == "osascript" and CHAT_APP.search(stadio):
                return ("ask", "chat", "LEGGE chat: le app WhatsApp e Telegram non si guidano senza richiesta esplicita di Ale. Confermi?")
            if nome == "open" and "-a" in resto and CHAT_APP.search(stadio):
                return ("ask", "chat", "LEGGE chat: le app WhatsApp e Telegram non si guidano senza richiesta esplicita di Ale. Confermi?")

            # --- github: ciò che esce firmato con la mail di Ale
            if nome == "gh" and stadio in DOCUMENTO.sub("", cmd) and UNIONE.search(" ".join(resto)):   # nominarla in un testo non è farla
                return ("deny", "github", MSG_GITHUB)
            if nome == "git" and "push" in resto and "--no-verify" in resto:
                return ("ask", "github", "REGOLA github: il controllo dei dati privati prima del push non si scavalca senza Ale. Confermi?")

            # --- treg da riga di comando
            if nome == "treg" and "call" in resto:
                dopo = [t for t in resto[resto.index("call") + 1:] if not t.startswith("-")]
                if dopo and pubblica(dopo[0]):
                    return ("deny", "pubblicare", MSG_PUBBLICARE + " (" + dopo[0] + ")")

            # --- notion con curl
            if nome == "curl" and "api.notion.com" in stadio:
                scrive = re.search(r"(?i)(?:-X|--request)\s*['\"]?(PATCH|DELETE|PUT)", stadio)
                posta = re.search(r"(?i)(?:-X|--request)\s*['\"]?POST|\s(?:-d|--data|--data-raw|--json)\s", stadio)
                if scrive or (posta and not re.search(r"/(query|search)\b", stadio)):
                    return ("ask", "notion", notion_motivo(stadio))

            # --- firmati: mai come destinazione
            dest = redirezioni(stadio)
            for j, t in enumerate(resto):
                if t in ("-o", "--output", "--out", "-out") and j + 1 < len(resto):
                    dest.append(resto[j + 1])
                elif re.match(r"^(--output|--out|-o)=", t):
                    dest.append(t.split("=", 1)[1])
            if nome in ("cp", "mv", "ditto", "install", "rsync"):
                arg = [t for t in resto if not t.startswith("-")]
                if len(arg) >= 2:
                    fine = percorso(arg[-1], cwd)
                    if os.path.isdir(fine):
                        dest += [os.path.join(fine, os.path.basename(a)) for a in arg[:-1]]
                    else:
                        dest.append(arg[-1])
            for d in dest:
                if firmato_esistente(d, cwd):
                    return ("deny", "firmati", MSG_FIRMATI + " (" + os.path.basename(d) + ")")

            # --- chiavi
            if nome in COPIA:
                arg = argomenti(resto)
                sorg = [a for a in arg[:-1] if e_env(a)]
                if sorg:
                    d, o = percorso(arg[-1], cwd), percorso(sorg[0], cwd)
                    accanto = e_env(arg[-1]) and os.path.dirname(d) == os.path.dirname(o)
                    if not accanto or "/ceo-vault/" in d:
                        return ("deny", "chiavi", MSG_CHIAVI)
                continue
            if not legge_env(nome, resto):
                continue
            if nome in STAMPA or nome in FILTRA:
                if va_su_file(stadi[k:]):
                    return ("deny", "chiavi", MSG_CHIAVI)
                if catturata:
                    continue
                if nome in FILTRA and env_stadio_sicuro(nome, stadio, resto):
                    continue
                if scarico_sicuro(stadi[k + 1:]) or re.search(r">\s*/dev/null", " ".join(stadi[k:])):
                    continue
                return ("deny", "chiavi", MSG_CHIAVI)
    return None


# ================================================================ altre regole

def pubblica(endpoint):
    parti = str(endpoint).lower().split(".")
    if "draft" in parti:
        return False
    return parti[-1] in AZIONI and bool(set(parti[:-1]) & PIATTAFORME)


def notion_allowlist():
    try:
        with open(ALLOWLIST_NOTION, encoding="utf-8") as f:
            voci = json.load(f).get("_notion_scrivibili", {})
        return {k.replace("-", "").lower(): str(v) for k, v in voci.items()}
    except Exception:
        return {}


def notion_motivo(testo):
    lista = notion_allowlist()
    ids = []
    for m in UUID_RE.finditer(testo):
        x = m.group(0).replace("-", "").lower()
        if x not in ids:
            ids.append(x)
    dentro = [lista[x].split(" — ")[0][:60] for x in ids if x in lista]
    if dentro:
        dove = "bersaglio in allowlist (" + "; ".join(dentro) + ")"
    elif ids:
        dove = "bersaglio NON in allowlist"
    else:
        dove = "bersaglio non riconosciuto"
    return ("LEGGE Notion: sola lettura salvo i link in allowlist, e anche lì con l'ok di Ale. "
            "Scrittura con " + dove + ". Confermi?")


def decidi(dati):
    """Ritorna (decisione, regola, motivo) oppure None."""
    tool = dati.get("tool_name") or ""
    inp = dati.get("tool_input") or {}
    cwd = dati.get("cwd") or HOME

    if tool == "Bash":
        return bash(str(inp.get("command") or ""), cwd)

    if tool in ("Read", "Grep"):
        p = str(inp.get("file_path") or inp.get("path") or "")
        if p and ENV_NOME.search(os.path.basename(p)) and os.path.basename(p).startswith(".env"):
            return ("deny", "chiavi", MSG_CHIAVI)
        if p and CHAT_RE.search(p):
            return ("ask", "chat", "LEGGE chat: i dati di WhatsApp e Telegram non si toccano senza richiesta esplicita di Ale. Confermi?")
        return None

    if tool in ("Write", "Edit", "NotebookEdit"):
        p = str(inp.get("file_path") or inp.get("notebook_path") or "")
        if p and firmato_esistente(p, cwd):
            return ("deny", "firmati", MSG_FIRMATI + " (" + os.path.basename(p) + ")")
        return None

    if tool.startswith("mcp__"):
        server, _, nome = tool[5:].partition("__")
        if "treg" in server.lower() and nome.startswith("call"):
            eid = inp.get("endpoint_id") or ""
            if pubblica(eid):
                return ("deny", "pubblicare", MSG_PUBBLICARE + " (" + str(eid) + ")")
        if "notion" in server.lower() and NOTION_SCRIVE.search(nome) and not NOTION_LEGGE.search(nome):
            return ("ask", "notion", notion_motivo(json.dumps(inp)))
    return None


def registra(dati, decisione, regola):
    try:
        riga = {"quando": datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "regola": regola,
                "decisione": decisione, "tool": dati.get("tool_name"),
                "sessione": dati.get("session_id")}
        with open(REGISTRO, "a", encoding="utf-8") as f:
            f.write(json.dumps(riga, ensure_ascii=False) + "\n")
    except Exception:
        pass


def main():
    try:
        dati = json.load(sys.stdin)
        esito = decidi(dati)
    except Exception:
        return 0
    if not esito:
        return 0
    decisione, regola, motivo = esito
    if regola != "prova":
        registra(dati, decisione, regola)
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": decisione,
        "permissionDecisionReason": motivo,
    }}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
