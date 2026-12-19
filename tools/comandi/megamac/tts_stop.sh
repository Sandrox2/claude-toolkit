#!/bin/bash
# Ferma la riproduzione vocale TTS in corso
if [ -f /tmp/tts_pid ]; then
    PID=$(cat /tmp/tts_pid)
    kill "$PID" 2>/dev/null
    rm -f /tmp/tts_pid
fi
pkill -x ffplay 2>/dev/null
