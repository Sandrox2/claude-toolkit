#!/usr/bin/env python3
import sys
import json
import re
import subprocess
import os
import tempfile

def clean_for_speech(text):
    text = re.sub(r'```[\s\S]*?```', '', text)
    text = re.sub(r'`([^`]+)`', r'\1', text)
    text = re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', text)
    text = re.sub(r'[#*_~>|]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    if len(text) > 400:
        match = re.search(r'[.!?]', text[200:])
        if match:
            text = text[:200 + match.start() + 1]
        else:
            text = text[:400] + "..."
    return text

def main():
    if not os.path.exists(os.path.expanduser("~/.tts_mode_active")):
        return

    try:
        data = json.load(sys.stdin)
    except Exception:
        return

    text = data.get("last_assistant_message", "").strip()
    if not text or len(text) < 3:
        return

    text = clean_for_speech(text)
    if not text:
        return

    fd, text_path = tempfile.mkstemp(prefix="claude-tts-", suffix=".txt")
    try:
        os.fchmod(fd, 0o600)
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(text)
    except Exception:
        try:
            os.close(fd)
        except OSError:
            pass
        try:
            os.unlink(text_path)
        except FileNotFoundError:
            pass
        raise

    subprocess.Popen(
        ["python3", "/Users/alessandro/.local/bin/tts_speak.py", "--file", text_path],
        start_new_session=True,
    )

if __name__ == "__main__":
    main()
