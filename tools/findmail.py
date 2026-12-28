#!/usr/bin/env python3
"""
findmail.py — notmuch-backed email search/read. Same CLI contract as findmail.py,
faster backend (local Xapian index vs live IMAP SEARCH over Aruba).

Usage:
  findmail.py --open <query>              # ONE-SHOT: search + read most recent match
  findmail.py <query>                     # list matches (subject/from/to/body, full-text)
  findmail.py --read <ID> --folder <F>    # read by himalaya ID (folder required, IDs are per-folder)
  findmail.py <query> --account info      # one mailbox only (personale | info | pec); without it: all of them
  findmail.py --help                      # this text (since 17/11/2026; before, "--help" was searched as a word)
  findmail.py --rubrica                   # rebuild the address book cache (mail_refresh.sh does it at every run)
  findmail.py --aggiorna "parole"        # scarica adesso (in arrivo, inviate, archiviate, tre caselle) e poi cerca (18/12/2026)

Query syntax: plain notmuch (supports from:, to:, subject:, body:, date:, and:/or:/not:,
substring/stemmed full-text — much richer than himalaya's IMAP SEARCH).

Backend: mbsync mirrors Aruba IMAP -> ~/ceo-vault/_system/MAILS/Maildir/<account>/ (read-only, Sync Pull),
notmuch indexes that folder. This script resolves notmuch's local Maildir UID (from the
filename's U=<n>) back to the far/IMAP UID via mbsync's per-folder .mbsyncstate, since
himalaya message IDs ARE the IMAP UID. Refresh: automatic before a search (29/11/2026, quick: INBOX+Sent) and in tools/giro.sh (all folders). Reading: from the local file, himalaya only as fallback.
"""
import subprocess, sys, os, re

MAILDIR = os.path.expanduser("~/ceo-vault/_system/MAILS/Maildir")  # 18/12/2026: senza il collegamento ~/Maildir
ACCOUNTS = ["personale", "info", "pec"]  # pec = lemons@pec.it (13/11/2026)

# local Maildir folder name -> himalaya/IMAP folder name
FOLDER_MAP = {
    "INBOX": "INBOX", "Archive": "INBOX.Archive", "Later": "INBOX.Later",
    "Sent": "INBOX.Sent", "Drafts": "INBOX.Drafts", "SPAM": "INBOX.SPAM",
    "Trash": "INBOX.Trash", "Templates": "INBOX.Templates",
    "Inviata": "INBOX.Inviata", "Cestino": "INBOX.Cestino", "Spam": "INBOX.Spam",  # PEC
    "MENTORS": "INBOX.MENTORS", "Notes": "INBOX.Notes", "CANDIDATURE": "INBOX.CANDIDATURE",
}

_uidmap_cache = {}

def _load_uidmap(account, local_folder):
    key = (account, local_folder)
    if key in _uidmap_cache:
        return _uidmap_cache[key]
    state_path = os.path.join(MAILDIR, account, local_folder, ".mbsyncstate")
    m = {}
    try:
        with open(state_path) as f:
            started = False
            for line in f:
                line = line.strip()
                if not line:
                    started = True
                    continue
                if started:
                    parts = line.split()
                    if len(parts) >= 2:
                        m[parts[1]] = parts[0]  # near_uid -> far_uid (== himalaya ID)
    except FileNotFoundError:
        pass
    _uidmap_cache[key] = m
    return m

def _resolve_himalaya_id(filepath):
    # filepath like .../<account>/<LocalFolder>/{cur,new}/...,U=<near_uid>:2,...
    m = re.search(r",U=(\d+):", filepath)
    if not m:
        return None, None, None
    near_uid = m.group(1)
    parts = filepath.split(os.sep)
    try:
        idx = parts.index("Maildir")
        account = parts[idx + 1]
        local_folder = parts[idx + 2]
    except (ValueError, IndexError):
        return None, None, None
    himalaya_folder = FOLDER_MAP.get(local_folder, local_folder)
    uidmap = _load_uidmap(account, local_folder)
    far_uid = uidmap.get(near_uid)
    return account, himalaya_folder, far_uid

def notmuch_search(query, account_filter=None, limit=200):
    q = query
    if account_filter:
        q = f"path:{account_filter}/** and ({query})"
    r = subprocess.run(
        ["notmuch", "search", "--format=json", "--sort=newest-first",
         f"--limit={limit}", "--output=summary", q],
        capture_output=True, text=True
    )
    if r.returncode != 0:
        return [], r.stderr
    import json
    try:
        threads = json.loads(r.stdout)
    except json.JSONDecodeError:
        return [], "bad json from notmuch"
    return threads, None

