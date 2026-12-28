#!/usr/bin/env python3
"""stile_bozza.py | Created: 2026-11-30 | Owner: Alessandro Napoli

Controllo meccanico dello stile di Ale sulle bozze: la forma da
_system/skills/email-drafts-lemons/references/STILE_ALE.md, cosa si dice di Lemons da
LEMONS.md «Come si presenta Lemons» (parole, nomi, numeri di casa, regolatorio) e
LEMONS_NARRATIVA.md. Lo chiamano draft_reply.py e
draft_write.py prima di salvare: con errori la bozza NON si salva (exit 2), gli avvisi si
stampano e basta. Vale per Claude Code e per Hermes, che usano gli stessi script.

Controlla solo cio' che si vede dal testo: il giudizio (tu o lei, cosa dire, cosa togliere)
resta a chi scrive, con STILE_ALE.md davanti.

Saltare il controllo: --stile-ok, solo quando Ale ha dettato il testo o chiesto quella forma.
Prova a mano:  python3 stile_bozza.py "testo della bozza"
"""
import re
import sys

# (regola, espressione) -> errore: la bozza non si salva
ERRORI = [
    ("trattino lungo (formato, regola 6)", re.compile(r"[—–]")),
    ("grassetto o markdown (formato, regola 6)", re.compile(r"\*\*|__|^#{1,6} ", re.M)),
    ("elenco con trattino o pallino: elenchi solo numerati (formato, regola 4)", re.compile(r"^\s*[-•*·]\s+\S", re.M)),
    ("saluto non suo: mai Caro, Cara, Dear (regola 2)", re.compile(r"^\s*(car[oaie]|dear|gentil[ei]ssim[oaie])\b", re.I)),
    ("chiusura non sua (regola 9)", re.compile(r"cordiali saluti|un caro saluto|resto a disposizione|rimango a disposizione|restiamo a disposizione|distinti saluti|kind regards|best regards", re.I)),
    ("allegato detto non come lui (regola 12)", re.compile(r"in allegato trov|trovate in allegato|trovi in allegato|please find attached|attached you will find|attached please find", re.I)),
    ("offerta finale non chiesta (regola 16)", re.compile(r"se ti serve altro|se vi serve altro|per qualsiasi (dubbio|necessit|chiariment)|non esitare|non esitate|let me know if you need anything|don't hesitate|do not hesitate", re.I)),
    ("sollecito con formula (regola 8)", re.compile(r"quick follow[- ]?up|just following up|just circling back", re.I)),
    ("emoji: le aggiunge lui (regola 10)", re.compile("[\U0001F300-\U0001FAFF☀-➿\U0001F1E6-\U0001F1FF]")),
]

# premesse di cortesia: contano solo in apertura (saluto + primo paragrafo)
PREMESSA = re.compile(r"spero (che )?(tu stia|stiate|vada|tutto bene|questa mail)|ti scrivo perch|vi scrivo perch|hope (this|you are|you're) |i hope you|i'm writing to|i am writing to", re.I)

# avvisi: si stampano, la bozza si salva
AVVISI = [
    ("due punti in mezzo alla frase: lui li cambia in virgola (formato, regola 6)", re.compile(r"[a-zà-ù]\s*:\s+[a-zà-ù]", re.I)),
    ("«Gentile»: con chi conosce meno il saluto e' «Buongiorno <nome>,» (regola 2)", re.compile(r"^\s*gentil[ei]\b", re.I)),
]

# cosa si dice di Lemons: LEMONS.md «Come si presenta Lemons» (punti 4, 5, 8) e LEMONS_NARRATIVA.md
ERRORI_LEMONS = [
    ("parola vietata su Lemons: mai intrattenimento o distrazione, e' terapia (LEMONS.md punto 4)", re.compile(r"intratteniment|\bdistrazion|\bdistrarr|entertain|\bdistraction", re.I)),
    ("parola vietata su Lemons: non vendiamo visori, e' un servizio (LEMONS.md punti 1 e 4)", re.compile(r"vendiamo (i |dei )?visori|sell(ing)? (vr )?headsets|vendita (di|dei) visori", re.I)),
    ("frase vietata: «Selling Happiness in Hell» (LEMONS.md punto 4)", re.compile(r"selling happiness in hell", re.I)),
    ("nome che non esiste piu': LEMO Junior (LEMONS.md punto 5)", re.compile(r"lemo junior", re.I)),
]
AVVISI_LEMONS = [
    ("«pilot»/«pilota»: mai per un acquisto (LEMONS.md punto 4)", re.compile(r"\bpilot\b|progetto pilota|\bpilota\b", re.I)),
    ("parola vecchia: «XR therapies», oggi «immersive digital therapy» (LEMONS.md punto 4)", re.compile(r"\bXR therap|terapi[ae] XR\b", re.I)),
    ("regolatorio oltre «dispositivo medico certificato» (classe, SRN, UDI): solo se serve (LEMONS.md punto 8)", re.compile(r"class(e)? II?a\b|\bSRN\b|\bUDI\b", re.I)),
]
# numeri di casa (LEMONS.md punto 7): mai arrotondati in giu'. Avviso, perche' un numero dettato da Ale vale com'e'
NUMERI_CASA = [
    (re.compile(r"(\d+)\s*(ospedali|hospitals|strutture)", re.I), 40, "40 ospedali"),
    (re.compile(r"(\d+)\s*(studi clinici|clinical (studies|trials))", re.I), 15, "piu' di 15 studi clinici"),
]
PRESENTA = re.compile(r"(lemons in the room|lemons)\b.{0,120}(terapi|therap|facciamo|we (build|deliver|bring)|ospedali|hospitals)", re.I | re.S)


