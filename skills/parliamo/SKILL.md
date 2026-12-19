---
name: parliamo
version: 2.0.0
description: |
  Attiva modalità vocale: ogni risposta viene letta ad alta voce via ElevenLabs automaticamente.
  Usa quando vuoi che Claude risponda a voce invece che solo in testo.
  Use when asked to "parliamo", "rispondi a voce", "modalità vocale", "attiva voce", "silenzio" (per disattivare).
allowed-tools:
  - Bash
triggers:
  - parliamo
  - rispondi a voce
  - modalità vocale
  - attiva voce
  - silenzio
  - disattiva voce
---

## Attivazione / Disattivazione

```bash
# Attiva
touch ~/.tts_mode_active
# Disattiva
rm -f ~/.tts_mode_active
```

Quando l'utente dice `/parliamo`: crea il flag, conferma con una frase breve, e NON eseguire manualmente la pipeline TTS — lo stop hook parte automaticamente.

Quando l'utente dice "silenzio" o "disattiva voce": rimuovi il flag.

## Come funziona

Lo stop hook in `settings.json` esegue `tts_hook.py` automaticamente ad ogni fine risposta.
`tts_hook.py` controlla se `~/.tts_mode_active` esiste → se sì, parla l'ultimo messaggio.
Zero intervento manuale necessario.

## Audio tags emozionali (ElevenLabs v3)

Puoi inserire tag emozionali direttamente nel testo delle risposte per renderle più naturali:

- `[excited]` — entusiasta
- `[laughs]` — risata naturale
- `[sighs]` — pausa pensierosa
- `[whispers]` — sottovoce
- `[nervous]` — esitante
- `[angry]` — intenso
- `[sad]` — malinconico
- `[sarcastically]` — ironia secca

Esempio: "Perfetto, [excited] questa è proprio la soluzione giusta! [sighs] Però dobbiamo ancora sistemare un dettaglio."

Usali con parsimonia — uno o due per risposta, solo quando aggiungono valore.

## Configurazione voce (SOLO uso personale Alessandro — non toccare config Lemons)

- Voce: **Lemo1.3** (`9QsS9eulKlxrKwy6xsgP`) — italiana nativa
- Modello: `eleven_v3` — supporta audio tags emozionali
- Velocità: 1.2x (`ffplay -af atempo=1.2`)
- Stability: 0.35, similarity_boost: 0.8, style: 0.2, speaker_boost: on
- Streaming diretto via pipe a ffplay — zero file su disco

Script: `/Users/alessandro/.local/bin/tts_speak.py`
Hook: `/Users/alessandro/.local/bin/tts_hook.py`

## Regole

- NON eseguire la pipeline bash manualmente — lo stop hook è automatico
- Per testi lunghi (>400 char): tts_hook.py tronca automaticamente al primo punto utile
- I blocchi di codice vengono rimossi automaticamente dall'hook
- Se ffplay non trovato: `brew install ffmpeg`
