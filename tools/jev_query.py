#!/usr/bin/env python3
"""
jev_query.py — wrapper for TypeSafe Jev (System One model): typed, fast,
calibrated decisions (routing/classify/score) over Lemons data. NOT a text
generator — use Sonnet/Fable for that. Use this for: many similar small
judgments over structured/unstructured state (triage, routing, scoring).

Env: TYPESAFE_API_KEY read from ~/ceo-vault/_system/.env (fallback: real env var).
Venv: ~/.ale/venvs/typesafe (typesafe-sdk 0.7.0).
Log: ogni decisione -> ~/.ale/logs/jev_decisions.jsonl (stato+risposte, per calibrare).

Usage:
  jev_query.py --state state.json --questions questions.json
  jev_query.py --state '{"text":"..."}' --questions '{"urgent":{"type":"noul","instructions":"Is this urgent?"}}'
  echo '{"state":..., "questions":...}' | jev_query.py --stdin
  jev_query.py --template inbox_fact_triage --batch items.jsonl [--concurrency 8] > out.jsonl

  jev_query.py --template email_triage --state '{"subject":"...","from":"...","body":"..."}'
  jev_query.py --template inbox_fact_triage --state '{"fact":"..."}'

questions.json shape (one entry per question id):
  {"qid": {"type": "noul"|"choice"|"score", "instructions": "...", "criteria": ...}}
  - noul:   criteria optional (extra clarification)
  - choice: criteria = {"option_a": null, "option_b": null, ...} (or with descriptions)
  - score:  criteria = ["level 0 desc", "level 1 desc", ...] (ordered, low to high)

Prints JSON: {"qid": {"type":..., "value":..., "confidence":..., "probabilities":...}, ...}
"""
import argparse
import json
import os
import sys
import time
from pathlib import Path

VENV_SITE = Path.home() / ".ale/venvs/typesafe/lib/python3.12/site-packages"
if VENV_SITE.exists():
    sys.path.insert(0, str(VENV_SITE))

ENV_FILE = Path.home() / "ceo-vault/_system/.env"


def load_api_key() -> str:
    key = os.environ.get("TYPESAFE_API_KEY")
    if key:
        return key
    if ENV_FILE.exists():
        for line in ENV_FILE.read_text().splitlines():
            line = line.strip()
            if line.startswith("TYPESAFE_API_KEY="):
                return line.split("=", 1)[1].strip()
    print("ERROR: TYPESAFE_API_KEY non trovata (env o ~/ceo-vault/_system/.env)", file=sys.stderr)
    sys.exit(1)


# --- Lemons-specific reusable question templates -------------------------
# Ogni template = dict di {qid: {type, instructions, criteria}}. Composti a
# mano seguendo le best practice: domande atomiche indipendenti, criteria
# esplicite, tutte inviate in parallelo nella stessa call.

