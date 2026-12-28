#!/usr/bin/python3
"""sessioni_log.py — registro automatico delle sessioni di Claude Code nel vault | Created: 2026-11-18 | Owner: Alessandro Napoli

Perche': il 7% delle sessioni apre con "avevamo fatto X, dove sta?" (audit del 17/11/2026). Questo script scrive,
senza nessun modello, una riga per sessione: quando, prima richiesta, quanti messaggi, file scritti, id per riprenderla.

Legge  ~/.claude/projects/*/*.jsonl  (i transcript di Claude Code di questa macchina)
Scrive ~/ceo-vault/_system/SESSIONI/AAAA-MM_<macchina>.md  (un file al mese, la sessione piu' recente in testa)

Si cerca:   grep -i parola ~/ceo-vault/_system/SESSIONI/*.md      (oppure `fmem cerca parola`)
Si riprende: claude --resume <id>

Lo lancia l'aggancio SessionStart di Claude Code (~/.claude/settings.json). Rilegge solo i transcript cambiati
(cache in ~/.cache/sessioni_log.json) e riscrive un file del mese solo se il contenuto cambia, cosi' Syncthing
non porta in giro versioni inutili. Uso a mano: sessioni_log.py [--tutto] [--stampa]
  --tutto   ignora la cache e rilegge ogni transcript
  --stampa  dice cosa ha fatto (di norma e' muto)
"""
import glob
import json
import os
import re
import socket
import subprocess
import sys
from datetime import datetime, timezone

try:
    from zoneinfo import ZoneInfo
    ROMA = ZoneInfo("Europe/Rome")
except Exception:  # python senza zoneinfo: ora locale della macchina
    ROMA = None

HOME = os.path.expanduser("~")
PROGETTI = os.path.join(HOME, ".claude", "projects")
USCITA = os.path.join(HOME, "ceo-vault", "_system", "SESSIONI")
CACHE = os.path.join(HOME, ".cache", "sessioni_log.json")
VAULT = os.path.join(HOME, "ceo-vault") + os.sep
MESI = ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio", "agosto", "settembre",
        "ottobre", "novembre", "dicembre"]
SALTA_INIZIO = ("<local-command", "<system-reminder", "Caveat:", "<command-", "<task-notification",
                "<teammate-message", "[Request interrupted", "<cross-session-message", "<bash-")
SALTA_PERCORSI = ("/private/tmp/", "/tmp/", "/.claude/", "/scratchpad/", "/var/folders/")


def macchina():
    h = socket.gethostname().split(".")[0].lower()
    if "mega" in h:
        return "megamac"
    if os.path.isdir(os.path.join(HOME, ".hermes", "cron")) or HOME.endswith("/ale"):
        return "filip"
    return re.sub(r"[^a-z0-9]+", "-", h) or "mac"


def testo_di(c):
    if isinstance(c, str):
        return c
    if isinstance(c, list):
        if any(isinstance(x, dict) and x.get("type") == "tool_result" for x in c):
            return ""
        return "\n".join(x.get("text", "") for x in c if isinstance(x, dict) and x.get("type") == "text")
    return ""


def pulisci(t, n=140):
    # Se la richiesta e' quasi tutta testo incollato, il titolo e' l'inizio di quel testo (altrimenti non si ritrova).
    dentro = re.search(r"<pasted_content[^>]*>(.*?)(?:</pasted_content[^>]*>|\Z)", t, flags=re.S)
    fuori = re.sub(r"<pasted_content[^>]*>.*?</pasted_content[^>]*>", " ", t, flags=re.S)
    fuori = re.sub(r"<pasted_content[^>]*>.*", " ", fuori, flags=re.S)
    if dentro and len(re.sub(r"\s+", "", fuori)) < 12:
        t = fuori + " [incollato] " + dentro.group(1)
    elif dentro:
        t = fuori + " [testo incollato]"
    t = re.sub(r"\[Image #\d+\]", "[immagine]", t)
    t = re.sub(r"<[^>]{1,60}>", " ", t)
    t = t.replace("|", "/").replace("`", "'")
    t = re.sub(r"\s+", " ", t).strip()
    return t if len(t) <= n else t[: n - 1].rstrip() + "…"


def corto(p):
    if p.startswith(VAULT):
        return p[len(VAULT):]
    if p.startswith(HOME + os.sep):
        return "~/" + p[len(HOME) + 1:]
    return p


def quando(ts):
    try:
        d = datetime.fromisoformat(ts.replace("Z", "+00:00"))
    except Exception:
        return None
    return d.astimezone(ROMA) if ROMA else d.astimezone()