def files_for_thread(thread_id, account_filter=None):
    q = f"thread:{thread_id}"
    if account_filter:
        q = f"path:{account_filter}/** and ({q})"
    r = subprocess.run(
        ["notmuch", "search", "--output=files", "--sort=newest-first", q],
        capture_output=True, text=True
    )
    if r.returncode != 0:
        return []
    files = [l for l in r.stdout.splitlines() if l.strip()]
    if account_filter:
        # 30/11/2026: una mail arrivata a due caselle e' un solo messaggio notmuch con due file;
        # --output=files li da' tutti e due. Si tengono solo quelli della casella chiesta, altrimenti
        # l'ID (della casella sbagliata) finiva su una riga "--account info" (ISPRO 30/11).
        files = [f for f in files if f"{os.sep}{account_filter}{os.sep}" in f]
    return files


# ---------- RICERCA INTELLIGENTE (19/10/2026) ----------
import unicodedata, difflib, json as _json
OPS = re.compile(r'(\b(from|to|cc|subject|body|date|thread|tag|folder|path|id|attachment|mimetype):|\b(and|or|not)\b|[()"])', re.I)
STOP = {"di","da","del","della","dei","e","la","il","lo","le","un","una","con","per","che","mail","email","posta","a","in","su","the","of","and","mi","ha","mandato","scritto","cerca","trova","quella","quello"}
_addr_cache = None
# 17/11/2026: rubrica su disco. Prima ogni ricerca la ricostruiva con due `notmuch address` (12 secondi su 13).
_RUBRICA_FILE = os.path.expanduser("~/.cache/findmail_rubrica.json")
_RUBRICA_FORZA = bool(os.environ.get("FINDMAIL_NO_CACHE"))  # FINDMAIL_NO_CACHE=1: ignora la copia su disco

def _norm(x):
    return unicodedata.normalize("NFKD", x).encode("ascii", "ignore").decode().lower()

def _addresses():
    """Rubrica locale: tutti gli indirizzi visti (mittenti e destinatari/cc) con nome e conteggio."""
    global _addr_cache
    if _addr_cache is not None:
        return _addr_cache
    # La copia su disco la rifa mail_refresh.sh a ogni giro (--rubrica); qui si rifa solo se manca o ha piu' di 45 minuti.
    if not _RUBRICA_FORZA:
        try:
            import time as _time
            if _time.time() - os.path.getmtime(_RUBRICA_FILE) < 45 * 60:
                with open(_RUBRICA_FILE, encoding="utf-8") as fh:
                    _addr_cache = _json.load(fh)
                return _addr_cache
        except Exception:
            pass
    book = {}
    for kind in ("sender", "recipients"):
        r = subprocess.run(["notmuch", "address", f"--output={kind}", "--output=count",
                            "--deduplicate=address", "*"], capture_output=True, text=True)
        for line in r.stdout.splitlines():
            m = re.match(r"\s*(\d+)\s+(.*)", line)
            if not m:
                continue
            cnt, rest = int(m.group(1)), m.group(2)
            em = re.search(r"<([^>]+)>", rest)
            email = (em.group(1) if em else rest).strip().lower()
            name = _norm(rest.replace(em.group(0), "") if em else "").strip(' "')
            if "@" not in email:
                continue
            e = book.setdefault(email, {"name": name, "n": 0})
            e["n"] += cnt
            if len(name) > len(e["name"]):
                e["name"] = name
    _addr_cache = book
    if book:
        try:
            os.makedirs(os.path.dirname(_RUBRICA_FILE), exist_ok=True)
            tmp = _RUBRICA_FILE + ".tmp"
            with open(tmp, "w", encoding="utf-8") as fh:
                _json.dump(book, fh)
            os.replace(tmp, _RUBRICA_FILE)
        except Exception:
            pass
    return book

