#!/usr/bin/env python3
"""Quadro della posta di Ale da una data: volumi e fili aperti. Gira su Filip (notmuch).

Uso dal megamac:  filip python3 - AAAA-MM-GG < posta.py

Stampa:
  inviate per giorno e per ora, ricevute per giorno
  A: fili dove Ale ha scritto e l'ultima parola e' dell'altro (palla ad Ale?)
  B: fili dove l'ultima parola e' di Ale e nessuno risponde da 4 giorni o piu'

Le copie in Drafts non contano: nell'indice locale restano anche dopo l'invio
e fanno sembrare un doppio invio quello che non lo e' (errore del 09/11/2026).
Sola lettura.
"""
import collections
import datetime
import json
import re
import subprocess
import sys

if len(sys.argv) < 2:
    sys.exit(__doc__)
DAL = sys.argv[1]
START = datetime.datetime.strptime(DAL, "%Y-%m-%d")
ME = ("alessandro@lemonsintheroom.com", "info@lemonsintheroom.com")
NOISE = re.compile(
    r"(no-?reply|notification|mailer|newsletter|amazon|calendar-notification|substack|google|hunter|"
    r"notion|linear|billing|invoice|receipt|support@|team@|hello@|news@|info@(?!lemons))", re.I)
INV = re.compile(
    r"^(updated invitation|invitation|invito|accepted|accettato|declined|evento annullato|canceled|rifiutato)", re.I)


def nm(*a):
    return subprocess.run(("notmuch",) + a, capture_output=True, text=True).stdout


def isme(f):
    return any(m in f.lower() for m in ME)


def flat(t, out):
    for x in t:
        if isinstance(x, list):
            flat(x, out)
        elif isinstance(x, dict):
            out.append(x)


def in_drafts(m):
    fn = m.get("filename", "")
    fn = fn if isinstance(fn, list) else [fn]
    return all("/Drafts/" in f for f in fn)


threads = json.loads(nm("search", "--format=json", "--limit=3000", f"date:{DAL}.."))
sent_day = collections.Counter()
sent_hour = collections.Counter()
in_day = collections.Counter()
A = []
B = []
now = datetime.datetime.now().timestamp()
for t in threads:
    raw = json.loads(nm("show", "--format=json", "--body=false", "--entire-thread=true", "thread:" + t["thread"]))
    ms = []
    flat(raw, ms)
    ms = [m for m in ms if "headers" in m and not in_drafts(m)]
    ms.sort(key=lambda m: m["timestamp"])
    seen = set()
    for m in ms:
        k = (m["headers"].get("From", ""), m["timestamp"])
        if k in seen:
            continue
        seen.add(k)
        d = datetime.datetime.fromtimestamp(m["timestamp"])
        if d < START:
            continue
        if isme(m["headers"].get("From", "")):
            if not INV.match(m["headers"].get("Subject", "")):
                sent_day[d.date().isoformat()] += 1
                sent_hour[d.hour] += 1
        else:
            in_day[d.date().isoformat()] += 1
    if not ms:
        continue
    subj = ms[-1]["headers"].get("Subject", "")[:70]
    if INV.match(subj):
        continue
    mine = [m for m in ms if isme(m["headers"].get("From", ""))]
    last = ms[-1]
    lf = last["headers"].get("From", "")
    age = (now - last["timestamp"]) / 86400
    ld = datetime.datetime.fromtimestamp(last["timestamp"]).strftime("%m-%d")
    if mine and not isme(lf) and not NOISE.search(lf):
        A.append((age, ld, lf[:40], subj, len(ms)))
    elif mine and isme(lf) and age >= 4:
        to = last["headers"].get("To", "")[:45]
        if not NOISE.search(to) and not isme(to):
            B.append((age, ld, to, subj, len(ms)))

print("INVIATE per giorno:", dict(sorted(sent_day.items())))
print("INVIATE per ora:", dict(sorted(sent_hour.items())))
print("RICEVUTE per giorno:", dict(sorted(in_day.items())))
print("\n== A: ultima parola a loro, Ale nel filo (palla ad Ale?) ==")
for a in sorted(A):
    print(f"{a[1]} {a[0]:4.0f}g | {a[2]} | {a[3]} [{a[4]}]")
print("\n== B: ultima parola ad Ale, nessuna risposta da 4 giorni o piu' ==")
for a in sorted(B):
    print(f"{a[1]} {a[0]:4.0f}g | {a[2]} | {a[3]} [{a[4]}]")