def leggi(path):
    """Una riga per sessione, oppure None se non e' una sessione di Ale (solo strumenti, sottoagenti)."""
    titolo = None
    inizio = fine = None
    n = 0
    scritti = []
    try:
        fh = open(path, encoding="utf-8", errors="replace")
    except OSError:
        return None
    with fh:
        for riga in fh:
            if '"user"' not in riga and '"Write"' not in riga and '"Edit"' not in riga:
                continue
            try:
                o = json.loads(riga)
            except Exception:
                continue
            if o.get("isSidechain"):
                continue
            tipo = o.get("type")
            msg = o.get("message") or {}
            if tipo == "user" and not o.get("isMeta"):
                tx = testo_di(msg.get("content")).strip()
                if not tx or tx.startswith(SALTA_INIZIO):
                    continue
                d = quando(o.get("timestamp") or "")
                if d:
                    inizio = inizio or d
                    fine = d
                n += 1
                if titolo is None:
                    t = pulisci(tx)
                    if t:
                        titolo = t
            elif tipo == "assistant":
                c = msg.get("content")
                if not isinstance(c, list):
                    continue
                for x in c:
                    if isinstance(x, dict) and x.get("type") == "tool_use" and x.get("name") in ("Write", "Edit"):
                        p = str((x.get("input") or {}).get("file_path", ""))
                        if p and not any(s in p for s in SALTA_PERCORSI) and p not in scritti:
                            scritti.append(p)
    if not n or not titolo or not inizio:
        return None
    return {"id": os.path.basename(path)[:-6], "inizio": inizio.strftime("%Y-%m-%d %H:%M"),
            "minuti": int((fine - inizio).total_seconds() // 60) if fine else 0, "msg": n, "titolo": titolo,
            "scritti": [corto(p) for p in scritti]}


def riga_md(r):
    d = datetime.strptime(r["inizio"], "%Y-%m-%d %H:%M")
    f = r["scritti"]
    if f:
        mostra = ", ".join("`%s`" % x for x in f[:4]) + (" (+%d)" % (len(f) - 4) if len(f) > 4 else "")
    else:
        mostra = ""
    return "| %s | %s | %d | %s | %s |" % (d.strftime("%d/%m %H:%M"), r["titolo"], r["msg"], mostra, r["id"])


def main():
    tutto = "--tutto" in sys.argv
    stampa = "--stampa" in sys.argv
    try:
        cache = {} if tutto else json.load(open(CACHE, encoding="utf-8"))
    except Exception:
        cache = {}
    nuova = {}
    letti = 0
    for path in glob.glob(os.path.join(PROGETTI, "*", "*.jsonl")):
        try:
            st = os.stat(path)
        except OSError:
            continue
        chiave = [int(st.st_mtime), st.st_size]
        vecchia = cache.get(path)
        if vecchia and vecchia.get("k") == chiave:
            nuova[path] = vecchia
            continue
        letti += 1
        nuova[path] = {"k": chiave, "r": leggi(path)}
    mesi = {}
    for v in nuova.values():
        r = v.get("r")
        if r:
            mesi.setdefault(r["inizio"][:7], []).append(r)
    os.makedirs(USCITA, exist_ok=True)
    mac = macchina()
    scritti = 0
    for mese, righe in mesi.items():
        righe.sort(key=lambda r: r["inizio"], reverse=True)
        anno, m = mese.split("-")
        testa = ("# Sessioni di Claude Code, %s %s (%s) | Created: %s-01 | Owner: Alessandro Napoli\n\n"
                 "> Generato da `_system/tools/sessioni_log.py` a ogni avvio di sessione: non si modifica a mano e non si legge intero. "
                 "Si cerca con `grep -i parola ~/ceo-vault/_system/SESSIONI/*.md`. Per riprendere una sessione: `claude --resume <id>`. "
                 "La più recente è in testa.\n\n"
                 "| Quando | Prima richiesta | Msg | File scritti | Sessione |\n|---|---|---|---|---|\n") % (MESI[int(m) - 1], anno, mac, mese)
        corpo = testa + "\n".join(riga_md(r) for r in righe) + "\n"
        dest = os.path.join(USCITA, "%s_%s.md" % (mese, mac))
        try:
            if open(dest, encoding="utf-8").read() == corpo:
                continue
        except OSError:
            pass
        tmp = dest + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            f.write(corpo)
        os.replace(tmp, dest)
        scritti += 1
    try:
        os.makedirs(os.path.dirname(CACHE), exist_ok=True)
        tmp = CACHE + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(nuova, f)
        os.replace(tmp, CACHE)
    except OSError:
        pass
    sistema = os.path.join(HOME, ".local", "bin", "sistema")      # 22/12/2026: la storia dei file di sistema non dipende dalla memoria di nessuno
    if os.path.exists(sistema):
        subprocess.Popen([sistema, "auto"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL, start_new_session=True)
    if stampa:
        tot = sum(len(v) for v in mesi.values())
        print("transcript letti: %d | sessioni nel registro: %d | file del mese riscritti: %d" % (letti, tot, scritti))


if __name__ == "__main__":
    main()