def _match_addresses(term, limit=12):
    """Indirizzi che 'somigliano' al termine: sottostringa in nome/email/dominio, o quasi (refusi)."""
    t = _norm(term)
    hits = []
    for email, d in _addresses().items():
        hay = _norm(email) + " " + d["name"]
        words = re.findall(r"[a-z0-9]{3,}", hay)
        score = 0
        if t in hay:
            score = 3
        elif len(t) >= 4 and any(difflib.SequenceMatcher(None, t, w).ratio() >= 0.8 for w in words):
            score = 2
        elif len(t) >= 5 and any(w.startswith(t[:5]) or t.startswith(w[:5]) for w in words if len(w) >= 5):
            score = 1
        if score:
            hits.append((score, d["n"], email))
    hits.sort(reverse=True)
    return [h[2] for h in hits[:limit]]

def _term_clause(term, addrs):
    t = term.replace('"', "")
    parts = [f'{t}*' if len(t) >= 4 else t]
    for a in addrs:
        parts.append(f'from:{a}')
        parts.append(f'to:{a}')
    return "(" + " or ".join(parts) + ")"

def _date_filter(words):
    from datetime import date, timedelta
    today = date.today()
    j = " ".join(words)
    if "oggi" in words:
        return f"date:{today.isoformat()}..", [w for w in words if w != "oggi"]
    if "ieri" in words:
        return f"date:{(today - timedelta(days=1)).isoformat()}..", [w for w in words if w != "ieri"]
    if "settimana" in words:
        return f"date:{(today - timedelta(days=7)).isoformat()}..", [w for w in words if w not in ("settimana", "ultima", "scorsa")]
    return None, words

def smart_threads(query, account):
    """Ritorna (threads, spiegazione). Scala: tutti i termini -> quasi tutti -> anche solo uno, con indirizzi simili e refusi."""
    words = [w for w in re.findall(r"[\w.@+-]+", _norm(query)) if w not in STOP]
    dfilter, words = _date_filter(words)
    if not words:
        threads, err = notmuch_search(dfilter or "*", account_filter=account)
        return threads, "solo filtro data"
    info, clauses = [], []
    for w in words:
        addrs = _match_addresses(w) if "@" not in w else [w]
        if addrs:
            info.append(f"{w} -> {', '.join(addrs[:3])}{'...' if len(addrs) > 3 else ''}")
        clauses.append(_term_clause(w, addrs))
    extra = f" and {dfilter}" if dfilter else ""
    # 1) tutti i termini
    threads, _ = notmuch_search(" and ".join(clauses) + extra, account_filter=account)
    if threads:
        return threads, "tutti i termini | " + " ; ".join(info)
    # 2) il maggior numero di termini possibile (punteggio per thread)
    score, seen = {}, {}
    for c in clauses:
        ts, _ = notmuch_search(c + extra, account_filter=account, limit=100)
        for t in ts:
            score[t["thread"]] = score.get(t["thread"], 0) + 1
            seen[t["thread"]] = t
    ranked = sorted(seen.values(), key=lambda t: (-score[t["thread"]], -t.get("timestamp", 0)))
    top = score[ranked[0]["thread"]] if ranked else 0
    return ranked[:40], f"corrispondenza parziale ({top}/{len(clauses)} termini) | " + " ; ".join(info)

def _bozza_tolta(path):
    """L'archivio locale tiene anche ciò che dal server è sparito (mbsync: Expunge None, segno T sul file).
    Una bozza così è stata inviata o cancellata: non aspetta più nessuno (23/12: Microcredito data per pronta)."""
    if not path or os.path.basename(os.path.dirname(os.path.dirname(path))) not in ("Drafts", "Bozze"):
        return False
    return "T" in os.path.basename(path).rpartition(":2,")[2]

TOLTA = "BOZZA NON PIÙ SUL SERVER: inviata o cancellata"

def _righe(threads, account):
    rows = []
    for t in threads:
        files = files_for_thread(t["thread"], account_filter=account)
        if not files:
            continue
        _acc, folder, hid = _resolve_himalaya_id(files[0])
        if not hid:
            continue
        n = f"[{t.get('matched', '?')}/{t.get('total', '?')}]"
        rows.append((folder or "?", hid, n, t.get("authors", "")[:40], t.get("subject", "")[:50],
                     t.get("date_relative", "") + (f"; {TOLTA}" if _bozza_tolta(files[0]) else "")))
    return rows

def _persona(query):
    """L'unico indirizzo che corrisponde a tutte le parole ("Claudio Iacono" -> claudioiacono@...), se c'è."""
    if OPS.search(query):
        return None
    words = [w for w in re.findall(r"[\w.@+-]+", _norm(query)) if w not in STOP]
    if not words:
        return None
    insiemi = []
    for w in words:
        a = [w] if "@" in w else _match_addresses(w)
        if not a:
            return None
        insiemi.append(set(a))
    comuni = set.intersection(*insiemi)
    return comuni.pop() if len(comuni) == 1 else None