TEMPLATES = {
    "email_triage": {
        "reply_needed": {
            "type": "noul",
            "instructions": "Questa mail richiede una risposta da parte di Ale, cioè Alessandro Napoli (non è una newsletter, notifica automatica, o FYI che non aspetta risposta)?",
        },
        "urgency": {
            "type": "score",
            "instructions": "Quanto è urgente rispondere a questa mail?",
            "criteria": [
                "nessuna scadenza, si può ignorare per settimane",
                "questa settimana va bene",
                "entro 24-48 ore",
                "oggi, blocca qualcosa se non risposta",
            ],
        },
        "category": {
            "type": "choice",
            "instructions": "Qual è la categoria principale di questa mail per Ale (Alessandro Napoli, CEO di Lemons in the Room, terapia digitale immersiva per ospedali)?",
            "criteria": {
                "investor_fundraising": "investitore, SAFE, term sheet, round, due diligence",
                "hospital_client": "ospedale/struttura cliente o prospect, LEMO/LEMO Park (ex LEMO Junior)",
                "legal_contract": "contratto, legale, notaio, compliance",
                "team_internal": "team interno, soci, operativo",
                "vendor_admin": "fornitore, amministrazione, banca, burocrazia",
                "newsletter_notification": "newsletter, notifica automatica, marketing in ingresso",
                "other": "nessuna delle precedenti",
            },
        },
        "sentiment": {
            "type": "choice",
            "instructions": "Che tono ha il mittente verso Lemons in the Room in questa mail?",
            "criteria": {
                "positive": "entusiasta, interessato, propositivo",
                "neutral": "informativo, transazionale",
                "negative": "insoddisfatto, frustrato, critico",
            },
        },
    },
    "inbox_fact_triage": {
        "promote": {
            "type": "noul",
            "instructions": (
                "Questo fatto è un'informazione specifica e duratura SU Lemons in the Room "
                "stessa (round/SAFE/LOI, contratti, prodotto LEMO, decisioni aziendali, stato "
                "di sistemi/processi interni, persone e relazioni rilevanti per l'azienda) che "
                "merita di restare in memoria a lungo termine? Rispondi NO se e': pura logistica "
                "o scheduling volatile (orari, conferme di appuntamento, piccoli aggiustamenti "
                "di orario/data senza altro contenuto), conoscenza generica di dominio o "
                "regolatoria raccontata in astratto e NON specifica a una decisione o azione di "
                "Lemons, o cronaca minore/cortesia senza contenuto duraturo."
            ),
        },
        "fact_type": {
            "type": "choice",
            "instructions": "Che tipo di fatto aziendale è questo, per Lemons in the Room (immersive digital therapy startup)?",
            "criteria": {
                "commercial": "contratto chiuso, ARR, pipeline, cliente ospedale",
                "fundraising": "SAFE, LOI, round, investitore, term sheet firmato",
                "team_hr": "assunzione, uscita, ruolo, compenso persona",
                "regulatory_mdr": "MDR, EUDAMED, certificazione, compliance clinica",
                "product": "feature, roadmap prodotto LEMO",
                "legal": "contratto non-investitore, societario",
                "other": "nessuna delle precedenti",
            },
        },
        "is_projection": {
            "type": "noul",
            "instructions": (
                "Questo fatto contiene un NUMERO FINANZIARIO stimato/previsto per il futuro "
                "(ARR proiettato, revenue/COGS/EBITDA previsti, scenario di fatturato, target "
                "€ non ancora raggiunto)? Rispondi NO se è: un evento futuro già deciso/calendarizzato "
                "(viaggio, call, scadenza), un impegno gia firmato/avvenuto (SAFE firmato, contratto "
                "chiuso, importo gia incassato), o un fatto senza numeri finanziari. Nota: le "
                "proiezioni finanziarie NON vanno in memoria per LAW interna, solo actuals e impegni "
                "(LOI/SAFE/contratti firmati, importi gia chiusi)."
            ),
        },
    },
    "call_ownership": {
        "ale_present": {
            "type": "noul",
            "instructions": (
                "Alessandro Napoli (Ale, CEO e founder di Lemons in the Room) partecipa a questa call "
                "e parla? ATTENZIONE: esiste un altro Alessandro, Alessandro Romagnosi (vendite Spagna), "
                "che NON e' Ale. Rispondi SI se: gli altri si rivolgono a lui come Ale/Alessandro/CEO, "
                "o la call tratta temi che gestisce lui in prima persona (fundraising, investitori, "
                "SAFE, strategia aziendale, grant e bandi, rapporti con soci/advisor/ospedali) con "
                "frasi in prima persona plurale o singolare del CEO. Rispondi NO se Ale e' solo "
                "nominato o citato da altri (es. 'Ale mi ha detto'), se la call e' una riunione "
                "operativa del team tech/arte/vendite in cui lui non parla, o se e' una call di "
                "Nicco/Berni (CRO), Nico/Cesareo/Martello (COO), Lazar, Emma, Riccardo senza di lui."
            ),
        },
        "owner": {
            "type": "choice",
            "instructions": "Chi ha condotto o e' il protagonista di questa call per Lemons in the Room?",
            "criteria": {
                "ale": "Alessandro Napoli (Ale), CEO",
                "nicco_berni": "Niccolo Berni (Nicco), CRO, vendite e pipeline ospedali",
                "nico_cesareo": "Cesareo Santoro (Nico/Martello), COO",
                "lazar_tech": "Lazar o il team tech/sviluppo/arte 3D/sound (stand-up, sprint, task force)",
                "emma_riccardo_other_team": "Emma, Riccardo Bufalo, Giulia Fei, Alessandro Romagnosi o altro membro del team",
                "unclear": "non si capisce",
            },
        },
        "meeting_type": {
            "type": "choice",
            "instructions": "Che tipo di incontro e' questo?",
            "criteria": {
                "investor": "investitore, VC, fondo, acceleratore, SAFE, round",
                "hospital_client": "ospedale, ASL, clinica, cliente o prospect, pilota",
                "advisor_mentor": "consulente, advisor, mentor, esperto, networking, grant/bandi/finanza agevolata",
                "partner_vendor": "partner, fornitore, tool, certificazione, MDR, legale, banca",
                "team_internal": "riunione interna del team, sprint, stand-up, retreat, offsite, OKR",
                "hiring_candidate": "colloquio, candidato, tirocinante",
                "personal_other": "personale, famiglia, non riguarda Lemons, o altro",
            },
        },
    },
    "call_triage": {
        "has_commitment_by_ale": {
            "type": "noul",
            "instructions": (
                "Ale promette o accetta di fare qualcosa (mandare un documento, una mail, una intro, "
                "una risposta, una proposta) per qualcun altro, con o senza scadenza esplicita?"
            ),
        },
        "has_open_followup": {
            "type": "noul",
            "instructions": "Alla fine della call e' concordato un passo successivo esplicito con la controparte (nuova call, invio, decisione da prendere) che non risulta ancora chiuso?",
        },
        "counterpart_importance": {
            "type": "score",
            "instructions": "Quanto e' importante la controparte per Lemons in the Room?",
            "criteria": [
                "contatto informale o curioso, nessun impatto",
                "fonte utile o networking, potenziale futuro",
                "decisore o influencer su un tema attivo (grant, partner, ospedale in trattativa)",
                "investitore, ospedale pilota, partner strategico o autorita' regolatoria con impatto diretto sul round, sui ricavi o sulla certificazione",
            ],
        },
        "has_useful_idea": {
            "type": "noul",
            "instructions": "Nella call emerge un'idea, un contatto, un feedback o un'informazione concreta riutilizzabile da Lemons (non un saluto o cortesia)?",
        },
    },
}
# ---------------------------------------------------------------------