def _lemons(testo):
    errori = [r for r, rx in ERRORI_LEMONS if rx.search(testo)]
    avvisi = [r for r, rx in AVVISI_LEMONS if rx.search(testo)]
    for rx, minimo, giusto in NUMERI_CASA:
        for m in rx.finditer(testo):
            if int(m.group(1)) < minimo:
                avvisi.append("numero sotto quello di casa: «%s», di casa e' %s (LEMONS.md punto 7)" % (m.group(0), giusto))
    if PRESENTA.search(testo):
        avvisi.append("la mail parla di Lemons: cosa dire e in che ordine da LEMONS.md «Come si presenta Lemons» e LEMONS_NARRATIVA.md per chi legge")
    return errori, avvisi


def _paragrafi(body):
    return [p for p in re.split(r"\n\s*\n", (body or "").strip()) if p.strip()]


def controlla(body):
    """Ritorna (errori, avvisi): liste di stringhe."""
    testo = body or ""
    errori = [r for r, rx in ERRORI if rx.search(testo)]
    avvisi = [r for r, rx in AVVISI if rx.search(testo)]
    e_l, a_l = _lemons(testo)
    errori += e_l
    avvisi += a_l
    par = _paragrafi(testo)
    if PREMESSA.search("\n".join(par[:2])):
        errori.append("premessa di cortesia in apertura (formato, regola 2)")
    # nessun tetto ai paragrafi (Ale, 18/12/2026: «si scrivono cosi le mail»)
    for p in par:
        if len(re.findall(r"[.!?](\s|$)", p)) > 3:
            avvisi.append("paragrafo con piu' di tre frasi: uno o due per paragrafo (formato, regola 3)")
            break
    return errori, avvisi


def applica(body, forza=False):
    """Da chiamare negli script prima di salvare. Esce con 2 se ci sono errori e non forza."""
    errori, avvisi = controlla(body)
    for a in avvisi:
        print("STILE avviso: " + a, file=sys.stderr)
    if errori and not forza:
        print("STILE: bozza NON salvata, il testo viola STILE_ALE.md:", file=sys.stderr)
        for e in errori:
            print("  " + e, file=sys.stderr)
        print("Correggi il testo (references/STILE_ALE.md). Solo se Ale ha dettato quella forma: --stile-ok.", file=sys.stderr)
        sys.exit(2)
    if errori:
        print("STILE: errori saltati con --stile-ok: " + "; ".join(errori), file=sys.stderr)


def registra_bozza(a, oggetto, corpo, account):
    """Il testo di ogni bozza salvata, per confrontarlo con la mail inviata davvero (tools/impara.py, dal 22/12/2026).
    Resta su questo Mac, fuori dal vault. Un errore qui non deve mai toccare la bozza."""
    try:
        import json
        import os
        import time
        f = os.path.expanduser("~/.ale/data/bozze.jsonl")
        os.makedirs(os.path.dirname(f), exist_ok=True)
        with open(f, "a", encoding="utf-8") as h:
            h.write(json.dumps({"quando": time.time(), "a": a, "oggetto": oggetto, "corpo": corpo,
                                "account": account}, ensure_ascii=False) + "\n")
        os.chmod(f, 0o600)
    except Exception:
        pass


if __name__ == "__main__":
    e, a = controlla(sys.argv[1] if len(sys.argv) > 1 else sys.stdin.read())
    for x in e:
        print("ERRORE  " + x)
    for x in a:
        print("avviso  " + x)
    if not e and not a:
        print("ok")
    sys.exit(2 if e else 0)