def _ultima_da(addr, account):
    """(data, oggetto, cartella, id) dell'ultima mail SCRITTA da addr in quella casella, o None."""
    q = f"path:{account}/** and from:{addr}"
    r = subprocess.run(["notmuch", "search", "--output=files", "--sort=newest-first", "--limit=1", q],
                       capture_output=True, text=True)
    f = r.stdout.strip().splitlines()
    if not f:
        return None
    _acc, folder, hid = _resolve_himalaya_id(f[0])
    r = subprocess.run(["notmuch", "search", "--output=messages", "--sort=newest-first", "--limit=1", q],
                       capture_output=True, text=True)
    mid = r.stdout.strip()
    data, ogg = "?", "?"
    try:
        d = _json.loads(subprocess.run(["notmuch", "show", "--format=json", "--body=false", "--entire-thread=false", mid],
                                       capture_output=True, text=True).stdout)
        def _trova(x):  # con --entire-thread=false i messaggi non trovati sono null annidati
            if isinstance(x, dict) and "headers" in x:
                return x["headers"]
            for y in (x if isinstance(x, list) else []):
                h = _trova(y)
                if h:
                    return h
            return None
        h = _trova(d) or {}
        data, ogg = h.get("Date", "?")[:16], h.get("Subject", "?")[:60]
    except Exception:  # noqa: BLE001
        pass
    return data, ogg, folder or "?", hid or "?"

def search(query, account=None):
    """Senza --account cerca in tutte e due le caselle (28/10/2026: info@ veniva saltata).
    MSG = messaggi del thread che corrispondono / totale; AUTORI = tutti, non solo l'ultimo."""
    risultati = []  # (casella, righe, spiegazione, parziale)
    for acc in ([account] if account else ACCOUNTS):
        why = None
        if OPS.search(query):
            threads, err = notmuch_search(query, account_filter=acc)
        else:
            threads, why = smart_threads(query, acc); err = None
        if err:
            print(f"ERROR ({acc}): {err}")
            continue
        rows = _righe(threads, acc)
        if rows:
            risultati.append((acc, rows, why, bool(why and why.startswith("corrispondenza parziale"))))
    # se una casella ha tutti i termini, i risultati parziali dell'altra sono rumore
    if any(not parz for _a, _r, _w, parz in risultati):
        risultati = [x for x in risultati if not x[3]]
    if not risultati:
        print(f"No match for '{query}' (caselle: {account or ', '.join(ACCOUNTS)})")
        return
    print(f"{'FOLDER':<16} {'ID':<6} {'MSG':<7} {'AUTORI DEL THREAD':<40} SUBJECT  (DATE)")
    print("# to read: findmail.py --read <ID> --folder <FOLDER> [--account info]  (ID per cartella; MSG = corrispondenti/totale nel thread)")
    persona = _persona(query)
    for acc, rows, why, parz in risultati:
        print(f"# casella {acc}" + (f" | ricerca intelligente: {why}" if why else ""))
        if persona:
            u = _ultima_da(persona, acc)
            extra_acc = f" --account {acc}" if acc != "personale" else ""
            print(f"# ultima mail SCRITTA da {persona}: " + (f"{u[0]} · {u[1]} → --read {u[3]} --folder {u[2]}{extra_acc}" if u
                  else "nessuna in questa casella (compare solo come destinatario)"))
        if parz:
            print("# ATTENZIONE: nessun thread con tutti i termini, risultati probabilmente non pertinenti")
        flag = f"  [--account {acc}]" if acc != "personale" else ""
        for folder, hid, n, frm, subj, date in rows:
            print(f"{folder:<16} {hid:<6} {n:<7} {frm:<40} {subj}  ({date}){flag}")

# 29/11/2026: lettura dal file locale (Maildir di mbsync) invece che da Aruba: ~0,1 s invece di 0,8-1,7 s,
# e la mail non viene segnata come letta in Spark. Se il file non c'e' (arrivata dopo l'ultimo scarico) -> himalaya.
def _cartella_locale(folder):
    inv = {v: k for k, v in FOLDER_MAP.items()}
    return inv.get(folder) or (folder[6:] if folder.startswith("INBOX.") else folder)

