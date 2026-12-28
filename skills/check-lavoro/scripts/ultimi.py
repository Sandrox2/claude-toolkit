#!/usr/bin/env python3
"""Ultimo messaggio di ogni filo che interessa, con chi ha scritto e un estratto. Gira su Filip.

Uso dal megamac:
  filip python3 - AAAA-MM-GG 'from:nome@example.com' 'to:nome@example.org' 'subject:CertHub' < ultimi.py

Ogni argomento dopo la data e' una ricerca notmuch (from:, to:, subject:).
Serve a verificare un filo prima di dire "fermo": mostra gli ultimi 5 autori e il testo dell'ultimo.
Le copie in Drafts sono escluse. Sola lettura.
"""
import datetime
import json
import re
import subprocess
import sys

if len(sys.argv) < 3:
    sys.exit(__doc__)
DAL = sys.argv[1]
QUERIES = sys.argv[2:]
CUT = re.compile(r"(On .{5,80} wrote:|Il giorno .{5,80} ha scritto|Da: |From: |Von: |-----Original)")


def nm(*a):
    return subprocess.run(("notmuch",) + a, capture_output=True, text=True).stdout


def text(p):
    c = p.get("content")
    if isinstance(c, str) and p.get("content-type", "").startswith("text/plain"):
        return c
    if isinstance(c, list):
        for x in c:
            t = text(x)
            if t:
                return t
    return ""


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


for q in QUERIES:
    raw = json.loads(nm("show", "--format=json", "--entire-thread=false", f"{q} date:{DAL}.."))
    ms = []
    flat(raw, ms)
    ms = [m for m in ms if "headers" in m and m.get("match") and not in_drafts(m)]
    ms.sort(key=lambda m: m["timestamp"])
    if not ms:
        print("##", q, "-> niente\n")
        continue
    m = ms[-1]
    body = ""
    for p in m.get("body", []):
        body = body or text(p)
    body = CUT.split(re.sub(r"\s+", " ", body))[0][:700]
    when = datetime.datetime.fromtimestamp(m["timestamp"]).strftime("%m-%d %H:%M")
    print("##", q, "| n", len(ms), "|", when, "|", m["headers"].get("Subject", "")[:60])
    print("   ultimi:", [(datetime.datetime.fromtimestamp(x["timestamp"]).strftime("%m-%d"),
                          x["headers"].get("From", "")[:25]) for x in ms[-5:]])
    print("  ", body, "\n")
