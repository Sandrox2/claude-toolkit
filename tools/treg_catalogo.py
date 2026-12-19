#!/usr/bin/env python3
"""treg_catalogo.py | Created: 2026-10-28 | Owner: Alessandro Napoli

Rigenera `_system/current/TREG_CATALOGO.md`: TUTTO il catalogo treg, piattaforma per piattaforma, una riga per
funzione con lo strumento da usare (quello instradato `treg.*` se c'e', altrimenti il piu' economico) e il prezzo.
Le piattaforme utili a Lemons (★) vengono prima. E' un indice da cercare con grep, non da leggere tutto:
la scelta ragionata per Lemons sta in `current/TREG.md` §2 (Ale 28/10: "mappa tutti gli strumenti, soprattutto
quelli piu' utili a noi").

Uso:  python3 treg_catalogo.py        (circa 1 minuto, gratis: legge solo il catalogo, nessuna chiamata a pagamento)
Rigenerare quando la data in testa al file ha piu' di 30 giorni o quando un id non risponde piu'.
"""
import concurrent.futures as cf
import datetime as dt
import json
import subprocess
from pathlib import Path

OUT = Path.home() / "ceo-vault/_system/current/TREG_CATALOGO.md"
# piattaforme che usiamo davvero (ordine = priorita' per Lemons)
LEMONS = ["web", "linkedin", "people", "companies", "google", "research", "health", "meta-ads", "google-ads",
          "linkedin-ads", "x", "reddit", "youtube", "app-store", "google-play", "trustpilot", "glassdoor",
          "crunchbase", "ai-search", "image-gen", "video-gen", "voice-gen"]


def catalogo(*arg):
    r = subprocess.run(["treg", "--json", "catalog", *arg], capture_output=True, text=True, timeout=120)
    return json.loads(r.stdout)


def prezzo(e):
    c = e.get("cost") or {}
    usd = c.get("usd")
    if usd is None:
        return "?"
    if usd == 0:
        return "da gratis" if e["id"].startswith("treg.") else "gratis"    # instradato: dipende da chi risponde
    unita = {"call": "", "success": "", "result": "/riga", "record": "/riga", "row": "/riga"}.get(c.get("unit"), "/" + str(c.get("unit")))
    return f"${usd:g}{unita}"


def migliore(endpoints):
    vivi = [e for e in endpoints if not e.get("superseded_by") and not e.get("platform_blocked")] or endpoints
    instradato = [e for e in vivi if e["id"].startswith("treg.")]
    if instradato:
        return instradato[0]
    return min(vivi, key=lambda e: ((e.get("cost") or {}).get("usd") is None, (e.get("cost") or {}).get("usd") or 0))


def piattaforma(p):
    try:
        d = catalogo(p["slug"])
    except Exception as e:  # noqa: BLE001
        return p, [f"- (non letta: {e.__class__.__name__})"]
    righe = []
    for c in d.get("capabilities", []):
        eps = c.get("endpoints") or []
        if not eps:
            continue
        m = migliore(eps)
        altri = len(eps) - 1
        righe.append(f"- `{c['id']}` — {c.get('description', '')} → `{m['id']}` {prezzo(m)}"
                     + (f" (+{altri} altri)" if altri else ""))
    return p, righe


def main():
    pl = catalogo()["platforms"]
    pl.sort(key=lambda p: (LEMONS.index(p["slug"]) if p["slug"] in LEMONS else 99, p.get("category", ""), p["slug"]))
    with cf.ThreadPoolExecutor(8) as ex:
        fatti = list(ex.map(piattaforma, pl))
    oggi = dt.date.today().isoformat()
    n = sum(len(r) for _, r in fatti)
    testa = [f"# Catalogo treg completo | Created: 2026-10-28 | Generato: {oggi} | Owner: Alessandro Napoli", "",
             f"> **Cos'è.** Indice generato di tutto il catalogo treg: {len(pl)} piattaforme, {n} funzioni. Per ogni "
             "funzione lo strumento da chiamare (quello instradato `treg.*` se c'è, se no il più economico) e il prezzo "
             "a listino. **Non si legge tutto: si cerca** (`grep -i linkedin`, `grep -i email`). La scelta ragionata per "
             "Lemons, con le prove, è in `TREG.md` §2: si parte da lì. ★ = piattaforme che usiamo.",
             "> Prima di chiamare: `catalog_get <id>` per parametri e prezzo vero (quelli instradati fanno pagare anche "
             "i fornitori che mancano). Rigenerare con `python3 ~/ceo-vault/_system/tools/treg_catalogo.py` se il file "
             "ha più di 30 giorni o un id non risponde.", ""]
    corpo = []
    for p, righe in fatti:
        stella = "★ " if p["slug"] in LEMONS else ""
        corpo += [f"## {stella}{p.get('label', p['slug'])} (`{p['slug']}`, {p.get('category', '')})", ""] + righe + [""]
    OUT.write_text("\n".join(testa + corpo))
    print(f"{OUT}: {len(pl)} piattaforme, {n} funzioni")


if __name__ == "__main__":
    main()
