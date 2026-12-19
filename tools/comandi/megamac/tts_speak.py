#!/usr/bin/env python3
"""TTS personale Alessandro — ElevenLabs streaming, segreto da Keychain/env."""

from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
import sys
import urllib.request


KEYCHAIN_SERVICE = "com.lemons.elevenlabs.tts"
KEYCHAIN_ACCOUNT = "alessandro"
VOICE_ID = "9QsS9eulKlxrKwy6xsgP"  # Lemo1.3 IT — solo uso personale Alessandro
MODEL_ID = "eleven_flash_v2_5"
RUNTIME_DIR = Path.home() / ".cache" / "claude-tts"


def load_api_key() -> str:
    """Carica la chiave senza literal nel sorgente; env è utile per runtime isolati."""
    key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    if key:
        return key

    result = subprocess.run(
        [
            "/usr/bin/security",
            "find-generic-password",
            "-a",
            KEYCHAIN_ACCOUNT,
            "-s",
            KEYCHAIN_SERVICE,
            "-w",
        ],
        capture_output=True,
        text=True,
        timeout=5,
        check=False,
    )
    key = result.stdout.strip()
    if result.returncode != 0 or not key:
        raise RuntimeError(
            "ElevenLabs key non disponibile: configura il Keychain item "
            f"{KEYCHAIN_SERVICE!r} per {KEYCHAIN_ACCOUNT!r}"
        )
    return key


def speak(text: str) -> None:
    text = text.strip()
    if not text:
        return

    payload = json.dumps(
        {
            "text": text,
            "model_id": MODEL_ID,
            "voice_settings": {
                "stability": 0.5,
                "similarity_boost": 0.9,
                "style": 0.2,
                "use_speaker_boost": True,
                "speed": 1.15,
            },
            "optimize_streaming_latency": 4,
        }
    ).encode()

    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}/stream",
        data=payload,
        headers={
            "xi-api-key": load_api_key(),
            "Content-Type": "application/json",
            "Accept": "audio/mpeg",
        },
    )

    player = subprocess.Popen(
        ["ffplay", "-nodisp", "-autoexit", "-loglevel", "quiet", "-i", "pipe:0"],
        stdin=subprocess.PIPE,
    )

    RUNTIME_DIR.mkdir(mode=0o700, parents=True, exist_ok=True)
    os.chmod(RUNTIME_DIR, 0o700)
    pid_path = RUNTIME_DIR / "player.pid"
    pid_path.write_text(str(player.pid), encoding="utf-8")
    os.chmod(pid_path, 0o600)

    with urllib.request.urlopen(req, timeout=30) as resp:
        while True:
            chunk = resp.read(8192)
            if not chunk:
                break
            try:
                player.stdin.write(chunk)
            except BrokenPipeError:
                break

    try:
        player.stdin.close()
    except BrokenPipeError:
        pass
    player.wait()


def _read_input(argv: list[str]) -> str:
    if len(argv) > 2 and argv[1] == "--file":
        path = Path(argv[2])
        try:
            return path.read_text(encoding="utf-8")
        finally:
            try:
                path.unlink()
            except FileNotFoundError:
                pass
    return sys.stdin.read()


if __name__ == "__main__":
    speak(_read_input(sys.argv))