MAX_STATE_CHARS = 60_000   # richieste cappate a ~32k token input: oltre -> 400 max_tokens_exceeded
LOG_FILE = Path.home() / ".ale/logs/jev_decisions.jsonl"


def _cap_state(state, budget=MAX_STATE_CHARS):
    """Taglia le stringhe lunghe finche' lo stato serializzato sta nel budget (mai errore 400)."""
    if len(json.dumps(state, ensure_ascii=False)) <= budget:
        return state
    def trim(v, n):
        if isinstance(v, str): return v[:n]
        if isinstance(v, dict): return {k: trim(x, n) for k, x in v.items()}
        if isinstance(v, list): return [trim(x, n) for x in v]
        return v
    n = budget
    while n > 200 and len(json.dumps(trim(state, n), ensure_ascii=False)) > budget:
        n //= 2
    return trim(state, n)


def _build_questions(questions_raw):
    from typesafe_sdk import Choice, Noul, Score
    type_map = {"noul": Noul, "choice": Choice, "score": Score}
    out = {}
    for qid, q in questions_raw.items():
        kwargs = {"instructions": q["instructions"]}
        if q.get("criteria") is not None:
            kwargs["criteria"] = q["criteria"]
        out[qid] = type_map[q["type"]](**kwargs)
    return out


def _parse(response, questions_raw):
    out = {}
    for qid, q in questions_raw.items():
        t = q["type"]
        if t == "noul":
            out[qid] = {"type": t, "value": response.nouls[qid].noul}
        elif t == "choice":
            a = response.choices[qid]
            out[qid] = {"type": t, "value": a.choice, "confidence": a.confidence, "probabilities": a.probabilities}
        elif t == "score":
            a = response.scores[qid]
            out[qid] = {"type": t, "value": a.score, "confidence": a.confidence}
    return out


def _log(tag, model, state, answers):
    try:
        LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
        with LOG_FILE.open("a") as f:
            f.write(json.dumps({"ts": time.strftime("%Y-%m-%dT%H:%M:%S"), "tag": tag, "model": model,
                                "state": state, "answers": answers}, ensure_ascii=False) + "\n")
    except OSError:
        pass