def _file_locale(account, folder, hid):
    loc = _cartella_locale(folder)
    near = None
    try:
        with open(os.path.join(MAILDIR, account, loc, ".mbsyncstate")) as f:
            started = False
            for line in f:
                line = line.strip()
                if not line:
                    started = True; continue
                if started:
                    p = line.split()
                    if len(p) >= 2 and p[0] == str(hid):
                        near = p[1]; break
    except FileNotFoundError:
        return None
    if not near or near == "0":
        return None
    pat = re.compile(rf",U={near}(?::|$)")
    for sub in ("cur", "new"):
        d = os.path.join(MAILDIR, account, loc, sub)
        try:
            for n in os.listdir(d):
                if pat.search(n):
                    return os.path.join(d, n)
        except FileNotFoundError:
            pass
    return None

def _testo_da_html(h):
    import html as _html
    h = re.sub(r"(?is)<(script|style|head)[^>]*>.*?</\1>", "", h)
    h = re.sub(r"(?i)<br\s*/?>|</p>|</div>|</tr>|</li>|</h\d>", "\n", h)
    h = re.sub(r"<[^>]+>", "", h)
    h = _html.unescape(h)
    h = re.sub(r"[ \t\xa0]+", " ", h)
    return re.sub(r"\n\s*\n\s*\n+", "\n\n", h).strip()

def leggi_locale(account, folder, hid, headers=("From", "To", "Cc", "Subject")):
    """Testo nel formato di `himalaya message read`: intestazioni, riga vuota, corpo. None se non c'e' in locale."""
    path = _file_locale(account, folder, hid)
    if not path:
        return None
    import email
    from email import policy
    try:
        with open(path, "rb") as f:
            msg = email.message_from_binary_file(f, policy=policy.default)
        righe = []
        for h in headers:
            v = msg.get(h)
            if v is not None and str(v).strip():
                righe.append(f"{h}: {' '.join(str(v).split())}")
        corpo = ""
        parte = msg.get_body(preferencelist=("plain", "html"))
        if parte is not None:
            corpo = parte.get_content()
            if parte.get_content_type() == "text/html":
                corpo = _testo_da_html(corpo)
        allegati = [a.get_filename() for a in msg.iter_attachments() if a.get_filename()]
        if allegati:
            corpo = corpo.rstrip() + "\n\n[allegati: " + ", ".join(allegati) + "]"
        corpo = "\n".join(l.rstrip() for l in corpo.replace("\r\n", "\n").split("\n"))
        corpo = re.sub(r"\n{3,}", "\n\n", corpo).strip()
        return "\n".join(righe) + "\n\n" + corpo + "\n"
    except Exception:
        return None

def read(hid, account, folder):
    t = leggi_locale(account, folder, hid)
    if t is not None:
        if _bozza_tolta(_file_locale(account, folder, hid)):
            print(f"# {TOLTA}\n")
        print(t); return
    r = subprocess.run(
        ["himalaya", "-c", os.path.expanduser("~/.config/himalaya/config.toml"),
         "message", "read", "--account", account, "--folder", folder, hid],
        capture_output=True, text=True
    )
    print(r.stdout or r.stderr)

def open_top(query, account=None):
    if account is None:
        return any(open_top(query, acc) for acc in ACCOUNTS)
    if OPS.search(query):
        threads, err = notmuch_search(query, account_filter=account, limit=20)
    else:
        threads, _why = smart_threads(query, account); threads = threads[:20]; err = None
    if err:
        print(f"ERROR: {err}")
        return False
    if not threads:
        return False
    for t in threads:
        files = files_for_thread(t["thread"], account_filter=account)
        if not files:
            continue
        acc, folder, hid = _resolve_himalaya_id(files[0])
        if not hid:
            continue
        extra = f" ({len(threads)} thread matches, most recent shown)" if len(threads) > 1 else ""
        print(f"# REPLY WITH: draft_reply.py {hid} '<body>'"
              + (f" --folder {folder}" if folder != "INBOX" else "")
              + (f" --account {account}" if account != "personale" else "")
              + f"  [{folder}:{hid}]{extra}\n")
        read(hid, account, folder)
        return True
    return False

# 29/11/2026: la posta vive anche sul megamac (Tailscale spento nel quotidiano). Prima di cercare,
# se l'ultimo scarico ha piu' di 5 minuti, si scarica il nuovo (mail_refresh.sh, incrementale).
# Senza rete si cerca su quello che c'e' e lo si dice.
_STATO_REFRESH = os.path.expanduser("~/.cache/findmail_ultimo_scarico_ok")  # toccato da ogni scarico riuscito di mail_refresh.sh (dal 18/12)

