#!/usr/bin/env python3
"""Statistiche delle sessioni Claude Code di Ale (megamac).

Uso:  python3 sessioni.py AAAA-MM-GG [sum|list]
  sum   messaggi per ora, per giorno (prima e ultima ora, ore attive), totali
  list  una riga per sessione: inizio, durata, numero messaggi, primo messaggio

Conta solo i messaggi scritti da Ale (niente tool, comandi, promemoria di sistema).
Il primo messaggio di una sessione serve a stimare il tema: e' una stima, non una misura.
"""
import collections
import datetime
import glob
import json
import os
import sys
from zoneinfo import ZoneInfo

if len(sys.argv) < 2:
    sys.exit(__doc__)
tz = ZoneInfo("Europe/Rome")
y, m, d = (int(x) for x in sys.argv[1].split("-"))
cut = datetime.datetime(y, m, d, tzinfo=tz)
mode = sys.argv[2] if len(sys.argv) > 2 else "sum"
D = os.path.expanduser("~/.claude/projects/-Users-alessandro")
SKIP = ("<local-command", "<command-name>", "<system-reminder>", "<task-notification")

hours = collections.Counter()
days = collections.Counter()
dayhours = collections.defaultdict(set)
rows = []
for f in glob.glob(D + "/*.jsonl"):
    if os.path.getmtime(f) < cut.timestamp():
        continue
    first = None
    n = 0
    t0 = t1 = None
    for line in open(f, errors="ignore"):
        try:
            o = json.loads(line)
        except ValueError:
            continue
        if o.get("type") != "user" or o.get("isSidechain") or o.get("isMeta"):
            continue
        c = o.get("message", {}).get("content")
        if isinstance(c, list):
            if any(isinstance(x, dict) and x.get("type") == "tool_result" for x in c):
                continue
            c = " ".join(x.get("text", "") for x in c if isinstance(x, dict) and x.get("type") == "text")
        if not isinstance(c, str) or not c.strip():
            continue
        if c.startswith(SKIP) or "Caveat:" in c[:40]:
            continue
        ts = o.get("timestamp")
        if not ts:
            continue
        t = datetime.datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone(tz)
        if t < cut:
            continue
        n += 1
        day = t.date().isoformat()
        hours[t.hour] += 1
        days[day] += 1
        dayhours[day].add(t.hour)
        if first is None:
            first = c.strip().replace("\n", " ")[:140]
            t0 = t
        t1 = t
    if first:
        rows.append((t0, t1, n, first))
rows.sort()

if mode == "sum":
    tot = sum(days.values())
    print("msg per ora:", " ".join(f"{h:02d}:{hours[h]}" for h in range(24)))
    for day in sorted(days):
        hs = sorted(dayhours[day])
        wd = datetime.date.fromisoformat(day).strftime("%a")
        print(day, wd, "msg", days[day], "prima", hs[0], "ultima", hs[-1], "ore attive", len(hs))
    sera = sum(hours[h] for h in range(20, 24))
    notte = sum(hours[h] for h in range(0, 6))
    print("sessioni", len(rows), "| msg tot", tot, "| giorni attivi", len(days),
          "| dalle 20 in poi", sera, "| dopo mezzanotte", notte)
else:
    for t0, t1, n, first in rows:
        print(t0.strftime("%m-%d %H:%M"), f"{int((t1 - t0).total_seconds() / 60):4d}m", f"{n:3d}", first)