def _retry():
    from typesafe_sdk._core.retry import RetryPolicy
    # 503 osservati il 21/09: retry alti
    return RetryPolicy(max_retries=6, backoff_initial=2.0, backoff_max=20.0)


async def _run_batch(items, questions_raw, model, concurrency, tag):
    """items: lista di {"id":..., "state":...}. Una call per item, N in parallelo, errori isolati."""
    import asyncio
    from typesafe_sdk import AsyncTypeSafeClient
    questions = _build_questions(questions_raw)
    sem = asyncio.Semaphore(concurrency)
    async with AsyncTypeSafeClient(api_key=load_api_key(), retry=_retry(), timeout=60.0) as client:
        async def one(it):
            async with sem:
                state = _cap_state(it["state"])
                try:
                    r = await client.system_one(state=state, model=model, questions=questions)
                    ans = _parse(r, questions_raw)
                    _log(tag, model, state, ans)
                    return {"id": it.get("id"), "answers": ans}
                except Exception as e:  # un item rotto non ferma il batch
                    return {"id": it.get("id"), "error": f"{type(e).__name__}: {str(e)[:200]}"}
        return await asyncio.gather(*(one(it) for it in items))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--state", help="JSON inline o path a file .json")
    ap.add_argument("--questions", help="JSON inline o path a file .json")
    ap.add_argument("--template", choices=sorted(TEMPLATES), help="usa un template di domande predefinito Lemons")
    ap.add_argument("--stdin", action="store_true", help="leggi {\"state\":..., \"questions\":...} da stdin")
    ap.add_argument("--batch", help="file JSONL (o '-' per stdin): una riga = {\"id\":..., \"state\":{...}} oppure lo stato nudo. Output JSONL")
    ap.add_argument("--concurrency", type=int, default=8)
    ap.add_argument("--model", default="jev-latest")
    args = ap.parse_args()

    if args.batch:
        if args.template: questions_raw = TEMPLATES[args.template]
        elif args.questions: questions_raw = _load_json_arg(args.questions)
        else: ap.error("--batch serve --template o --questions")
        src = sys.stdin if args.batch == "-" else open(args.batch)
        items = []
        for i, line in enumerate(l for l in src if l.strip()):
            o = json.loads(line)
            items.append(o if isinstance(o, dict) and "state" in o else {"id": i, "state": o})
        import asyncio
        t0 = time.time()
        res = asyncio.run(_run_batch(items, questions_raw, args.model, args.concurrency, args.template or "custom"))
        for r in res:
            print(json.dumps(r, ensure_ascii=False))
        errs = sum(1 for r in res if "error" in r)
        print(f"# {len(res)} item, {errs} errori, {time.time() - t0:.1f}s", file=sys.stderr)
        return

    if args.stdin:
        payload = json.load(sys.stdin)
        state, questions_raw = payload["state"], payload["questions"]
    else:
        if not args.state:
            ap.error("serve --state (o --stdin, --batch)")
        state = _load_json_arg(args.state)
        if args.template: questions_raw = TEMPLATES[args.template]
        elif args.questions: questions_raw = _load_json_arg(args.questions)
        else: ap.error("serve --questions o --template (o --stdin)")

    from typesafe_sdk import TypeSafeClient
    state = _cap_state(state)
    with TypeSafeClient(api_key=load_api_key(), retry=_retry(), timeout=60.0) as client:
        response = client.system_one(state=state, model=args.model, questions=_build_questions(questions_raw))
    out = _parse(response, questions_raw)
    _log(args.template or "custom", args.model, state, out)
    print(json.dumps(out, ensure_ascii=False, indent=2))


def _load_json_arg(raw: str):
    # JSON inline lungo: Path(raw).exists() alza OSError (File name too long) se un pezzo senza "/"
    # supera 255 caratteri. Un JSON che inizia per { o [ non e' un path: si legge diretto.
    if raw.lstrip()[:1] in "{[":
        return json.loads(raw)
    try:
        p = Path(raw)
        if p.exists():
            return json.loads(p.read_text())
    except OSError:
        pass
    return json.loads(raw)


if __name__ == "__main__":
    main()