def _scarica_un_job():
    """Su questa macchina c'è un job che scarica la posta ogni 10 minuti (Hermes, `mail-refresh`)? Conta l'ultima corsa, non che il job esista:
    se è in pausa o Hermes è spento, la posta la scarica chi cerca. Vale su ogni macchina, senza nomi (22/12/2026)."""
    import datetime, json
    try:
        with open(os.path.expanduser("~/.hermes/cron/jobs.json")) as f:
            for j in json.load(f)["jobs"]:
                if j.get("name") == "mail-refresh" and j.get("last_run_at"):
                    t = datetime.datetime.fromisoformat(j["last_run_at"])
                    return (datetime.datetime.now(t.tzinfo) - t).total_seconds() < 900
    except (OSError, ValueError, KeyError, TypeError):
        pass
    return False

def _aggiorna_se_vecchia(max_eta=300):
    import time
    try:
        eta = time.time() - os.path.getmtime(_STATO_REFRESH)
    except OSError:
        eta = 10**9
    if eta < max_eta:
        return
    lock = os.path.expanduser("~/.cache/findmail_refresh.lock")
    try:
        os.makedirs(os.path.dirname(lock), exist_ok=True)
        os.mkdir(lock)
    except FileExistsError:
        if time.time() - os.path.getmtime(lock) < 300:
            return  # un altro scarico e' in corso
        os.rmdir(lock); os.mkdir(lock)
    try:
        env = dict(os.environ, MAIL_PASSATE="1", MAIL_SENZA_RUBRICA="1", MAIL_RAPIDO="1")
        r = subprocess.run(["bash", os.path.join(os.path.dirname(os.path.abspath(__file__)), "mail_refresh.sh")],
                           env=env, capture_output=True, timeout=60)
        ok = r.returncode == 0
    except subprocess.TimeoutExpired:
        ok = False
    finally:
        os.rmdir(lock)
    if ok:
        with open(_STATO_REFRESH, "w") as f:
            f.write(time.strftime("%Y-%m-%dT%H:%M:%S"))
    else:
        try:
            quando = time.strftime("%d/%m %H:%M", time.localtime(os.path.getmtime(_STATO_REFRESH)))
        except OSError:
            quando = "mai"
        print(f"# ATTENZIONE: posta non aggiornata (rete o Aruba?), ultimo scarico riuscito: {quando}")

def main():
    global _RUBRICA_FORZA
    args = sys.argv[1:]
    if "--help" in args or "-h" in args:  # 17/11/2026: prima "--help" veniva cercato come parola nella posta (16 s a vuoto, 73 volte in un mese)
        print(__doc__); return
    if "--rubrica" in args:
        _RUBRICA_FORZA = True
        print(f"rubrica: {len(_addresses())} indirizzi"); return
    account = None  # 28/10/2026: senza --account si cerca in tutte e due le caselle
    folder = "INBOX"
    if "--account" in args:
        i = args.index("--account"); account = args[i+1]; del args[i:i+2]
    if "--folder" in args:
        i = args.index("--folder"); folder = args[i+1]; del args[i:i+2]
    forza = "--aggiorna" in args
    if forza:
        args.remove("--aggiorna")
    # 18/12/2026, Ale: un solo scaricatore. Dove gira il job mail-refresh (ogni 10 minuti) si legge dal locale e si scarica solo con
    # --aggiorna (Ale chiede in chat di una mail appena arrivata o appena mandata). Dove il job non gira si scarica quando si cerca,
    # se l'ultimo scarico ha più di 5 minuti.
    if forza:
        _aggiorna_se_vecchia(max_eta=0)
    elif "--read" not in args and args:
        _aggiorna_se_vecchia(max_eta=900 if _scarica_un_job() else 300)
    if "--open" in args:
        i = args.index("--open"); del args[i:i+1]
        if not open_top(" ".join(args), account):
            print(f"No match for '{' '.join(args)}' (caselle: {account or ', '.join(ACCOUNTS)})")
        return
    if "--read" in args:
        i = args.index("--read"); hid = args[i+1]
        read(hid, account or "personale", folder); return
    if not args:
        print(__doc__); return
    search(" ".join(args), account)

if __name__ == "__main__":
    main()
